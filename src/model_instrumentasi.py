"""Model matematis load cell VALCOM VS2M-10N dan ADC HX711.

Model simulatif, bukan antarmuka perangkat keras atau hasil kalibrasi aktual.
"""
from __future__ import annotations

from dataclasses import dataclass
import numpy as np

from model_archimedes import (
    hitung_model_1, MASSA_JENIS_AIR, MASSA_JENIS_ALUMINIUM,
    PANJANG, LEBAR, TINGGI, GRAVITASI, LUAS_PENAMPANG,
)

# Parameter acuan datasheet/desain
KAPASITAS_N = 10.0
RATED_OUTPUT_MV_V = 2.0
TOLERANSI_RATED_OUTPUT = 0.0025
V_EXC_V = 5.0
AVDD_V = 5.0
DVDD_V = 5.0
GAIN_HX711 = 128
LAJU_SPS = 10
ADC_MIN = -(2**23)
ADC_MAX = 2**23 - 1
ADC_POS_FS_V = 0.5 * AVDD_V / GAIN_HX711
ADC_NEG_FS_V = -ADC_POS_FS_V
ZERO_BALANCE_FRAC_RO = 0.05
ZERO_BALANCE_MAX_V = ZERO_BALANCE_FRAC_RO * (RATED_OUTPUT_MV_V * 1e-3 * V_EXC_V)
NOISE_HX711_RMS_V = 50e-9  # nilai tipikal datasheet pada gain 128, 10 SPS
SEED = 20261214
BIAS_ASUMSI_N = 0.01  # asumsi skenario, bukan spesifikasi sensor


@dataclass(frozen=True)
class ParameterSensor:
    rated_output_mv_v: float = RATED_OUTPUT_MV_V
    v_exc_v: float = V_EXC_V
    kapasitas_n: float = KAPASITAS_N
    zero_balance_v: float = 0.0

    @property
    def sensitivitas_v_per_n(self) -> float:
        return self.rated_output_mv_v * 1e-3 * self.v_exc_v / self.kapasitas_n


def tegangan_jembatan(gaya_n, parameter: ParameterSensor) -> np.ndarray:
    """Vdiff = V0 + (rated output x Vexc) x T/F_FS; keluaran dalam volt."""
    gaya = np.asarray(gaya_n, dtype=float)
    return parameter.zero_balance_v + parameter.sensitivitas_v_per_n * gaya


def hitung_rentang_adc(avdd_v: float = AVDD_V, gain: int = GAIN_HX711) -> tuple[float, float]:
    if avdd_v <= 0 or gain <= 0:
        raise ValueError("AVDD dan gain harus positif.")
    rentang = 0.5 * avdd_v / gain
    return -rentang, rentang


def tegangan_ke_kode(tegangan_v):
    """Kuantisasi ideal signed 24-bit, dengan batas positif/negatif asimetris."""
    v = np.asarray(tegangan_v, dtype=float)
    vmin, vmax = hitung_rentang_adc()
    # Dua skala terpisah memetakan kedua ujung ADC tepat ke kode ekstrem.
    skala = np.where(v >= 0, ADC_MAX / vmax, abs(ADC_MIN) / abs(vmin))
    kode = np.rint(v * skala).astype(np.int64)
    return np.clip(kode, ADC_MIN, ADC_MAX)


def kode_ke_tegangan(kode):
    d = np.asarray(kode, dtype=np.int64)
    if np.any((d < ADC_MIN) | (d > ADC_MAX)):
        raise ValueError("Kode berada di luar rentang signed 24-bit.")
    vmin, vmax = hitung_rentang_adc()
    return np.where(d >= 0, d * vmax / ADC_MAX, d * abs(vmin) / abs(ADC_MIN))


def kalibrasi_dua_titik(kode, kode_nol: int, kode_referensi: int, gaya_referensi_n: float):
    if kode_referensi == kode_nol:
        raise ValueError("Kode nol dan referensi tidak boleh sama.")
    return (np.asarray(kode, dtype=float) - kode_nol) * gaya_referensi_n / (kode_referensi - kode_nol)


def gaya_terukur_dari_kode(kode, parameter: ParameterSensor):
    v = kode_ke_tegangan(kode)
    return (v - parameter.zero_balance_v) / parameter.sensitivitas_v_per_n


def data_fisika_model_1():
    d = hitung_model_1()
    return d["kedalaman_m"], d["gaya_berat_N"] - d["gaya_apung_N"], d["gaya_apung_N"]


def simulasi_ideal_dan_kalibrasi():
    h, tegangan_tarikan, fb_teori = data_fisika_model_1()
    p_nom = ParameterSensor(zero_balance_v=0.0)
    v = tegangan_jembatan(tegangan_tarikan, p_nom)
    kode = tegangan_ke_kode(v)
    # Kalibrasi dua titik ideal: nol gaya dan gaya referensi 10 N.
    kode_nol = int(tegangan_ke_kode(tegangan_jembatan(0.0, p_nom)))
    kode_ref = int(tegangan_ke_kode(tegangan_jembatan(KAPASITAS_N, p_nom)))
    t_raw = kalibrasi_dua_titik(kode, kode_nol, kode_ref, KAPASITAS_N)
    # Selisih pembacaan udara dan tercelup menghilangkan bias tetap bersama.
    t_air = float(t_raw[0])
    fb_ukur = t_air - t_raw
    return h, tegangan_tarikan, v, kode, t_raw, fb_teori, fb_ukur


def simulasi_zero_balance():
    h, t, fb = data_fisika_model_1()
    offset = ZERO_BALANCE_MAX_V
    p = ParameterSensor(zero_balance_v=offset)
    v_before = tegangan_jembatan(t, p)
    # Tare pada kondisi tanpa beban mengukur offset zero-balance.
    kode_tare = int(tegangan_ke_kode(offset))
    kode_after = tegangan_ke_kode(v_before) - kode_tare
    v_after = kode_ke_tegangan(kode_after)
    return h, v_before, v_after, offset


def simulasi_toleransi_sensitivitas():
    h, t, fb = data_fisika_model_1()
    factors = [1.0 - TOLERANSI_RATED_OUTPUT, 1.0, 1.0 + TOLERANSI_RATED_OUTPUT]
    out = {}
    for label, factor in zip(("minimum", "nominal", "maksimum"), factors):
        p_actual = ParameterSensor(rated_output_mv_v=RATED_OUTPUT_MV_V * factor)
        v = tegangan_jembatan(t, p_actual)
        code = tegangan_ke_kode(v)
        # Pembacaan tanpa kalibrasi menggunakan sensitivitas nominal.
        out[label] = gaya_terukur_dari_kode(code, ParameterSensor())
    return h, t, fb, out


def simulasi_bias_noise():
    rng = np.random.default_rng(SEED)
    h, t, fb = data_fisika_model_1()
    p = ParameterSensor()
    # Bias gaya 0,01 N adalah skenario asumsi, sama pada dua pembacaan.
    t_bias = t + BIAS_ASUMSI_N
    fb_bias = t_bias[0] - t_bias
    # Noise ADC tipikal dimodelkan sebagai noise tegangan diferensial RMS.
    v = tegangan_jembatan(t, p)
    noise = rng.normal(0.0, NOISE_HX711_RMS_V, size=v.size)
    kode_noise = tegangan_ke_kode(v + noise)
    t_noise = gaya_terukur_dari_kode(kode_noise, p)
    fb_noise = t_noise[0] - t_noise
    # Deret pengukuran berulang pada kedalaman penuh untuk plot kestabilan.
    v_full = float(tegangan_jembatan(t[-1], p))
    samples_v = v_full + rng.normal(0.0, NOISE_HX711_RMS_V, 200)
    samples_t = gaya_terukur_dari_kode(tegangan_ke_kode(samples_v), p)
    return h, fb, fb_bias, fb_noise, samples_t, noise


def estimasi_gaya_apung_dengan_bias(gaya_udara_n, gaya_tercelup_n,
                                      bias_udara_n=0.0, bias_tercelup_n=0.0):
    """Estimasi FB dari dua pembacaan dengan bias aditif masing-masing.

    FB_estimasi = (T_udara + b_udara) - (T_tercelup + b_tercelup).
    Bias common-mode sama pada kedua pembacaan saling menghilangkan.
    """
    t_udara = np.asarray(gaya_udara_n, dtype=float) + np.asarray(bias_udara_n, dtype=float)
    t_tercelup = np.asarray(gaya_tercelup_n, dtype=float) + np.asarray(bias_tercelup_n, dtype=float)
    return t_udara - t_tercelup


def hitung_galat_bias(gaya_udara_n, gaya_tercelup_n,
                      bias_udara_n=0.0, bias_tercelup_n=0.0):
    """Galat estimasi gaya apung akibat bias pada dua pembacaan."""
    estimasi = estimasi_gaya_apung_dengan_bias(
        gaya_udara_n, gaya_tercelup_n, bias_udara_n, bias_tercelup_n
    )
    benar = np.asarray(gaya_udara_n, dtype=float) - np.asarray(gaya_tercelup_n, dtype=float)
    return estimasi - benar


def validasi_common_mode():
    """Perkiraan jembatan simetris; bukan jaminan common-mode aktual sensor."""
    _, t, _ = data_fisika_model_1()
    vdiff = tegangan_jembatan(t, ParameterSensor())
    vcm = V_EXC_V / 2.0
    vin_plus = vcm + vdiff / 2.0
    vin_minus = vcm - vdiff / 2.0
    batas_bawah = 1.2  # AGND + 1,2 V, AVDD=5 V
    batas_atas = AVDD_V - 1.3
    return bool(np.all((vin_plus >= batas_bawah) & (vin_plus <= batas_atas) &
                       (vin_minus >= batas_bawah) & (vin_minus <= batas_atas)))


def skenario_sebelum_sesudah_kalibrasi():
    h, t, fb = data_fisika_model_1()
    # Skenario uji: zero balance maksimum dan rated output pada batas +0,25%.
    p_actual = ParameterSensor(
        rated_output_mv_v=RATED_OUTPUT_MV_V * (1.0 + TOLERANSI_RATED_OUTPUT),
        zero_balance_v=ZERO_BALANCE_MAX_V,
    )
    v = tegangan_jembatan(t, p_actual)
    code = tegangan_ke_kode(v)
    p_nom = ParameterSensor()
    sebelum = gaya_terukur_dari_kode(code, p_nom)
    # Kalibrasi dua titik dilakukan pada 0 N dan 10 N dengan sensor yang sama.
    c0 = int(tegangan_ke_kode(tegangan_jembatan(0.0, p_actual)))
    c10 = int(tegangan_ke_kode(tegangan_jembatan(KAPASITAS_N, p_actual)))
    sesudah = kalibrasi_dua_titik(code, c0, c10, KAPASITAS_N)
    return h, t, fb, sebelum, sesudah


def simpan_csv_instrumen(direktori_root):
    """Tulis seluruh tabel simulasi ke results/ tanpa mengubah CSV model lama."""
    import csv
    from pathlib import Path

    root = Path(direktori_root)
    hasil_dir = root / "results"
    hasil_dir.mkdir(parents=True, exist_ok=True)
    h, t, v, code, t_cal, fb, fb_meas = simulasi_ideal_dan_kalibrasi()
    _, v_before, v_after, zero = simulasi_zero_balance()
    _, t_tol, fb_tol, tol = simulasi_toleransi_sensitivitas()
    _, fb_base, fb_bias, fb_noise, samples_t, noise = simulasi_bias_noise()
    _, t_cal0, fb_cal0, before, after = skenario_sebelum_sesudah_kalibrasi()

    def write(name, headers, rows):
        with (hasil_dir / name).open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(headers)
            w.writerows(rows)

    write("instrumentasi_model_1.csv",
          ["kedalaman_m", "tegangan_neraca_teoritis_N", "gaya_apung_teoritis_N", "tegangan_jembatan_V", "kode_hx711", "gaya_terkalibrasi_N", "gaya_apung_simulatif_N"],
          zip(h, t, fb, v, code, t_cal, fb_meas))
    write("skenario_zero_balance.csv",
          ["kedalaman_m", "tegangan_sebelum_tare_V", "tegangan_setelah_tare_V"],
          zip(h, v_before, v_after))
    write("skenario_toleransi_sensitivitas.csv",
          ["kedalaman_m", "gaya_teoritis_N", "gaya_terukur_sens_min_N", "gaya_terukur_nominal_N", "gaya_terukur_sens_maks_N"],
          zip(h, t_tol, tol["minimum"], tol["nominal"], tol["maksimum"]))
    write("skenario_bias_noise.csv",
          ["kedalaman_m", "gaya_apung_teoritis_N", "gaya_apung_dengan_bias_N", "gaya_apung_dengan_noise_N"],
          zip(h, fb_base, fb_bias, fb_noise))
    write("sampel_noise_kestabilan.csv", ["nomor_sampel", "gaya_terukur_N"],
          enumerate(samples_t, start=1))
    bias_grid = np.linspace(-0.10, 0.10, 41)
    # Kasus A: bias sama pada pembacaan udara dan tercelup (common-mode).
    # Kasus B: pembacaan udara tanpa bias, sedangkan pembacaan tercelup
    # menerima bias diferensial b_dif. Nilai bias adalah asumsi simulasi.
    t_udara = float(t[0])
    t_tercelup = t
    with (hasil_dir / "sweep_bias.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["bias_asumsi_N", "galat_common_mode_N", "galat_differential_N"])
        for b in bias_grid:
            galat_common = float(hitung_galat_bias(t_udara, t_tercelup, b, b)[-1])
            galat_differential = float(hitung_galat_bias(t_udara, t_tercelup, 0.0, b)[-1])
            w.writerow([b, galat_common, galat_differential])
    write("perbandingan_kalibrasi.csv",
          ["kedalaman_m", "gaya_teoritis_N", "gaya_sebelum_kalibrasi_N", "gaya_setelah_kalibrasi_N"],
          zip(h, t_cal0, before, after))
    return hasil_dir

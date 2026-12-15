"""Parameter dan persamaan model Prinsip Archimedes."""

import numpy as np

PANJANG = 0.10
LEBAR = 0.05
TINGGI = 0.04
LUAS_PENAMPANG = PANJANG * LEBAR
VOLUME_BENDA = PANJANG * LEBAR * TINGGI

MASSA_JENIS_AIR = 998.207
MASSA_JENIS_ALUMINIUM = 2700.0
MASSA_JENIS_SABIC_PP5521 = 900.0
GRAVITASI = 9.80665

KEDALAMAN_MIN = 0.0
KEDALAMAN_MAKS = 0.06
INTERVAL_KEDALAMAN = 0.001
RHO_MIN = 500.0
RHO_MAKS = 950.0
INTERVAL_RHO = 50.0


def volume_tercelup(kedalaman):
    h = np.asarray(kedalaman, dtype=float)
    return LUAS_PENAMPANG * np.clip(h, 0.0, TINGGI)


def gaya_apung(rho_f, volume_dipindahkan):
    return rho_f * GRAVITASI * volume_dipindahkan


def massa_benda(rho_o):
    return rho_o * VOLUME_BENDA


def gaya_berat(massa):
    return massa * GRAVITASI


def hitung_model_1():
    kedalaman = np.arange(
        KEDALAMAN_MIN,
        KEDALAMAN_MAKS + INTERVAL_KEDALAMAN / 2,
        INTERVAL_KEDALAMAN
    )
    volume_disp = volume_tercelup(kedalaman)
    fb = gaya_apung(MASSA_JENIS_AIR, volume_disp)
    fg = gaya_berat(massa_benda(MASSA_JENIS_ALUMINIUM))
    tegangan = fg - fb
    return {
        "kedalaman_m": kedalaman,
        "volume_tercelup_m3": volume_disp,
        "gaya_apung_N": fb,
        "gaya_berat_N": fg,
        "tegangan_N": tegangan,
        "berat_semu_N": tegangan.copy(),
        "residu_kesetimbangan_N": tegangan + fb - fg,
    }


def hitung_model_2():
    rho = np.arange(RHO_MIN, RHO_MAKS + INTERVAL_RHO / 2, INTERVAL_RHO)
    if np.any(rho <= 0) or np.any(rho >= MASSA_JENIS_AIR):
        raise ValueError("Model mengapung bebas mensyaratkan 0 < rho_o < rho_f.")
    fraksi = rho / MASSA_JENIS_AIR
    persen = 100.0 * fraksi
    tinggi = fraksi * TINGGI
    volume_sub = fraksi * VOLUME_BENDA
    fg = gaya_berat(massa_benda(rho))
    fb = gaya_apung(MASSA_JENIS_AIR, volume_sub)
    return {
        "massa_jenis_benda_kg_m3": rho,
        "fraksi_tercelup": fraksi,
        "persentase_tercelup": persen,
        "tinggi_tercelup_m": tinggi,
        "volume_tercelup_m3": volume_sub,
        "gaya_berat_N": fg,
        "gaya_apung_N": fb,
        "residu_kesetimbangan_N": fb - fg,
    }


def verifikasi():
    d1, d2 = hitung_model_1(), hitung_model_2()
    fb_max = MASSA_JENIS_AIR * GRAVITASI * VOLUME_BENDA
    fg_al = MASSA_JENIS_ALUMINIUM * VOLUME_BENDA * GRAVITASI
    t_min = fg_al - fb_max
    fraksi_pp = MASSA_JENIS_SABIC_PP5521 / MASSA_JENIS_AIR
    h_pp = fraksi_pp * TINGGI
    idx = int(np.where(np.isclose(d2["massa_jenis_benda_kg_m3"], 900.0))[0][0])
    tol = 1e-10
    assert np.isclose(d1["gaya_apung_N"][-1], fb_max, atol=tol)
    assert np.isclose(d1["tegangan_N"][-1], t_min, atol=tol)
    assert np.isclose(d2["persentase_tercelup"][idx], 100 * fraksi_pp, atol=tol)
    assert np.isclose(d2["tinggi_tercelup_m"][idx], h_pp, atol=tol)
    assert np.max(np.abs(d1["residu_kesetimbangan_N"])) < tol
    assert np.max(np.abs(d2["residu_kesetimbangan_N"])) < tol
    assert np.all(np.diff(d1["gaya_apung_N"]) >= -tol)
    assert np.allclose(d1["gaya_apung_N"][d1["kedalaman_m"] >= TINGGI], fb_max, atol=tol)
    return {
        "gaya_apung_penuh_analitis_N": fb_max,
        "gaya_berat_aluminium_analitis_N": fg_al,
        "tegangan_minimum_analitis_N": t_min,
        "fraksi_tercelup_PP": fraksi_pp,
        "persentase_tercelup_PP": 100 * fraksi_pp,
        "tinggi_tercelup_PP_m": h_pp,
        "residu_maksimum_model_1_N": float(np.max(np.abs(d1["residu_kesetimbangan_N"]))),
        "residu_maksimum_model_2_N": float(np.max(np.abs(d2["residu_kesetimbangan_N"]))),
    }

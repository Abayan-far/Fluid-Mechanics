"""Menghitung dua model Archimedes dan mengekspor data untuk Gnuplot."""
from pathlib import Path
import csv
import subprocess
import shutil
import sys
import numpy as np
from model_archimedes import hitung_model_1, hitung_model_2, verifikasi
ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"

def simpan_csv(nama, kolom):
    RES.mkdir(parents=True, exist_ok=True)
    with (RES / nama).open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f); keys = list(kolom); writer.writerow(keys)
        for i in range(len(kolom[keys[0]])):
            writer.writerow([kolom[k][i] for k in keys])

def main():
    d1, d2 = hitung_model_1(), hitung_model_2()
    simpan_csv("tabel_model_1.csv", {"kedalaman_m":d1["kedalaman_m"], "volume_tercelup_m3":d1["volume_tercelup_m3"], "gaya_apung_N":d1["gaya_apung_N"], "gaya_berat_N":np.full_like(d1["kedalaman_m"], d1["gaya_berat_N"]), "tegangan_neraca_pegas_N":d1["tegangan_N"], "residu_kesetimbangan_N":d1["residu_kesetimbangan_N"]})
    simpan_csv("tabel_model_2.csv", {"massa_jenis_benda_kg_m3":d2["massa_jenis_benda_kg_m3"], "persentase_volume_tercelup":d2["persentase_tercelup"], "tinggi_tercelup_m":d2["tinggi_tercelup_m"], "volume_tercelup_m3":d2["volume_tercelup_m3"], "gaya_berat_N":d2["gaya_berat_N"], "gaya_apung_N":d2["gaya_apung_N"], "residu_kesetimbangan_N":d2["residu_kesetimbangan_N"]})
    hasil=verifikasi()
    for k,v in hasil.items(): print(f"{k}: {v:.12g}")
    exe=shutil.which("gnuplot")
    if not exe: raise SystemExit("Data CSV dibuat, tetapi Gnuplot tidak ditemukan pada PATH.")
    for f in sorted((ROOT/"gnuplot").glob("model_*.gp")):
        subprocess.run([exe, str(f)], cwd=ROOT, check=True)
    print("Empat grafik utama berhasil dibuat dengan Gnuplot.")
if __name__ == "__main__": main()

"""Menjalankan model instrumentasi, mengekspor CSV, dan memanggil Gnuplot."""
from pathlib import Path
import shutil
import subprocess
import sys

from model_instrumentasi import simpan_csv_instrumen, validasi_common_mode

ROOT = Path(__file__).resolve().parents[1]


def main():
    hasil = simpan_csv_instrumen(ROOT)
    if not validasi_common_mode():
        raise SystemExit("Pemeriksaan common-mode berdasarkan asumsi jembatan simetris gagal.")
    exe = shutil.which("gnuplot")
    if exe is None:
        print("CSV berhasil dibuat, tetapi Gnuplot tidak ditemukan pada PATH.")
        print("Jalankan skrip .gp di folder gnuplot setelah Gnuplot tersedia.")
        return 2
    for script in sorted((ROOT / "gnuplot").glob("instrumentasi_*.gp")):
        subprocess.run([exe, str(script)], cwd=ROOT, check=True)
    print(f"CSV instrumentasi: {hasil}")
    print("Lima skrip grafik instrumentasi telah dijalankan dengan Gnuplot.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

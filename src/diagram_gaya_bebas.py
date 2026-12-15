"""Menjalankan diagram gaya bebas yang dirender oleh Gnuplot."""
from pathlib import Path
import shutil, subprocess
ROOT=Path(__file__).resolve().parents[1]
def main():
    exe=shutil.which("gnuplot")
    if not exe: raise SystemExit("Gnuplot tidak ditemukan pada PATH.")
    for name in ("diagram_fbd_model_1.gp","diagram_fbd_model_2.gp"):
        subprocess.run([exe,str(ROOT/"gnuplot"/name)],cwd=ROOT,check=True)
    print("Diagram gaya bebas dibuat dengan Gnuplot.")
if __name__=="__main__": main()

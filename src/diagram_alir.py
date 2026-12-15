"""Menjalankan diagram alir metodologi yang dirender oleh Gnuplot."""
from pathlib import Path
import shutil, subprocess
ROOT=Path(__file__).resolve().parents[1]
def main():
    exe=shutil.which("gnuplot")
    if not exe: raise SystemExit("Gnuplot tidak ditemukan pada PATH.")
    subprocess.run([exe,str(ROOT/"gnuplot"/"diagram_alir.gp")],cwd=ROOT,check=True)
    print("Diagram alir dibuat dengan Gnuplot.")
if __name__=="__main__": main()

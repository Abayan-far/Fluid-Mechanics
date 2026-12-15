"""Menyiapkan data dan membuat seluruh visualisasi melalui Gnuplot."""
from pathlib import Path
import subprocess, shutil, sys
ROOT=Path(__file__).resolve().parents[1]
def main():
    exe=shutil.which("gnuplot")
    if not exe: raise SystemExit("Gnuplot tidak ditemukan pada PATH. Pasang Gnuplot terlebih dahulu.")
    subprocess.run([sys.executable,str(ROOT/"src"/"simulasi_archimedes.py")],cwd=ROOT,check=True)
    subprocess.run([sys.executable,str(ROOT/"src"/"visualisasi_3d.py")],cwd=ROOT,check=True)
    subprocess.run([sys.executable,str(ROOT/"src"/"run_instrumentasi.py")],cwd=ROOT,check=True)
    scripts=sorted((ROOT/"gnuplot").glob("visualisasi_3d_*.gp"))+sorted((ROOT/"gnuplot").glob("diagram_*.gp"))
    for script in scripts: subprocess.run([exe,str(script)],cwd=ROOT,check=True)
    print(f"Selesai: {len(scripts)} visualisasi dibuat menggunakan Gnuplot.")
if __name__=="__main__": main()

"""Membuat geometri balok, air, dan wadah untuk dirender oleh Gnuplot."""
from pathlib import Path
import csv
from model_archimedes import (
    PANJANG, LEBAR, TINGGI, MASSA_JENIS_AIR,
    MASSA_JENIS_ALUMINIUM, MASSA_JENIS_SABIC_PP5521,
)

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"


def tulis_titik(nama, baris):
    with (RES / nama).open("w", newline="", encoding="utf-8") as berkas:
        penulis = csv.writer(berkas, delimiter=" ")
        for baris_data in baris:
            if baris_data is None:
                berkas.write("\n")
            else:
                penulis.writerow([f"{nilai:.8f}" for nilai in baris_data])


def permukaan_balok(x0, x1, y0, y1, z0, z1):
    titik = {
        "bawah": [(x0,y0,z0),(x1,y0,z0),(x0,y1,z0),(x1,y1,z0)],
        "atas": [(x0,y0,z1),(x1,y0,z1),(x0,y1,z1),(x1,y1,z1)],
        "depan": [(x0,y0,z0),(x1,y0,z0),(x0,y0,z1),(x1,y0,z1)],
        "belakang": [(x0,y1,z0),(x1,y1,z0),(x0,y1,z1),(x1,y1,z1)],
        "kiri": [(x0,y0,z0),(x0,y1,z0),(x0,y0,z1),(x0,y1,z1)],
        "kanan": [(x1,y0,z0),(x1,y1,z0),(x1,y0,z1),(x1,y1,z1)],
    }
    hasil = []
    for bidang in titik.values():
        hasil.extend([bidang[0], bidang[1], None, bidang[2], bidang[3], None, None])
    return hasil


def bidang_air(x0, x1, y0, y1, zb, zw):
    bidang = [
        [(x0,y0,zb),(x1,y0,zb),(x0,y0,zw),(x1,y0,zw)],
        [(x0,y1,zb),(x1,y1,zb),(x0,y1,zw),(x1,y1,zw)],
        [(x0,y0,zb),(x0,y1,zb),(x0,y0,zw),(x0,y1,zw)],
        [(x1,y0,zb),(x1,y1,zb),(x1,y0,zw),(x1,y1,zw)],
        [(x0,y0,zb),(x1,y0,zb),(x0,y1,zb),(x1,y1,zb)],
        [(x0,y0,zw),(x1,y0,zw),(x0,y1,zw),(x1,y1,zw)],
    ]
    hasil = []
    for sisi in bidang:
        hasil.extend([sisi[0], sisi[1], None, sisi[2], sisi[3], None, None])
    return hasil


def garis_wadah(x0, x1, y0, y1, z0, z1):
    sudut = [(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),
             (x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
    rusuk = [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)]
    hasil = []
    for a,b in rusuk:
        hasil.extend([sudut[a], sudut[b], None])
    return hasil


def garis_neraca(x, y, z_bawah, z_atas):
    hasil = []
    # Badan neraca pegas berbentuk kotak dan kait vertikal.
    xa, xb, ya, yb = x-0.009, x+0.009, y-0.006, y+0.006
    hasil.extend(garis_wadah(xa, xb, ya, yb, z_atas-0.035, z_atas))
    hasil.extend([(x,y,z_atas-0.035),(x,y,z_bawah),None])
    # Pegas sederhana berupa zig-zag pada garis penghubung.
    z1, z2 = z_atas-0.040, z_bawah+0.012
    n = 8
    for i in range(n+1):
        z = z1 + (z2-z1)*i/n
        dx = 0 if i in (0,n) else (0.002 if i%2 else -0.002)
        hasil.append((x+dx,y,z))
    hasil.append(None)
    return hasil


def utama():
    RES.mkdir(exist_ok=True)
    x0, x1, y0, y1 = 0.01, 0.11, 0.01, 0.06
    tx0, tx1, ty0, ty1 = 0.0, 0.12, 0.0, 0.07
    z_dasar = -0.05

    # Model 1: balok seluruhnya terendam, permukaan air 1 cm di atas balok.
    z1_bawah, z1_atas, z1_air, z1_atas_wadah = 0.005, 0.045, 0.055, 0.075
    tulis_titik("geometri_model_1_block.dat", permukaan_balok(x0,x1,y0,y1,z1_bawah,z1_atas))
    tulis_titik("geometri_model_1_water.dat", bidang_air(tx0,tx1,ty0,ty1,z_dasar,z1_air))
    tulis_titik("geometri_model_1_tank.dat", garis_wadah(tx0,tx1,ty0,ty1,z_dasar,z1_atas_wadah))
    tulis_titik("geometri_model_1_scale.dat", garis_neraca((x0+x1)/2,(y0+y1)/2,z1_atas,z1_atas_wadah+0.045))

    # Model 2: garis air z=0 memotong balok sesuai fraksi Archimedes.
    fraksi = MASSA_JENIS_SABIC_PP5521 / MASSA_JENIS_AIR
    tinggi_tercelup = fraksi * TINGGI
    z2_bawah, z2_atas, z2_air, z2_atas_wadah = -tinggi_tercelup, TINGGI-tinggi_tercelup, 0.0, 0.04
    tulis_titik("geometri_model_2_block.dat", permukaan_balok(x0,x1,y0,y1,z2_bawah,z2_atas))
    tulis_titik("geometri_model_2_water.dat", bidang_air(tx0,tx1,ty0,ty1,z_dasar,z2_air))
    tulis_titik("geometri_model_2_tank.dat", garis_wadah(tx0,tx1,ty0,ty1,z_dasar,z2_atas_wadah))
    print("Geometri balok padat, volume air, dan wadah untuk kedua model berhasil disiapkan.")


if __name__ == "__main__":
    utama()

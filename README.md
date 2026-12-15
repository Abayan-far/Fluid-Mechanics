# Analisis Gaya Apung dan Berat Semu pada Benda dalam Fluida Berdasarkan Prinsip Archimedes

Repositori ini berisi naskah IEEEtran, kode simulasi Python, data CSV, serta visualisasi untuk penelitian pemodelan statis berdasarkan Prinsip Archimedes.

## Deskripsi penelitian

Penelitian membandingkan dua konfigurasi kesetimbangan benda di dalam air:

1. **Model 1 — Aluminium ditahan neraca pegas.** Balok aluminium dicelupkan bertahap. Gaya apung mengurangi tegangan yang dibaca neraca, tetapi tidak mengubah berat gravitasi benda.
2. **Model 2 — Polipropilena mengapung bebas.** Balok SABIC PPcompound 5521 mengapung sebagian. Fraksi volume tercelup ditentukan oleh perbandingan massa jenis benda terhadap massa jenis air.

Penelitian ini merupakan pemodelan matematis dan simulasi komputasional. **Tidak dilakukan eksperimen laboratorium.** Verifikasi yang disertakan merupakan pemeriksaan konsistensi numerik terhadap persamaan analitis, bukan validasi eksperimental.

## Tujuan penelitian

- Menghitung perubahan gaya apung dan berat semu pada benda yang ditahan neraca pegas.
- Menghitung fraksi dan tinggi pencelupan benda yang mengapung bebas.
- Membandingkan kedua konfigurasi dalam kerangka geometri balok dan fluida yang konsisten.
- Menyediakan kode dan data agar perhitungan serta visualisasi dapat direproduksi.

## Ringkasan model dan hasil utama

### Model 1 — Balok aluminium

- Material: aluminium.
- Massa jenis benda: 2700 kg/m³.
- Dimensi balok: 0,10 × 0,05 × 0,04 m (10 × 5 × 4 cm).
- Fluida: air pada 20 °C, massa jenis 998,207 kg/m³.
- Gaya apung maksimum: 1,957813 N (sekitar 1,958 N).
- Berat gravitasi: 5,295591 N (sekitar 5,296 N).
- Berat semu/tegangan neraca minimum: 3,337778 N (sekitar 3,338 N).

Model menggunakan hubungan kesetimbangan `T + F_B - F_g = 0`, sehingga `T = F_g - F_B`.

### Model 2 — Balok polipropilena mengapung bebas

- Material acuan: SABIC PPcompound 5521.
- Massa jenis nominal benda: 900 kg/m³.
- Massa jenis air: 998,207 kg/m³.
- Fraksi volume tercelup: 0,9016166 atau sekitar 90,16%.
- Tinggi tercelup: 0,0360647 m atau sekitar 3,606 cm.

Model menggunakan kesetimbangan `F_B = F_g` dan hubungan `V_sub/V_o = rho_o/rho_f`. Variasi 500–950 kg/m³ merupakan variasi parametrik matematis, bukan klaim bahwa sepuluh jenis material polipropilena berbeda diuji.

## Metodologi pemodelan matematis

Tekanan ukur hidrostatik dihitung menggunakan `p = rho_f g h`. Gaya apung dihitung dengan `F_B = rho_f g V_disp`, sedangkan berat gravitasi dihitung dengan `F_g = rho_o V_o g`.

Untuk Model 1, volume tercelup dibatasi oleh geometri balok: `V_disp = A min(max(h, 0), H)`. Untuk Model 2, fraksi volume tercelup pada kondisi mengapung sebagian adalah `V_sub/V_o = rho_o/rho_f`, dan tinggi tercelup `h_sub = (rho_o/rho_f) H`.

Implementasi numerik dan ekspor data CSV menggunakan Python dan NumPy. Seluruh grafik 2D, visualisasi 3D, diagram gaya bebas, diagram alir, serta grafik instrumentasi dirender menggunakan Gnuplot.

## Parameter dan sumber referensi

| Parameter | Nilai | Sumber/keterangan |
|---|---:|---|
| Massa jenis air pada 20 °C | 998,207 kg/m³ | OIML R 49-2, Tabel F.1 |
| Massa jenis aluminium | 2700 kg/m³ | Nilai acuan yang digunakan pada model |
| Massa jenis SABIC PPcompound 5521 | 900 kg/m³ | Data material SABIC, nilai tipikal |
| Percepatan gravitasi | 9,80665 m/s² | Nilai gravitasi standar |
| Panjang balok | 0,10 m | Geometri model |
| Lebar balok | 0,05 m | Geometri model |
| Tinggi balok | 0,04 m | Geometri model |

Referensi ilmiah dan data lengkap dicantumkan dalam `paper/referensi.bib` serta daftar pustaka di dalam naskah.

## Struktur repositori

```text
.
├── .gitignore
├── README.md
├── STAGE12_README.md          # Dokumentasi teknis model instrumentasi
├── requirements.txt
├── paper/
│   ├── PAPER.tex
│   ├── PAPER_Archimedes.pdf
│   └── referensi.bib
├── src/
│   ├── diagram_alir.py
│   ├── diagram_gaya_bebas.py
│   ├── model_archimedes.py
│   ├── model_instrumentasi.py
│   ├── run_instrumentasi.py
│   ├── run_visualisasi.py
│   ├── simulasi_archimedes.py
│   └── visualisasi_3d.py
├── tests/
│   ├── __init__.py
│   └── test_model_instrumentasi.py
├── results/
│   ├── *.csv                  # Data hasil simulasi
│   └── *.dat                  # Geometri visualisasi
├── figures/                   # 19 PNG: grafik, diagram, 3D, cuplikan kode
└── gnuplot/                   # 14 skrip perenderan .gp
```

## Persyaratan instalasi

- Python 3.10 atau lebih baru.
- NumPy 1.24 atau lebih baru.
- Gnuplot dengan dukungan terminal `pngcairo` (untuk menghasilkan seluruh berkas PNG).

Pengujian reproduksi model menggunakan Python dan NumPy. Gnuplot diperlukan untuk menghasilkan seluruh visualisasi.
- Untuk mengompilasi paper: distribusi LaTeX seperti TeX Live atau MiKTeX dengan kelas `IEEEtran` dan paket yang digunakan dalam preambel.

MATLAB, Simulink, dan Simscape tidak diperlukan. Gnuplot wajib tersedia untuk menghasilkan seluruh grafik, visualisasi 3D, dan diagram.

Pasang dependensi dari direktori utama repositori:

```bash
python -m pip install -r requirements.txt
```

## Cara menjalankan kode

Jalankan perintah dari direktori utama repositori.

### 1. Simulasi numerik, tabel CSV, dan empat grafik

```bash
python src/simulasi_archimedes.py
```

Skrip ini:
- menghitung Model 1 dan Model 2;
- menjalankan pemeriksaan otomatis terhadap hasil analitis;
- menghasilkan `results/tabel_model_1.csv` dan `results/tabel_model_2.csv`;
- menghasilkan empat grafik kuantitatif di `figures/`.

### 2. Visualisasi geometri 3D

```bash
python src/visualisasi_3d.py
```

Menghasilkan dua visualisasi 3D konfigurasi Model 1 dan Model 2 di `figures/`.

### 3. Diagram gaya bebas

```bash
python src/diagram_gaya_bebas.py
```

Menghasilkan `fbd_model_1.png` dan `fbd_model_2.png` di `figures/`.

### 4. Diagram alir penelitian

```bash
python src/diagram_alir.py
```

Menghasilkan `diagram_alir_metodologi.png` di `figures/`.

Semua skrip menggunakan lokasi relatif yang diturunkan dari lokasi berkas sumber. Karena itu, perintah dapat dijalankan dari direktori utama repositori tanpa mengubah jalur berkas secara manual.

## Daftar keluaran simulasi

**Tabel:**
- `results/tabel_model_1.csv`
- `results/tabel_model_2.csv`

**Grafik numerik:**
- `figures/grafik_1_gaya_apung_vs_kedalaman.png`
- `figures/grafik_2_berat_semu_vs_kedalaman.png`
- `figures/grafik_3_persentase_tercelup_vs_massa_jenis.png`
- `figures/grafik_4_tinggi_tercelup_vs_massa_jenis.png`

**Visualisasi dan diagram:**
- `figures/visualisasi_3d_model_1.png`
- `figures/visualisasi_3d_model_2.png`
- `figures/fbd_model_1.png`
- `figures/fbd_model_2.png`
- `figures/diagram_alir_metodologi.png`

## Kompilasi naskah LaTeX

Masuk ke direktori `paper/`, kemudian jalankan:

```bash
pdflatex PAPER.tex
pdflatex PAPER.tex
```

Naskah menggunakan format IEEEtran. Seluruh gambar dirujuk dari direktori `figures/` melalui jalur relatif `../figures/`.

## Batasan penelitian

- Model bersifat statis dan menggunakan geometri balok ideal.
- Fluida dianggap diam, homogen, dan bermassa jenis konstan.
- Pengaruh viskositas, tegangan permukaan, perubahan temperatur, dan gaya apung udara diabaikan sesuai asumsi dalam paper.
- Benda diasumsikan tidak menyentuh dasar maupun dinding wadah.
- Variasi massa jenis Model 2 adalah variasi parametrik matematis.
- Tidak dilakukan eksperimen laboratorium. Hasil belum divalidasi menggunakan data pengukuran nyata.

## Reproduksibilitas dan konsistensi

Nilai kunci yang diperiksa otomatis oleh program meliputi gaya apung maksimum Model 1, berat aluminium, tegangan minimum neraca, fraksi volume tercelup SABIC PPcompound 5521, tinggi tercelup, serta residu kesetimbangan kedua model. Pemeriksaan tersebut menguji konsistensi implementasi numerik terhadap persamaan model dan tidak menggantikan validasi eksperimental.

## Lisensi dan penggunaan

Repositori ini disiapkan sebagai dokumentasi dan bahan reproduksi tugas besar. Jika menggunakan atau mengadaptasi materi, cantumkan sumber dan referensi ilmiah yang relevan.

## Model instrumentasi Model 1

Stage 12 menambahkan model matematis simulatif untuk load cell VALCOM VS2M-10N dan ADC HX711. Penambahan ini tidak mengubah persamaan maupun data fisika Model 1 dan Model 2 yang telah ada. Rincian parameter, asumsi, koneksi fungsional, serta batas validasi terdapat pada `STAGE12_README.md`.

Jalankan dari direktori utama:

```bash
python src/run_instrumentasi.py
python -m unittest discover -s tests -v
```

### Menjalankan seluruh visualisasi

Pastikan Gnuplot telah terpasang dan perintah `gnuplot` dapat dijalankan dari terminal VS Code. Dari direktori utama repositori, jalankan:

```powershell
python -m pip install -r requirements.txt
python src/run_visualisasi.py
```

Perintah tersebut menghasilkan grafik utama, visualisasi 3D, diagram gaya bebas, diagram alir, serta grafik instrumentasi. Untuk menjalankan pengujian model instrumentasi:

```powershell
python -m pip install pytest
python -m unittest discover -s tests -v
```

Seluruh visualisasi pada repositori ini menggunakan Gnuplot, termasuk empat grafik utama, dua visualisasi geometri 3D, dua diagram gaya bebas, diagram alir metodologi, dan lima grafik instrumentasi. Folder `figures/` memuat 19 PNG, termasuk lima grafik instrumentasi dan lima cuplikan kode Python. Grafik bias membedakan common-mode bias (galat mendekati nol) dan differential bias (galat mengikuti selisih bias). Python digunakan untuk perhitungan, pengujian, dan ekspor data CSV, sedangkan Gnuplot digunakan untuk perenderan visual. Untuk membuat ulang seluruh keluaran, jalankan `python src/run_visualisasi.py` dari direktori utama dengan Gnuplot yang dapat dipanggil melalui `PATH`.


## Integrasi model instrumentasi dalam paper

Paper telah diperluas untuk memasukkan model pengukuran VALCOM VS2M-10N dan HX711, tabel parameter yang memisahkan spesifikasi datasheet dari asumsi desain, lima hasil simulasi instrumentasi, serta pembahasan kalibrasi, bias, noise, dan keterbatasan. Naskah utama berada di `paper/PAPER.tex`, PDF di `paper/PAPER_Archimedes.pdf`, dan referensi produsen juga dicatat pada `paper/referensi.bib`. Semua angka pembahasan instrumentasi diambil dari CSV pada `results/`. Tidak ada eksperimen perangkat keras.

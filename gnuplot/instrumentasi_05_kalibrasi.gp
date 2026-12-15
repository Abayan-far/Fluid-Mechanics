set terminal pngcairo size 1400,850 enhanced font 'Arial,12'
set output 'figures/instrumentasi_05_sebelum_sesudah_kalibrasi.png'
set datafile separator comma
set key right top
set grid
set title 'Pengaruh Kalibrasi Dua Titik terhadap Pembacaan Gaya'
set xlabel 'Kedalaman sisi bawah balok, h (m)'
set ylabel 'Gaya tarik load cell (N)'
plot 'results/perbandingan_kalibrasi.csv' every ::1 using 1:2 with lines lw 3 title 'Teoretis', \
     'results/perbandingan_kalibrasi.csv' every ::1 using 1:3 with lines dt 2 lw 2 title 'Sebelum kalibrasi', \
     'results/perbandingan_kalibrasi.csv' every ::1 using 1:4 with lines lw 2 title 'Sesudah kalibrasi'

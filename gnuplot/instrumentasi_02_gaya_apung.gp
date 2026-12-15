set terminal pngcairo size 1400,850 enhanced font 'Arial,12'
set output 'figures/instrumentasi_02_gaya_apung_teori_simulatif.png'
set datafile separator comma
set key left top
set grid
set title 'Perbandingan Gaya Apung Teoretis dan Simulatif'
set xlabel 'Kedalaman sisi bawah balok, h (m)'
set ylabel 'Gaya apung (N)'
plot 'results/instrumentasi_model_1.csv' every ::1 using 1:3 with lines lw 3 title 'Teoretis', \
     'results/instrumentasi_model_1.csv' every ::1 using 1:7 with lines lw 2 dt 2 title 'Simulatif HX711'

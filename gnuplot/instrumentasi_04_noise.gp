set terminal pngcairo size 1400,850 enhanced font 'Arial,12'
set output 'figures/instrumentasi_04_kestabilan_noise.png'
set datafile separator comma
set key right top
set grid
set title 'Kestabilan Pembacaan pada Kedalaman Penuh'
set xlabel 'Nomor sampel (10 SPS)'
set ylabel 'Gaya terukur (N)'
plot 'results/sampel_noise_kestabilan.csv' every ::1 using 1:2 with linespoints lw 1.5 pt 7 title 'Sampel simulatif'

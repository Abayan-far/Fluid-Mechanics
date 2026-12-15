set terminal pngcairo size 1400,850 enhanced font 'Arial,12'
set output 'figures/instrumentasi_03_pengaruh_bias.png'
set datafile separator comma
set key left top
set grid
set title 'Pengaruh Bias pada Estimasi Gaya Apung'
set xlabel 'Besar bias yang diasumsikan (N)'
set ylabel 'Galat estimasi gaya apung (N)'
set xrange [-0.10:0.10]
set yrange [-0.12:0.12]
set ytics 0.02
set zeroaxis
plot 'results/sweep_bias.csv' every ::1 using 1:2 with lines lw 3 lc rgb '#168A55' title 'Common-mode: bias sama, galat nol', \
     'results/sweep_bias.csv' every ::1 using 1:3 with lines lw 3 lc rgb '#C04444' title 'Differential: bias berbeda'
set output

set terminal pngcairo size 1400,850 enhanced font 'Arial,12'
set output 'figures/instrumentasi_01_tegangan_vs_kedalaman.png'
set datafile separator comma
set key left top
set grid
set title 'Tegangan Jembatan Load Cell terhadap Kedalaman'
set xlabel 'Kedalaman sisi bawah balok, h (m)'
set ylabel 'Tegangan diferensial (mV)'
plot 'results/instrumentasi_model_1.csv' every ::1 using 1:($4*1000) with lines lw 3 title 'Keluaran jembatan'

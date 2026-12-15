set terminal pngcairo size 1400,850 enhanced font 'Arial,12'
set output 'figures/grafik_4_tinggi_tercelup_vs_massa_jenis.png'
set datafile separator comma; set grid; set key left top
set title 'Tinggi Tercelup terhadap Massa Jenis'; set xlabel 'Massa jenis benda, rho_o (kg/m^3)'; set ylabel 'Tinggi tercelup (cm)'
set label 1 'SABIC PPcompound 5521: 3,606 cm' at 650,3.2
plot 'results/tabel_model_2.csv' every ::1 using 1:($3*100) with linespoints lw 3 pt 7 title 'Model 2'

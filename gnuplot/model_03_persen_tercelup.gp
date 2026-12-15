set terminal pngcairo size 1400,850 enhanced font 'Arial,12'
set output 'figures/grafik_3_persentase_tercelup_vs_massa_jenis.png'
set datafile separator comma; set grid; set key left top; set yrange [0:100]
set title 'Persentase Volume Tercelup terhadap Massa Jenis'; set xlabel 'Massa jenis benda, rho_o (kg/m^3)'; set ylabel 'Volume tercelup (%)'
set label 1 'SABIC PPcompound 5521: 900 kg/m^3; 90,16%' at 650,84
plot 'results/tabel_model_2.csv' every ::1 using 1:2 with linespoints lw 3 pt 7 title 'Model 2'

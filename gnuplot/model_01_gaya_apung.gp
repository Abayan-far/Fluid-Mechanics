set terminal pngcairo size 1400,850 enhanced font 'Arial,12'
set output 'figures/grafik_1_gaya_apung_vs_kedalaman.png'
set datafile separator comma; set grid; set key left top
set title 'Gaya Apung terhadap Kedalaman Pencelupan'; set xlabel 'Kedalaman sisi bawah balok, h (cm)'; set ylabel 'Gaya apung, F_B (N)'
set arrow 1 from 4, graph 0 to 4, graph 1 nohead dt 2 lc rgb '#555555'
plot 'results/tabel_model_1.csv' every ::1 using ($1*100):3 with lines lw 3 lc rgb '#7A1FA2' title 'Gaya apung', 1/0 with lines dt 2 title 'Balok tercelup penuh'

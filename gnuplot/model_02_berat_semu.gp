set terminal pngcairo size 1400,850 enhanced font 'Arial,12'
set output 'figures/grafik_2_berat_semu_vs_kedalaman.png'
set datafile separator comma; set grid; set key left top
set title 'Berat Semu terhadap Kedalaman Pencelupan'; set xlabel 'Kedalaman sisi bawah balok, h (cm)'; set ylabel 'Berat semu, W_app (N)'
plot 'results/tabel_model_1.csv' every ::1 using ($1*100):5 with lines lw 3 title 'Berat semu / tegangan neraca'

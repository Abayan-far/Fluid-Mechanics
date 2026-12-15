set terminal pngcairo size 1800,1250 enhanced font 'Arial,14'
set output 'figures/visualisasi_3d_model_2.png'
set title 'MODEL 2 — BALOK POLIPROPILENA MENGAPUNG BEBAS' font ',18'
set xlabel 'Panjang wadah (m)'; set ylabel 'Lebar wadah (m)'; set zlabel 'Ketinggian (m)'
set xrange [-0.035:0.205]; set yrange [-0.025:0.095]; set zrange [-0.065:0.085]
set view 63,38,1.08,1.0
set ticslevel 0
set grid
set key off
set border lw 1.2
unset colorbox
set pm3d depthorder
set style fill transparent solid 0.16
set style line 1 lc rgb '#344955' lw 2.3
# Gaya ditempatkan di lajur kosong di sisi kanan wadah, tidak di atas balok.
set arrow 1 from 0.135,0.022,-0.018 to 0.135,0.022,0.040 head filled size screen 0.020,15,45 lw 3.2 lc rgb '#168A62'
set label 1 'Gaya apung  F_B = 1,765 N' at 0.139,0.022,0.044 left
set arrow 2 from 0.135,0.052,-0.016 to 0.135,0.052,-0.054 head filled size screen 0.020,15,45 lw 3.2 lc rgb '#D64B40'
set label 2 'Gaya berat  F_g = 1,765 N' at 0.139,0.052,-0.059 left
# Garis penunjuk memisahkan posisi titik kerja dari panah agar informasi tetap terbaca.
set arrow 3 from 0.060,0.035,-0.018 to 0.135,0.022,-0.018 nohead lw 1.3 dt 2 lc rgb '#168A62'
set arrow 4 from 0.060,0.035,-0.016 to 0.135,0.052,-0.016 nohead lw 1.3 dt 2 lc rgb '#D64B40'
set label 3 '90,16% volume tercelup' at 0.060,0.075,0.060 center
set label 4 'AIR' at 0.105,0.067,-0.004
set label 5 'UDARA' at 0.105,0.067,0.025
set label 6 'Balok polipropilena' at 0.045,0.035,-0.040 center
splot 'results/geometri_model_2_water.dat' using 1:2:3 with pm3d fc rgb '#75C9EA', \
      'results/geometri_model_2_block.dat' using 1:2:3 with pm3d fc rgb '#D5A64A', \
      'results/geometri_model_2_tank.dat' using 1:2:3 with lines ls 1
set output

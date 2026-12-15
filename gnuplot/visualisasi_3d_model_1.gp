set terminal pngcairo size 1800,1250 enhanced font 'Arial,14'
set output 'figures/visualisasi_3d_model_1.png'
set title 'MODEL 1 — BALOK ALUMINIUM TERENDAM DAN DITAHAN NERACA PEGAS' font ',18'
set xlabel 'Panjang wadah (m)'; set ylabel 'Lebar wadah (m)'; set zlabel 'Ketinggian (m)'
set xrange [-0.035:0.205]; set yrange [-0.025:0.095]; set zrange [-0.065:0.155]
set view 63,38,1.08,1.0
set ticslevel 0
set grid
set key off
set border lw 1.2
unset colorbox
set pm3d depthorder
set style fill transparent solid 0.16
set style line 1 lc rgb '#344955' lw 2.3
set style line 2 lc rgb '#263238' lw 2.5
set style line 3 lc rgb '#D99A20' lw 3.0
set style line 4 lc rgb '#168A62' lw 3.2
set style line 5 lc rgb '#D64B40' lw 3.2
# Gaya dipindahkan ke lajur anotasi di sisi kanan wadah agar tidak tertutup balok.
# Garis tipis menghubungkan setiap panah dengan titik kerja konseptual pada balok.
set arrow 1 from 0.135,0.018,0.025 to 0.135,0.018,0.082 head filled size screen 0.020,15,45 lw 3.2 lc rgb '#168A62'
set label 1 'Gaya apung  F_B = 1,958 N' at 0.139,0.018,0.086 left
set arrow 2 from 0.135,0.038,0.045 to 0.135,0.038,-0.025 head filled size screen 0.020,15,45 lw 3.2 lc rgb '#D64B40'
set label 2 'Gaya berat  F_g = 5,296 N' at 0.139,0.038,-0.030 left
set arrow 3 from 0.135,0.058,0.045 to 0.135,0.058,0.105 head filled size screen 0.020,15,45 lw 3.2 lc rgb '#D99A20'
set label 3 'Tegangan  T = 3,338 N' at 0.139,0.058,0.109 left
# Garis penunjuk dari pusat balok menuju lajur vektor.
set arrow 4 from 0.060,0.035,0.025 to 0.135,0.018,0.025 nohead lw 1.3 dt 2 lc rgb '#168A62'
set arrow 5 from 0.060,0.035,0.025 to 0.135,0.038,0.045 nohead lw 1.3 dt 2 lc rgb '#D64B40'
set arrow 6 from 0.060,0.035,0.045 to 0.135,0.058,0.045 nohead lw 1.3 dt 2 lc rgb '#D99A20'
set label 4 'NERACA PEGAS' at 0.045,0.035,0.148 center
set label 5 'AIR' at 0.105,0.067,0.056
set label 6 'Balok aluminium' at 0.045,0.035,0.000 center
splot 'results/geometri_model_1_water.dat' using 1:2:3 with pm3d fc rgb '#75C9EA', \
      'results/geometri_model_1_block.dat' using 1:2:3 with pm3d fc rgb '#AEB7C2', \
      'results/geometri_model_1_tank.dat' using 1:2:3 with lines ls 1, \
      'results/geometri_model_1_scale.dat' using 1:2:3 with lines ls 3
set output

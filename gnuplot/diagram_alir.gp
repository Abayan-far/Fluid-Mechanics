set terminal pngcairo size 1200,1600 enhanced font 'Arial,12'
set output 'figures/diagram_alir_metodologi.png'
set xrange [0:10]; set yrange [0:14]; unset xtics; unset ytics; unset border; set key off
set title 'DIAGRAM ALIR METODOLOGI PENELITIAN'
set object 1 rect from 1.2,11.9 to 8.8,12.8 fc rgb '#EAF4F8' fs solid 1.0 border lc rgb '#344955' lw 1.5
set label 1 'Studi literatur dan penetapan parameter' at 5,12.35 center
set object 2 rect from 1.2,9.9 to 8.8,10.8 fc rgb '#EAF4F8' fs solid 1.0 border lc rgb '#344955' lw 1.5
set label 2 'Penyusunan model matematis Prinsip Archimedes' at 5,10.35 center
set object 3 rect from 1.2,7.9 to 8.8,8.8 fc rgb '#EAF4F8' fs solid 1.0 border lc rgb '#344955' lw 1.5
set label 3 'Implementasi perhitungan menggunakan Python dan NumPy' at 5,8.35 center
set object 4 rect from 1.2,5.9 to 8.8,6.800000000000001 fc rgb '#EAF4F8' fs solid 1.0 border lc rgb '#344955' lw 1.5
set label 4 'Ekspor data CSV dan visualisasi menggunakan Gnuplot' at 5,6.3500000000000005 center
set object 5 rect from 1.2,3.9 to 8.8,4.8 fc rgb '#EAF4F8' fs solid 1.0 border lc rgb '#344955' lw 1.5
set label 5 'Verifikasi terhadap hasil perhitungan analitis' at 5,4.35 center
set object 6 rect from 1.2,1.9 to 8.8,2.8 fc rgb '#EAF4F8' fs solid 1.0 border lc rgb '#344955' lw 1.5
set label 6 'Analisis hasil dan penarikan kesimpulan' at 5,2.35 center
set arrow 1 from 5,11.9 to 5,10.8 head filled lw 1.5 lc rgb '#344955'
set arrow 2 from 5,9.9 to 5,8.8 head filled lw 1.5 lc rgb '#344955'
set arrow 3 from 5,7.9 to 5,6.800000000000001 head filled lw 1.5 lc rgb '#344955'
set arrow 4 from 5,5.9 to 5,4.8 head filled lw 1.5 lc rgb '#344955'
set arrow 5 from 5,3.9 to 5,2.8 head filled lw 1.5 lc rgb '#344955'
set label 10 'Catatan: pemodelan dan simulasi komputasional; tidak dilakukan eksperimen laboratorium.' at 5,0.65 center
plot 1/0 notitle

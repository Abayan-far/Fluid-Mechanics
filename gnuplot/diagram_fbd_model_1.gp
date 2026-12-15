set terminal pngcairo size 1400,850 enhanced font 'Arial,12'
set output 'figures/fbd_model_1.png'
set title 'Diagram Gaya Bebas Model 1 — Aluminium Ditahan Neraca Pegas'
set xrange [0:1.35]; set yrange [-0.45:1.35]; unset xtics; unset ytics; unset border; set key off
set object 1 rect from 0.25,0.35 to 0.75,0.65 fs empty border lw 2
set label 5 'Balok aluminium' at 0.5,0.49 center
set arrow 1 from 0.38,0.65 to 0.38,1.15 head filled lw 3 lc rgb '#D99A20'
set arrow 2 from 0.50,0.65 to 0.50,0.98 head filled lw 3 lc rgb '#168A62'
set arrow 3 from 0.64,0.35 to 0.64,-0.15 head filled lw 3 lc rgb '#D64B40'
fg = 5.295591
fb = 1.95781333531
set label 1 sprintf('T = %.3f N',fg-fb) at 0.42,1.19
set label 2 sprintf('F_B = %.3f N',fb) at 0.54,1.00
set label 3 sprintf('F_g = %.3f N',fg) at 0.68,-0.10
set label 4 'Kesetimbangan: T + F_B - F_g = 0' at 0.20,-0.32
plot 1/0 notitle

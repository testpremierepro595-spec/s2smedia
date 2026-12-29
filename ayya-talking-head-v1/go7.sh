cd /tmp/claude-0/s/523591589636/scratchpad/w
P=""; for r in "0 145" "145 290" "290 440" "440 590"; do set -- $r; PAGE=i.html K=1 NS=8 node rund.mjs video $1 $2 l1080 > d_l$1.txt 2>&1 < /dev/null & P="$P $!"; done; wait $P
[ $(ls l1080/*.jpg | wc -l) = 590 ] || { echo incomplete; tail -n3 d_l*.txt; exit 1; }
V=../Ayya_v1_DRAFT7_1080p.mp4
ffmpeg -y -v error -framerate 25 -i l1080/%04d.jpg -i mixI.wav -map 0:v -map 1:a -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset medium -crf 14 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -t 23.6 -movflags +faststart $V && ffprobe -v error -show_entries stream=width,height,nb_frames:format=size,duration -of compact $V
ffmpeg -hide_banner -nostats -i $V -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
ffmpeg -y -v error -i $V -vf "fps=2.5,scale=165:-1,tile=15x4" -frames:v 1 c10a.png; ffmpeg -y -v error -ss 16.2 -i $V -vf "fps=12.5,scale=165:-1,tile=15x2" -frames:v 1 c10b.png; ffmpeg -y -v error -i c10a.png -i c10b.png -filter_complex vstack c10.png; echo done

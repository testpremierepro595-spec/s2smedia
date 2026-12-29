cd /tmp/claude-0/s/523591589636/scratchpad/w
P=""; for r in "0 150" "150 300" "300 445" "445 590"; do set -- $r; PAGE=h.html K=.44444 NS=4 node rund.mjs video $1 $2 k480 > d_k$1.txt 2>&1 < /dev/null & P="$P $!"; done; wait $P
[ $(ls k480/*.jpg | wc -l) = 590 ] || { echo incomplete; tail -n3 d_k*.txt; exit 1; }
V=../Ayya_v1_DRAFT6_480p.mp4
ffmpeg -y -v error -framerate 25 -i k480/%04d.jpg -i mixH.wav -map 0:v -map 1:a -vf "scale=480:854:out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset medium -crf 22 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 128k -t 23.6 -movflags +faststart $V && ffprobe -v error -show_entries stream=width,height,nb_frames:format=size,duration -of compact $V
ffmpeg -y -v error -i $V -vf "fps=2.5,scale=165:-1,tile=15x4" -frames:v 1 c9.png; echo done

#!/bin/bash
# seoultrend.picks reel (light style). Account-specific copy of make_reel.sh; music from tools/music.py.
# usage: tools/make_beauty_reel.sh <dir with slideNN.png> "<HOOK HEADER>" "<sub line>" <output reel.mp4>
set -e
SRC=$(realpath "$1"); HEADER=$2; SUB=$3; OUT=$(realpath -m "$4"); TOOLS=$(dirname "$(realpath "$0")"); W=$(mktemp -d)
python3 - "$SRC" "$W" "$HEADER" "$SUB" <<'PY'
import sys, glob
from PIL import Image, ImageDraw, ImageFont
src, w, header, sub = sys.argv[1:]
fb = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf', 64)
fs = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', 34)
for i, f in enumerate(sorted(glob.glob(f'{src}/slide[0-9][0-9].png')), 1):
    c = Image.new('RGB', (1080, 1920), (251, 246, 240)); d = ImageDraw.Draw(c)
    c.paste(Image.open(f).convert('RGB'), (0, 285))
    d.text((540, 150), header, font=fb, fill=(180, 84, 106), anchor='mm')
    d.text((540, 220), sub, font=fs, fill=(155, 142, 136), anchor='mm')
    d.text((540, 1745), "Follow @seoultrend.picks for weekly Seoul beauty picks", font=fs, fill=(43, 36, 34), anchor='mm')
    d.text((540, 1800), "General info, not medical advice", font=fs, fill=(155, 142, 136), anchor='mm')
    c.save(f'{w}/f{i:02d}.png')
PY
cd "$W"; : > list.txt; N=$(ls f[0-9][0-9].png | wc -l); LAST=$(printf %02d $N)
for f in $(ls f[0-9][0-9].png); do i=${f:1:2}
  d=2.9; [ $i = 01 ] && d=3.3; [ $i = $LAST ] && d=4.0
  fo=$(python3 -c "print($d-0.3)"); FIN="fade=in:st=0:d=0.3,"; [ $i = 01 ] && FIN=
  ffmpeg -y -loglevel error -framerate 30 -i f$i.png -vf "format=yuv420p,loop=-1:1,trim=duration=$d,zoompan=z='min(zoom+0.0005,1.03)':d=1:s=1080x1920:fps=30,${FIN}fade=out:st=$fo:d=0.3" -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p -r 30 s$i.mp4
  echo "file 's$i.mp4'" >> list.txt
done
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy v.mp4
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 v.mp4)
python3 "$TOOLS/music.py" "$DUR"
ffmpeg -y -loglevel error -i v.mp4 -i bgm.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -af "loudnorm=I=-18:TP=-2" -shortest -movflags +faststart "$OUT"
echo "reel ok: $OUT"

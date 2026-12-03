#!/bin/bash
# usage: tools/make_reel.sh <dir with slide01..10.png> "<date label, e.g. Dec 3, 2026>" <output reel.mp4>
# Builds a 1080x1920 30fps reel from the 10 slides and adds the original background music from tools/music.py
set -e
SRC=$(realpath "$1"); LABEL=$2; OUT=$(realpath -m "$3"); TOOLS=$(dirname "$(realpath "$0")"); W=$(mktemp -d)
python3 - "$SRC" "$LABEL" "$W" <<'PY'
import sys
from PIL import Image, ImageDraw, ImageFont
src, label, w = sys.argv[1:]
fb = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf', 58)
fs = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', 34)
for i in range(1, 11):
    c = Image.new('RGB', (1080, 1920), (10, 14, 23)); d = ImageDraw.Draw(c)
    c.paste(Image.open(f'{src}/slide{i:02d}.png'), (0, 285))
    d.text((540, 150), "DAILY MARKET BRIEF", font=fb, fill=(34, 227, 154), anchor='mm')
    d.text((540, 215), f"{label} · US close", font=fs, fill=(138, 147, 166), anchor='mm')
    d.text((540, 1745), "Follow @1nvestingforever for daily briefs", font=fs, fill=(242, 244, 248), anchor='mm')
    d.text((540, 1800), "Not financial advice", font=fs, fill=(107, 116, 135), anchor='mm')
    c.save(f'{w}/f{i:02d}.png')
PY
cd "$W"
for i in 01 02 03 04 05 06 07 08 09 10; do
  d=3.2; [ $i = 01 ] && d=3.5; [ $i = 10 ] && d=4.5
  fo=$(python3 -c "print($d-0.3)")
  ffmpeg -y -loglevel error -framerate 30 -i f$i.png -vf "format=yuv420p,loop=-1:1,trim=duration=$d,zoompan=z='min(zoom+0.0006,1.04)':d=1:s=1080x1920:fps=30,fade=in:st=0:d=0.3,fade=out:st=$fo:d=0.3" -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p -r 30 tmp_$i.mp4
  mv tmp_$i.mp4 s$i.mp4
  echo "file 's$i.mp4'"
done > list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy v.mp4
python3 "$TOOLS/music.py"
ffmpeg -y -loglevel error -i v.mp4 -i bgm.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -af "loudnorm=I=-18:TP=-2" -shortest "$OUT"
echo "reel ok: $OUT"

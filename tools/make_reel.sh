#!/bin/bash
# usage: tools/make_reel.sh <dir with slide01..NN.png (any count, 8-20)> "<date label, e.g. Dec 3, 2026>" <output reel.mp4> ["HEADER TEXT" (default DAILY MARKET BRIEF)] ["sub suffix" (default US close)]
# Builds a 1080x1920 30fps reel from the 10 slides and adds the original background music from tools/music.py
set -e
SRC=$(realpath "$1"); LABEL=$2; OUT=$(realpath -m "$3"); HEADER=${4:-DAILY MARKET BRIEF}; SUFFIX=${5:-US close}; TOOLS=$(dirname "$(realpath "$0")"); W=$(mktemp -d)
python3 - "$SRC" "$LABEL" "$W" "$HEADER" "$SUFFIX" <<'PY'
import sys
from PIL import Image, ImageDraw, ImageFont
src, label, w, header, suffix = sys.argv[1:]
fb = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf', 58)
fs = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', 34)
import glob, os
files = sorted(glob.glob(f'{src}/slide[0-9][0-9].png'))
for i, fpath in enumerate(files, 1):
    c = Image.new('RGB', (1080, 1920), (10, 14, 23)); d = ImageDraw.Draw(c)
    c.paste(Image.open(fpath), (0, 285))
    d.text((540, 150), header, font=fb, fill=(34, 227, 154), anchor='mm')
    d.text((540, 215), f"{label} · {suffix}", font=fs, fill=(138, 147, 166), anchor='mm')
    d.text((540, 1745), "Follow @1nvestingforever for daily briefs", font=fs, fill=(242, 244, 248), anchor='mm')
    d.text((540, 1800), "Not financial advice", font=fs, fill=(107, 116, 135), anchor='mm')
    c.save(f'{w}/f{i:02d}.png')
PY
cd "$W"
: > list.txt; N=$(ls f[0-9][0-9].png | wc -l); LAST=$(printf %02d $N); TOTAL=0
for f in $(ls f[0-9][0-9].png); do i=${f:1:2}
  d=3.2; [ $i = 01 ] && d=3.5; [ $i = $LAST ] && d=4.5
  fo=$(python3 -c "print($d-0.3)")
  fi_=",fade=in:st=0:d=0.3"; [ $i = 01 ] && fi_=""   # first frame must be visible at t=0 (hook rule 2026-12-09)
  ffmpeg -y -loglevel error -framerate 30 -i f$i.png -vf "format=yuv420p,loop=-1:1,trim=duration=$d,zoompan=z='min(zoom+0.0006,1.04)':d=1:s=1080x1920:fps=30$fi_,fade=out:st=$fo:d=0.3" -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p -r 30 tmp_$i.mp4
  mv tmp_$i.mp4 s$i.mp4
  echo "file 's$i.mp4'" >> list.txt
done
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy v.mp4
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 v.mp4)
python3 "$TOOLS/music.py" "$DUR"
ffmpeg -y -loglevel error -i v.mp4 -i bgm.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -af "loudnorm=I=-18:TP=-2" -shortest "$OUT"
# 2026-12-09 owner rules: 1-second hook + YouTube CTA in the last 3 s (tools/reel_finish.py).
# REEL_HOOK = <=3-word hook (default: HEADER), REEL_MARK = circle:X,Y,R | arrow:X,Y (default arrow at the cover headline),
# REEL_CTA (default YouTube line), REEL_VOICE = narration.wav (optional). Set REEL_FINISH=0 to skip.
if [ "${REEL_FINISH:-1}" != "0" ]; then
  HOOK=${REEL_HOOK:-$(echo "$HEADER" | awk '{print $1" "$2" "$3}' | sed 's/ *$//')}
  VOICE_ARGS=(); [ -n "$REEL_VOICE" ] && VOICE_ARGS=(--voice "$(realpath "$REEL_VOICE")")
  mv "$OUT" "$W/base.mp4"
  python3 "$TOOLS/reel_finish.py" --in "$W/base.mp4" --out "$OUT" --hook "$HOOK" --mark "${REEL_MARK:-arrow:620,760}" \
    --mood news --cta "${REEL_CTA:-Watch the full breakdown on YouTube}" "${VOICE_ARGS[@]}"
fi
echo "reel ok: $OUT"

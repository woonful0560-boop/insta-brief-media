"""ALLGOOD hook reel builder (cold-open format, ~20-24 s).
Data 2026-12-07: old 34 s reels averaged only 5 s watch time -> open with the most shocking panel + big hook text.
usage: python3 tools/make_hook_reel.py <dir with panelNN.png> <hook panel NN> "<hook line 1>" "<hook line 2>" "<HEADER>" "<subtitle>" "<footer>" <out.mp4> [music mood or audio file]
- Frame 1 (2.0 s): hook panel with huge yellow/white hook text on top (readable in the first second).
- Then panels 02..last (cover 01 is skipped), 1.9 s each, last panel 3.0 s.
Env: REEL_THEME=soft for the cream romance look, MUSIC_START=<s> for an owner-chosen audio file."""
import sys, os, glob, subprocess, tempfile, shutil
from PIL import Image, ImageDraw, ImageFont

src, hook_n, h1, h2, header, sub, footer, out = sys.argv[1:9]
mood = sys.argv[9] if len(sys.argv) > 9 else 'drama'
MUSIC_FILE = os.path.abspath(mood) if os.path.isfile(mood) else None
src = os.path.abspath(src); out = os.path.abspath(out)
tools = os.path.dirname(os.path.abspath(__file__))
G = '/usr/share/fonts/truetype/google-fonts/'
anton = lambda s: ImageFont.truetype(G + 'ofl/anton/Anton-Regular.ttf', s)
fs = ImageFont.truetype(G + 'Poppins-Bold.ttf', 40)
ff = ImageFont.truetype(G + 'Poppins-Bold.ttf', 38)
SOFT = os.environ.get('REEL_THEME') == 'soft'
if SOFT:
    fh = ImageFont.truetype(G + 'Poppins-Bold.ttf', 84); fs = ImageFont.truetype(G + 'Poppins-Medium.ttf', 40)
    BGC, HC, SC, LC, PILL, PT = (250, 243, 235), (38, 52, 92), (226, 112, 104), (214, 196, 182), (226, 112, 104), (255, 255, 255)
else:
    fh = anton(92)
    BGC, HC, SC, LC, PILL, PT = (255, 216, 77), (0, 0, 0), (40, 40, 40), (0, 0, 0), (0, 0, 0), (255, 255, 255)

panels = sorted(glob.glob(f'{src}/panel[0-9][0-9].png'))
if len(panels) < 3: sys.exit('need panelNN.png files')
hook = f'{src}/panel{int(hook_n):02d}.png'
if not os.path.exists(hook): sys.exit('hook panel missing')
W = tempfile.mkdtemp()

def fit(d, text, maxw, size):
    while size > 40:
        f = anton(size)
        if d.textlength(text, font=f) <= maxw: return f
        size -= 4
    return anton(40)

# hook frame: dark band with huge text above the panel
c = Image.new('RGB', (1080, 1920), (12, 12, 12)); d = ImageDraw.Draw(c)
c.paste(Image.open(hook).convert('RGB').resize((1080, 1341)), (0, 420))
f1 = fit(d, h1, 1000, 120); f2 = fit(d, h2, 1000, 120)
d.text((540, 150), h1, font=f1, fill=(255, 255, 255), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0))
d.text((540, 300), h2, font=f2, fill=(255, 216, 77), anchor='mm', stroke_width=4, stroke_fill=(0, 0, 0))
d.rounded_rectangle((140, 1790, 940, 1880), radius=45, fill=(226, 60, 60))
d.text((540, 1835), 'WAIT FOR THE ENDING', font=ff, fill=(255, 255, 255), anchor='mm')
c.save(f'{W}/f00.png')

body = [p for p in panels if not p.endswith('panel01.png')]
for i, pp in enumerate(body, 1):
    c = Image.new('RGB', (1080, 1920), BGC); d = ImageDraw.Draw(c)
    d.text((540, 135), header, font=fh, fill=HC, anchor='mm')
    d.text((540, 232), sub, font=fs, fill=SC, anchor='mm')
    d.rectangle((0, 286, 1079, 289), fill=LC); d.rectangle((0, 1631, 1079, 1634), fill=LC)
    c.paste(Image.open(pp).convert('RGB').resize((1080, 1341)), (0, 290))
    d.rounded_rectangle((90, 1700, 990, 1810), radius=55, fill=PILL)
    d.text((540, 1755), footer, font=ff, fill=PT, anchor='mm')
    c.save(f'{W}/f{i:02d}.png')

os.chdir(W); n = len(body); lst = open('list.txt', 'w')
for i in range(0, n + 1):
    dur = 2.0 if i == 0 else (3.0 if i == n else 1.9)
    fade_in = '' if i == 0 else 'fade=in:st=0:d=0.15,'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', f'f{i:02d}.png', '-vf',
                    f"format=yuv420p,loop=-1:1,trim=duration={dur},zoompan=z='min(zoom+0.0007,1.04)':d=1:s=1080x1920:fps=30,{fade_in}fade=out:st={dur-0.15}:d=0.15",
                    '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', '30', f's{i:02d}.mp4'], check=True)
    lst.write(f"file 's{i:02d}.mp4'\n")
lst.close()
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', 'list.txt', '-c', 'copy', 'v.mp4'], check=True)
dur = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'v.mp4'], capture_output=True, text=True).stdout.strip()
if MUSIC_FILE:
    d = float(dur); st = os.environ.get('MUSIC_START', '0')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-stream_loop', '-1', '-ss', st, '-i', MUSIC_FILE, '-t', dur,
                    '-af', f'afade=t=in:st=0:d=0.3,afade=t=out:st={max(d-2.0, 0)}:d=2.0', '-ar', '44100', '-ac', '2', 'bgm.wav'], check=True)
else:
    subprocess.run(['python3', f'{tools}/toon_music.py', mood, dur, 'bgm.wav'], check=True)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'v.mp4', '-i', 'bgm.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k',
                '-af', 'loudnorm=I=-18:TP=-2', '-shortest', out], check=True)
shutil.rmtree(W)
print('hook reel ok:', out, dur, 's')

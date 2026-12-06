"""ALLGOOD (Toonman) comic reel builder.
usage: python3 tools/make_toon_reel.py <episode dir> "<HEADER>" "<subtitle>" "<footer>" <out reel.mp4> [music mood: drama|romance|comedy|family|mystery  OR a path to an audio file]
<episode dir> must hold the cloud-browser captures tNN_a.png (top half) and tNN_b.png (bottom half), NN = 01..11.
Each capture is the region [100,151,1200,842] (1100x691) of a 1300x992 viewport showing
images.weserv.nl/?url=<openart png without https://>&w=1080&cx=0&cy=0&cw=1080&ch=671&output=png   (top)
images.weserv.nl/?url=<openart png without https://>&w=1080&cx=0&cy=671&cw=1080&ch=670&output=png (bottom)
taken with browser_take_screenshot(region=..., scale=1). The panel sits at offset (10,10) inside each capture.
Writes panelNN.png (1080x1341) into the episode dir, then a 1080x1920 30fps reel with original genre music (tools/toon_music.py <mood>)."""
import sys, os, glob, subprocess, tempfile, shutil
from PIL import Image, ImageDraw, ImageFont

src, header, sub, footer, out = sys.argv[1:6]
mood = sys.argv[6] if len(sys.argv) > 6 else 'drama'
MUSIC_FILE = os.path.abspath(mood) if os.path.isfile(mood) else None  # owner-chosen track instead of a mood
src = os.path.abspath(src); out = os.path.abspath(out)
tools = os.path.dirname(os.path.abspath(__file__))
BG = (14, 14, 14)

def near_bg(p): return all(abs(a - b) <= 6 for a, b in zip(p, BG))

def cut(path, h):
    im = Image.open(path).convert('RGB')
    if im.size != (1100, 691): sys.exit(f'bad capture size {im.size}: {path}')
    # sanity: the frame just outside the panel must be the viewer background
    probes = [im.getpixel((x, 9)) for x in range(20, 1080, 53)] + [im.getpixel((9, y)) for y in range(20, h, 37)]
    if sum(near_bg(p) for p in probes) < 0.9 * len(probes): sys.exit(f'panel not at expected offset: {path}')
    return im.crop((10, 10, 1090, 10 + h))

tops = sorted(glob.glob(f'{src}/t[0-9][0-9]_a.png'))
if len(tops) < 2: sys.exit('no captures found')
panels = []
for a in tops:
    n = os.path.basename(a)[1:3]
    p = Image.new('RGB', (1080, 1341))
    p.paste(cut(a, 671), (0, 0)); p.paste(cut(f'{src}/t{n}_b.png', 670), (0, 671))
    pp = f'{src}/panel{n}.png'; p.save(pp); panels.append(pp)

W = tempfile.mkdtemp()
fh = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf', 92)
fs = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf', 40)
ff = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf', 38)
YEL = (255, 216, 77)
# REEL_THEME=soft -> cream/pastel look for soft romance series (default: yellow/black comedy look)
SOFT = os.environ.get('REEL_THEME') == 'soft'
if SOFT:
    fh = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf', 84)
    fs = ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf', 40)
    BGC, HC, SC, LC, PILL, PT = (250, 243, 235), (38, 52, 92), (226, 112, 104), (214, 196, 182), (226, 112, 104), (255, 255, 255)
else:
    BGC, HC, SC, LC, PILL, PT = YEL, (0, 0, 0), (40, 40, 40), (0, 0, 0), (0, 0, 0), (255, 255, 255)
for i, pp in enumerate(panels, 1):
    c = Image.new('RGB', (1080, 1920), BGC); d = ImageDraw.Draw(c)
    d.text((540, 135), header, font=fh, fill=HC, anchor='mm')
    d.text((540, 232), sub, font=fs, fill=SC, anchor='mm')
    d.rectangle((0, 286, 1079, 289), fill=LC); d.rectangle((0, 1631, 1079, 1634), fill=LC)
    c.paste(Image.open(pp), (0, 290))
    d.rounded_rectangle((90, 1700, 990, 1810), radius=55, fill=PILL)
    d.text((540, 1755), footer, font=ff, fill=PT, anchor='mm')
    c.save(f'{W}/f{i:02d}.png')

os.chdir(W); n = len(panels); lst = open('list.txt', 'w')
for i in range(1, n + 1):
    dur = 2.5 if i == 1 else (4.5 if i == n else 3.0)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', f'f{i:02d}.png', '-vf',
                    f"format=yuv420p,loop=-1:1,trim=duration={dur},zoompan=z='min(zoom+0.0005,1.03)':d=1:s=1080x1920:fps=30,fade=in:st=0:d=0.2,fade=out:st={dur-0.2}:d=0.2",
                    '-c:v', 'libx264', '-crf', '20', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', '30', f's{i:02d}.mp4'], check=True)
    lst.write(f"file 's{i:02d}.mp4'\n")
lst.close()
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', 'list.txt', '-c', 'copy', 'v.mp4'], check=True)
dur = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'v.mp4'], capture_output=True, text=True).stdout.strip()
if MUSIC_FILE:
    # custom music file chosen by the owner (path given instead of a mood). Optional MUSIC_START=<seconds> skips the intro.
    mf = MUSIC_FILE
    d = float(dur); st = os.environ.get('MUSIC_START', '0')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-stream_loop', '-1', '-ss', st, '-i', os.path.abspath(mf), '-t', dur,
                    '-af', f'afade=t=in:st=0:d=0.8,afade=t=out:st={max(d-2.0, 0)}:d=2.0', '-ar', '44100', '-ac', '2', 'bgm.wav'], check=True)
else:
    subprocess.run(['python3', f'{tools}/toon_music.py', mood, dur, 'bgm.wav'], check=True)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'v.mp4', '-i', 'bgm.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k',
                '-af', 'loudnorm=I=-18:TP=-2', '-shortest', out], check=True)
shutil.rmtree(W)
print('reel ok:', out, dur, 's')

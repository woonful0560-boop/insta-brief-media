"""CHOOSE-YOUR-ANSWER MYSTERY: reel + carousel builder.
usage: python3 tools/make_mystery_reel.py <episode dir>
<episode dir> needs:
  episode.json  {"title": "...", "part": 1, "scenes": [{"img": "t01", "caption": "..."}, ...],
                 "cover": "t01" (optional, carousel cover image), "A": "short A option", "B": "short B option"}
  images, either tNN_a.png + tNN_b.png cloud-browser captures (see make_toon_reel.py) or ready tNN.png (any size, 4:5 crop).
Writes: panelNN.png, slideNN.png (1080x1350 carousel, captions burned in), reel.mp4 (1080x1920, 30fps, original music)."""
import sys, os, json, glob, subprocess, tempfile, shutil, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ep = os.path.abspath(sys.argv[1]); tools = os.path.dirname(os.path.abspath(__file__))
cfg = json.load(open(f'{ep}/episode.json'))
G = '/usr/share/fonts/truetype/google-fonts/'
F = lambda n, s: ImageFont.truetype(G + n, s)
ANTON = G + 'ofl/anton/Anton-Regular.ttf'
WHITE, AMBER, TEAL, CRIMSON, BG = (255, 255, 255), (242, 165, 65), (88, 196, 206), (192, 40, 58), (12, 13, 16)
BG_NEAR = (14, 14, 14)

def panel(key):
    """1080x1341 panel from a ready image or from top/bottom browser captures."""
    out = f'{ep}/panel_{key}.png'
    if os.path.exists(f'{ep}/{key}.png'):
        im = Image.open(f'{ep}/{key}.png').convert('RGB'); w, h = im.size
        tw = min(w, int(h * 1080 / 1341)); th = int(tw * 1341 / 1080)
        im = im.crop(((w - tw) // 2, (h - th) // 2, (w - tw) // 2 + tw, (h - th) // 2 + th)).resize((1080, 1341), Image.LANCZOS)
    else:
        def cut(p, h):
            im = Image.open(p).convert('RGB')
            if im.size != (1100, 691): sys.exit(f'bad capture size {im.size}: {p}')
            probes = [im.getpixel((x, 4)) for x in range(20, 1080, 53)]
            if sum(all(abs(a - b) <= 8 for a, b in zip(px, BG_NEAR)) for px in probes) < 0.9 * len(probes):
                sys.exit(f'panel not at expected offset: {p}')
            return im.crop((10, 10, 1090, 10 + h))
        im = Image.new('RGB', (1080, 1341))
        im.paste(cut(f'{ep}/{key}_a.png', 671), (0, 0)); im.paste(cut(f'{ep}/{key}_b.png', 670), (0, 671))
    im.save(out); return im

def shade(im, y0, y1, top=True):
    """dark gradient band for readable text"""
    ov = Image.new('L', im.size, 0); d = ImageDraw.Draw(ov)
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0); a = int(215 * (1 - t if top else t))
        d.line([(0, y), (im.size[0], y)], fill=a)
    black = Image.new('RGB', im.size, (0, 0, 0)); im.paste(black, (0, 0), ov)

def text_block(d, lines, font, cx, y, fill, gap=12, stroke=4):
    for ln in lines:
        d.text((cx, y), ln, font=font, fill=fill, anchor='mt', stroke_width=stroke, stroke_fill=(0, 0, 0))
        y += font.size + gap
    return y

def wrap(s, n): return textwrap.wrap(s, n) or ['']

scenes = cfg['scenes']; n = len(scenes)
title = cfg['title'].upper(); part = cfg.get('part', 1)
ONESHOT = cfg.get('format') == 'one-shot' or 'reveal' in cfg
label = f'SPOT THE CLUE · {title}' if ONESHOT else f'PART {part} · {title}'
A, B = cfg['A'], cfg['B']

# ---------- carousel (1080x1350) ----------
for f in glob.glob(f'{ep}/slide*.png'): os.remove(f)
slides = []
cov = panel(cfg.get('cover', scenes[0]['img'])).copy()
c = Image.new('RGB', (1080, 1350), BG); shade(cov, 760, 1341, top=False); c.paste(cov, (0, 0)); d = ImageDraw.Draw(c)
d.text((540, 960), 'CHOOSE YOUR ANSWER', font=F('Poppins-Bold.ttf', 40), fill=AMBER, anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0))
text_block(d, wrap(title, 16), ImageFont.truetype(ANTON, 120), 540, 1010, WHITE, gap=6, stroke=5)
d.text((540, 1290), 'SPOT THE CLUE  ·  SWIPE' if ONESHOT else f'PART {part}  ·  SWIPE FOR THE STORY', font=F('Poppins-Medium.ttf', 34), fill=(210, 210, 210), anchor='mm')
slides.append(c)
cap_font = F('Poppins-Bold.ttf', 58)
for i, s in enumerate(scenes):
    im = panel(s['img']).copy(); shade(im, 0, 330, top=True)
    c = Image.new('RGB', (1080, 1350), BG); c.paste(im, (0, 0)); d = ImageDraw.Draw(c)
    text_block(d, wrap(s['caption'], 26), cap_font, 540, 70, WHITE)
    d.text((540, 1300), f'{i + 1}/{n}', font=F('Poppins-Medium.ttf', 28), fill=(200, 200, 200), anchor='mm', stroke_width=2, stroke_fill=(0, 0, 0))
    slides.append(c)
c = Image.new('RGB', (1080, 1350), BG); d = ImageDraw.Draw(c)
d.text((540, 260), cfg.get('question', 'WHO DO YOU TRUST?'), font=ImageFont.truetype(ANTON, 104), fill=WHITE, anchor='mm')
for k, (lab, txt, col, y) in enumerate([('A', A, AMBER, 470), ('B', B, TEAL, 800)]):
    d.rounded_rectangle((90, y, 990, y + 270), radius=36, outline=col, width=6)
    d.text((170, y + 135), lab, font=ImageFont.truetype(ANTON, 150), fill=col, anchor='mm')
    text_block(d, wrap(txt, 22), F('Poppins-Bold.ttf', 50), 600, y + 135 - (len(wrap(txt, 22)) * 62) // 2, WHITE, stroke=0)
d.text((540, 1170), 'Comment A or B', font=F('Poppins-Bold.ttf', 52), fill=WHITE, anchor='mm')
d.text((540, 1250), 'Answer in the reel' if ONESHOT else f'Follow for Part {part + 1}', font=F('Poppins-Medium.ttf', 40), fill=AMBER, anchor='mm')
slides.append(c)
for i, s in enumerate(slides, 1): s.save(f'{ep}/slide{i:02d}.png')

# ---------- reel frames (1080x1920) ----------
W = tempfile.mkdtemp()
def frame(im, caption, final=False, reveal=None):
    c = Image.new('RGB', (1080, 1920), BG); im = im.copy()
    shade(im, 900, 1341, top=False); c.paste(im, (0, 300)); d = ImageDraw.Draw(c)
    d.text((540, 215), label, font=F('Poppins-Bold.ttf', 36), fill=AMBER, anchor='mm')
    if reveal:  # one-shot reveal card: circled clue + answer + why (kept above y 1500, the CTA bar zone)
        x, y, r = reveal['circle']; y += 300
        for k in range(14): d.ellipse((x - r - k, y - r - k, x + r + k, y + r + k), outline=(229, 20, 20))
        ans = reveal['answer']; col = AMBER if ans == 'A' else TEAL
        d.text((540, 1150), f'ANSWER: {ans}', font=ImageFont.truetype(ANTON, 120), fill=col, anchor='mt', stroke_width=6, stroke_fill=(0, 0, 0))
        text_block(d, wrap(reveal['why'], 28), F('Poppins-Bold.ttf', 54), 540, 1300, WHITE, gap=8)
        return c
    if final:
        y = 1220
        for lab, txt, col in [('A', A, AMBER), ('B', B, TEAL)]:
            d.text((540, y), f'{lab}: {txt}', font=F('Poppins-Bold.ttf', 54), fill=col, anchor='mt', stroke_width=4, stroke_fill=(0, 0, 0)); y += 80
        d.text((540, y + 20), 'Decide before the reveal' if ONESHOT else 'Comment A or B', font=ImageFont.truetype(ANTON, 78 if ONESHOT else 96), fill=WHITE, anchor='mt', stroke_width=5, stroke_fill=(0, 0, 0))
    else:
        ls = wrap(caption, 22); text_block(d, ls, F('Poppins-Bold.ttf', 66), 540, 1440 - len(ls) * 39, WHITE)
    return c
plan = []
for i, s in enumerate(scenes):
    last = i == n - 1
    frame(panel(s['img']), s['caption'], final=False).save(f'{W}/f{i:02d}.png'); plan.append((f'f{i:02d}.png', s.get('dur', 3.0)))
    if last and not ONESHOT:
        frame(panel(s['img']), '', final=True).save(f'{W}/fz.png'); plan.append(('fz.png', 4.0))
if ONESHOT:  # dilemma card on the clue image, then the reveal card (last scene of the reel)
    rv = cfg['reveal']; dimg = cfg.get('dilemma_img', rv['img'])
    frame(panel(dimg), '', final=True).save(f'{W}/fy.png'); plan.append(('fy.png', cfg.get('dilemma_dur', 3.0)))
    frame(panel(rv['img']), '', reveal=rv).save(f'{W}/fz.png'); plan.append(('fz.png', rv.get('dur', 4.0)))
os.chdir(W); lst = open('list.txt', 'w')
for k, (f, dur) in enumerate(plan):
    fade_in = 0 if k == 0 else 0.15  # first frame visible at t=0
    vf = f"format=yuv420p,loop=-1:1,trim=duration={dur},zoompan=z='min(zoom+0.0006,1.04)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30"
    if fade_in: vf += f',fade=in:st=0:d={fade_in}'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '30', '-i', f, '-vf', vf, '-c:v', 'libx264', '-crf', '19',
                    '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', '30', f'v{k:02d}.mp4'], check=True)
    lst.write(f"file 'v{k:02d}.mp4'\n")
lst.close()
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', 'list.txt', '-c', 'copy', 'v.mp4'], check=True)
dur = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', 'v.mp4'], capture_output=True, text=True).stdout.strip()
subprocess.run(['python3', f'{tools}/toon_music.py', 'mystery', dur, 'bgm.wav'], check=True, capture_output=True)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', 'v.mp4', '-i', 'bgm.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac',
                '-b:a', '160k', '-af', 'loudnorm=I=-18:TP=-2', '-shortest', '-movflags', '+faststart', f'{ep}/reel.mp4'], check=True)
shutil.rmtree(W)
print('ok:', len(slides), 'slides, reel', dur, 's')

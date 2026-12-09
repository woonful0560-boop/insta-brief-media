"""Reel finisher: applies the 2026-12-09 house rules to ANY base reel (all 3 accounts).

usage:
  python3 tools/reel_finish.py --in base.mp4 --out reel.mp4 --hook "99% PICK WRONG"
      [--mark circle:X,Y,R | arrow:X,Y | none]   (pixel coords on the 1080x1920 frame; default circle at center)
      [--split a.png,b.png]                        (50:50 comparison shown for 0.0-1.0 s instead of the mark)
      [--music bgm.wav | --mood mystery|drama|...|news] (own music only; mixed at 15 %; news = tools/music.py)
      [--voice narration.wav --voice-start 0.6]    (English TTS narration = main audio, 100 %)
      [--cta "Watch the full breakdown on YouTube"] (end card text for the last 3 s)
      [--shorts out_dir]                           (also writes YouTube Shorts / TikTok copy + spec check)

What it does (first second = hook):
  1. 0.0-0.5 s punch-in zoom 100 % -> 115 %, then snaps back (graphics are NOT zoomed).
  2. 0.0-2.0 s yellow #FFD600 box at the top with <=3 words, black heavy bold.
  3. 0.0-1.5 s thick red circle or arrow (or a 50:50 split for 0.0-1.0 s with a white divider + A / B tags).
  4. SFX: whoosh at 0.0 s, pop at 0.5 s (synthesized, royalty-free).
  5. Audio: voice (-16 LUFS) + SFX 90 % + music 15 % of voice level (40 % if no voice); limiter.
  6. Optional CTA bar over the last 3 s.
Never put a real person's photo or face in --split / base footage (owner rule).
"""
import argparse, os, subprocess, tempfile, shutil, json, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SR = 1080, 1920, 30, 44100
YELLOW, RED = (255, 214, 0), (229, 20, 20)
TOOLS = os.path.dirname(os.path.abspath(__file__))


def font(size):
    for p in ['/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf',
              '/usr/share/fonts/opentype/inter/Inter-Black.otf',
              '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf',
              '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def fit(d, text, maxw, size):
    while size > 40 and d.textlength(text, font=font(size)) > maxw:
        size -= 4
    return font(size)


def run(cmd):
    subprocess.run(cmd, check=True)


def probe_dur(p):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p],
                                capture_output=True, text=True).stdout.strip())


def hook_png(path, text, mark):
    words = text.split()
    if len(words) > 3:
        raise SystemExit(f'hook must be <=3 words, got {len(words)}: {text}')
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = fit(d, text.upper(), 940, 150)
    tw = d.textlength(text.upper(), font=f); bb = d.textbbox((0, 0), text.upper(), font=f)
    th = bb[3] - bb[1]; bw = int(tw + 80); bh = int(th + 70); x0 = (W - bw) // 2; y0 = 150
    d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), radius=18, fill=YELLOW + (255,))
    d.text((W // 2, y0 + bh // 2), text.upper(), font=f, fill=(0, 0, 0), anchor='mm')
    im.save(path)
    m = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(m)
    kind, _, arg = (mark or 'circle:540,1000,230').partition(':')
    if kind == 'circle':
        x, y, r = [int(v) for v in arg.split(',')]
        for k in range(18):
            d.ellipse((x - r - k, y - r - k, x + r + k, y + r + k), outline=RED + (255,), width=2)
    elif kind == 'arrow':
        x, y = [int(v) for v in arg.split(',')]
        # arrow pointing down-left onto (x, y)
        sx, sy = min(x + 300, W - 40), max(y - 300, 420)
        d.line((sx, sy, x + 40, y - 40), fill=RED + (255,), width=34)
        d.polygon([(x, y), (x + 120, y - 30), (x + 30, y - 120)], fill=RED + (255,))
    return m


def split_png(path, a, b):
    im = Image.new('RGB', (W, H), (0, 0, 0)); half = W // 2
    for i, src in enumerate((a, b)):
        s = Image.open(src).convert('RGB'); r = max(half / s.width, H / s.height)
        s = s.resize((int(s.width * r) + 1, int(s.height * r) + 1))
        l = (s.width - half) // 2; t = (s.height - H) // 2
        im.paste(s.crop((l, t, l + half, t + H)), (i * half, 0))
    d = ImageDraw.Draw(im); d.rectangle((half - 6, 0, half + 6, H), fill=(255, 255, 255))
    f = font(150)
    for i, lab in enumerate('AB'):
        cx = half // 2 + i * half
        d.rounded_rectangle((cx - 95, 1640, cx + 95, 1830), radius=30, fill=(0, 0, 0))
        d.text((cx, 1735), lab, font=f, fill=YELLOW, anchor='mm')
    im.save(path)


def cta_png(path, text):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    words = text.split(); lines = [text]
    if d.textlength(text, font=font(78)) > 900 and len(words) > 2:
        k = (len(words) + 1) // 2; lines = [' '.join(words[:k]), ' '.join(words[k:])]
    f = font(78)
    for ln in lines: f = min(f, fit(d, ln, 900, 78), key=lambda x: x.size)
    lh = f.size + 22; bh = lh * len(lines) + 70; y0 = 1780 - bh
    d.rounded_rectangle((50, y0, W - 50, 1780), radius=40, fill=(0, 0, 0, 235))
    d.rounded_rectangle((50, y0, W - 50, 1780), radius=40, outline=YELLOW + (255,), width=6)
    for i, ln in enumerate(lines):
        d.text((W // 2, y0 + 35 + lh * i + lh // 2), ln, font=f, fill=YELLOW, anchor='mm')
    im.save(path)


def sfx_wav(path, dur):
    n = int(dur * SR); out = np.zeros(n)
    t = np.arange(int(0.45 * SR)) / SR  # whoosh: band-swept noise with swell
    noise = np.random.default_rng(7).standard_normal(len(t))
    sweep = np.sin(2 * np.pi * np.cumsum(300 + 2600 * t / t[-1]) / SR)
    env = np.sin(np.pi * t / t[-1]) ** 2
    out[:len(t)] += 0.55 * env * (0.6 * noise * sweep + 0.4 * np.convolve(noise, np.ones(8) / 8, 'same'))
    tp = np.arange(int(0.12 * SR)) / SR  # pop at 0.5 s
    pop = np.sin(2 * np.pi * (900 - 2500 * tp) * tp) * np.exp(-tp * 45)
    s = int(0.5 * SR); out[s:s + len(tp)] += 0.9 * pop
    out = np.clip(out, -1, 1)
    with wave.open(path, 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((out * 32767).astype(np.int16).tobytes())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--in', dest='inp', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--hook', required=True); ap.add_argument('--mark', default=None)
    ap.add_argument('--split', default=None); ap.add_argument('--music', default=None)
    ap.add_argument('--mood', default=None); ap.add_argument('--voice', default=None)
    ap.add_argument('--voice-start', type=float, default=0.6); ap.add_argument('--cta', default=None)
    ap.add_argument('--shorts', default=None)
    a = ap.parse_args()
    inp, out = os.path.abspath(a.inp), os.path.abspath(a.out)
    T = tempfile.mkdtemp(); dur = probe_dur(inp)

    mark = hook_png(f'{T}/hook.png', a.hook, 'none:' if a.split else a.mark)
    mark.save(f'{T}/mark.png')
    inputs = ['-i', inp, '-loop', '1', '-t', '2', '-i', f'{T}/hook.png', '-loop', '1', '-t', '2', '-i', f'{T}/mark.png']
    v = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},"
         f"zoompan=z='if(lt(it,0.5),1+0.3*it,1)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS}[z];")
    last = 'z'; idx = 3
    if a.split:
        sa, sb = a.split.split(','); split_png(f'{T}/split.png', sa, sb)
        inputs += ['-loop', '1', '-t', '1', '-i', f'{T}/split.png']
        v += f"[{last}][{idx}:v]overlay=0:0:enable='lt(t,1.0)'[s];"; last = 's'; idx += 1
    v += f"[{last}][2:v]overlay=0:0:enable='lt(t,1.5)'[m];[m][1:v]overlay=0:0:enable='lt(t,2.0)'[h];"; last = 'h'
    if a.cta:
        cta_png(f'{T}/cta.png', a.cta)
        inputs += ['-loop', '1', '-i', f'{T}/cta.png']
        v += f"[{last}][{idx}:v]overlay=0:0:shortest=1:enable='gte(t,{dur - 3:.2f})'[c];"; last = 'c'; idx += 1
    v += f"[{last}]format=yuv420p[vout]"

    # audio
    sfx_wav(f'{T}/sfx.wav', dur)
    music = a.music
    if not music:
        music = f'{T}/bgm.wav'
        if a.mood == 'news':  # 1nvestingforever cinematic style (music.py writes bgm.wav in cwd)
            subprocess.run(['python3', f'{TOOLS}/music.py', f'{dur:.2f}'], check=True, cwd=T)
        else:
            run(['python3', f'{TOOLS}/toon_music.py', a.mood or 'mystery', f'{dur:.2f}', music])
    inputs += ['-i', f'{T}/sfx.wav', '-stream_loop', '-1', '-i', music]
    sfx_i, mus_i = idx, idx + 1; idx += 2
    # music level: 15 % under the voice (owner rule). Without a voice track a 15 % bed is near-silent,
    # so fall back to 40 % and print a warning (report "TTS 없음").
    mvol = 0.15 if a.voice else 0.40
    af = (f"[{sfx_i}:a]aformat=sample_rates={SR}:channel_layouts=stereo,volume=0.9[sx];"
          f"[{mus_i}:a]aformat=sample_rates={SR}:channel_layouts=stereo,atrim=0:{dur:.2f},loudnorm=I=-16:TP=-2,volume={mvol},"
          f"afade=t=out:st={max(dur - 1.5, 0):.2f}:d=1.5[mu];")
    mix = '[sx][mu]'; n = 2
    if a.voice:
        inputs += ['-i', a.voice]
        ms = int(a.voice_start * 1000)
        af += f"[{idx}:a]aformat=sample_rates={SR}:channel_layouts=stereo,loudnorm=I=-16:TP=-2,adelay={ms}|{ms}[vo];"
        mix += '[vo]'; n += 1; idx += 1
    af += f"{mix}amix=inputs={n}:normalize=0:duration=longest,atrim=0:{dur:.2f},alimiter=limit=0.89[aout]"

    run(['ffmpeg', '-y', '-loglevel', 'error', *inputs, '-filter_complex', v + ';' + af if not v.endswith(';') else v + af,
         '-map', '[vout]', '-map', '[aout]', '-t', f'{dur:.2f}', '-c:v', 'libx264', '-crf', '19', '-preset', 'veryfast',
         '-pix_fmt', 'yuv420p', '-r', str(FPS), '-c:a', 'aac', '-b:a', '192k', '-ar', str(SR), '-movflags', '+faststart', out])

    if a.shorts:
        os.makedirs(a.shorts, exist_ok=True)
        dst = os.path.join(a.shorts, 'shorts_tiktok.mp4'); shutil.copy(out, dst)
        spec = {'file': os.path.basename(dst), 'resolution': f'{W}x{H}', 'fps': FPS, 'duration_s': round(dur, 2),
                'video': 'H.264 yuv420p', 'audio': 'AAC 44.1k stereo',
                'youtube_shorts_ok': dur <= 180, 'tiktok_ok': dur <= 600,
                'note': 'Upload manually (no YouTube/TikTok channel in Buffer). Add #Shorts to the YouTube title.'}
        json.dump(spec, open(os.path.join(a.shorts, 'spec.json'), 'w'), indent=2)
    shutil.rmtree(T)
    print('reel_finish ok:', out, f'{dur:.2f}s', 'voice' if a.voice else 'NO VOICE')


if __name__ == '__main__':
    main()

import os, sys, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(__file__))
import content
REELS = content.REELS
CAROUSELS = getattr(content, "CAROUSELS", None) or [content.CAROUSEL]

OUT = sys.argv[1]
F = "/usr/share/fonts/opentype/inter/Inter-{}.otf"
def font(w, s): return ImageFont.truetype(F.format(w), s)
BG, FG, MINT, DIM, CARD = (11, 13, 16), (240, 242, 245), (61, 245, 166), (120, 128, 138), (22, 26, 31)

def grid(d, W, H, step=60):
    for x in range(0, W, step): d.line([(x, 0), (x, H)], fill=(17, 20, 24))
    for y in range(0, H, step): d.line([(0, y), (W, y)], fill=(17, 20, 24))

def wrap(d, text, f, maxw):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split(" "):
            t = (cur + " " + w).strip()
            if d.textlength(t, font=f) <= maxw: cur = t
            else: lines.append(cur); cur = w
        lines.append(cur)
    return lines

def block(d, lines, f, x, y, fill, gap=1.15, center_w=None):
    lh = int(f.size * gap)
    for i, l in enumerate(lines):
        xx = x if center_w is None else x + (center_w - d.textlength(l, font=f)) / 2
        d.text((xx, y + i * lh), l, font=f, fill=fill)
    return y + len(lines) * lh

# ---------- Reels ----------
SR = 44100
AUDIO = {  # legacy week-1 ids; new reels set reel["audio_fx"] or get the default below
    "reel1_freelancer_cut": (3.0, [11], [4, 7, 9]),
    "reel2_spreadsheet_loop": (3.0, [10], [3, 5, 7]),
    "reel3_600_lesson": (4.5, [2, 11], [4, 6, 9]),
}
def env(n, a=0.002, dec=0.15):
    t = np.arange(n) / SR
    return np.minimum(t / a, 1) * np.exp(-t / dec)

def beat(total, bpm, drop, silent_ranges, accents, seed):
    rng = np.random.default_rng(seed)
    N = int(total * SR); out = np.zeros(N)
    spb = 60 / bpm
    def add(sig, t, g):
        i = int(t * SR)
        if i >= N: return
        j = min(N, i + len(sig)); out[i:j] += g * sig[: j - i]
    # samples
    n = int(0.45 * SR); tt = np.arange(n) / SR
    kick = np.sin(2 * np.pi * (45 * tt + 60 * 0.06 * (1 - np.exp(-tt / 0.06)))) * env(n, dec=0.18)
    n2 = int(0.12 * SR); rim = rng.standard_normal(n2) * env(n2, dec=0.03)
    rim = np.convolve(rim, [1, -0.9], "same") * 0.6 + np.sin(2 * np.pi * 1800 * np.arange(n2) / SR) * env(n2, dec=0.015) * 0.5
    n3 = int(0.05 * SR); hat = np.diff(rng.standard_normal(n3 + 1)) * env(n3, dec=0.012)
    # pad: Am9 -> Fmaj7 -> C -> G, 2 bars each chord switch per bar
    chords = [[220, 261.6, 329.6, 392.0], [174.6, 220, 261.6, 329.6], [261.6, 329.6, 392.0, 493.9], [196, 246.9, 293.7, 392.0]]
    bar = spb * 4; t = 0; k = 0
    while t < total:
        n4 = int(bar * SR); x = np.arange(n4) / SR
        p = sum(np.sin(2 * np.pi * f * x) + 0.3 * np.sin(2 * np.pi * 2 * f * x) for f in chords[k % 4])
        p *= np.minimum(x / 0.4, 1) * np.minimum((bar - x) / 0.4, 1)
        add(p, t, 0.035); t += bar; k += 1
    # drums after drop
    b = 0
    while b * spb < total:
        tb = b * spb
        if tb >= drop - 1e-6:
            pos = b % 4
            if pos in (0, 2): add(kick, tb, 0.9)
            if pos == 1: add(kick, tb + spb * 0.5, 0.5)
            if pos in (1, 3): add(rim, tb, 0.35)
            for h in (0, 0.5): add(hat, tb + h * spb + (0.03 * spb if h else 0), 0.12 if h == 0 else 0.08)
        b += 1
    for c in accents: add(kick, c * 1.5, 0.5); add(rim, c * 1.5, 0.4)
    m = np.ones(N)
    for a, z in silent_ranges:
        i, j = int(a * SR), int(z * SR); m[i:j] = 0.0
    out *= m
    # low-pass-ish intro before drop
    i = int(drop * SR); out[:i] = np.convolve(out[:i], np.ones(40) / 40, "same") * 1.4
    fo = int(1.0 * SR); out[-fo:] *= np.linspace(1, 0, fo)
    out = out / (np.max(np.abs(out)) + 1e-9) * 0.7
    return (out * 32767).astype(np.int16)

def reel_frame(reel, i, path):
    W, H = 1080, 1920
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im); grid(d, W, H)
    text, kind = reel["cuts"][i]; n = len(reel["cuts"])
    d.rectangle([0, 0, W, 10], fill=(30, 34, 40)); d.rectangle([0, 0, int(W * (i + 1) / n), 10], fill=MINT)
    d.text((70, 110), "@lazyops.ai_", font=font("SemiBold", 40), fill=MINT)
    d.text((W - 70 - d.textlength(f"{i+1:02d}/{n}", font=font("Medium", 36)), 112), f"{i+1:02d}/{n}", font=font("Medium", 36), fill=DIM)
    size = 104 if kind in ("hook", "punch") else (80 if kind == "cta" else 92)
    f = font("ExtraBold", size)
    lines = wrap(d, text, f, W - 180)
    h = len(lines) * int(size * 1.15)
    y = (H - h) // 2 - 60
    if kind == "step":
        tag = text.split(":")[0].upper(); rest = text.split(":", 1)[1].strip()
        ft = font("Bold", 44); tw = d.textlength(tag, font=ft)
        d.rounded_rectangle([90, y - 110, 90 + tw + 60, y - 30], 40, fill=MINT)
        d.text((120, y - 100), tag, font=ft, fill=BG)
        lines = wrap(d, rest, f, W - 180)
        block(d, lines, f, 90, y, FG)
    elif kind == "cta":
        lines = wrap(d, text, f, W - 260)
        h = len(lines) * int(size * 1.15)
        d.rounded_rectangle([70, y - 70, W - 70, y + h + 60], 36, outline=MINT, width=5, fill=CARD)
        block(d, lines, f, 130, y, MINT)
    else:
        col = MINT if kind == "punch" else FG
        end = block(d, lines, f, 90, y, col)
        if kind == "hook": d.rectangle([90, end + 30, 330, end + 42], fill=MINT)
    d.text((70, H - 260), "I'm not a genius. I'm lazy. So I built a system.", font=font("Medium", 32), fill=(70, 78, 88))
    im.save(path)

def render_reel(reel):
    d = os.path.join(OUT, "reels", reel["id"]); os.makedirs(d, exist_ok=True)
    cuts = reel["cuts"]; durs = [1.5] * len(cuts); durs[-1] = 2.5
    total = sum(durs)
    for i in range(len(cuts)): reel_frame(reel, i, f"{d}/f{i:02d}.png")
    with open(f"{d}/list.txt", "w") as fh:
        for i, du in enumerate(durs): fh.write(f"file 'f{i:02d}.png'\nduration {du}\n")
        fh.write(f"file 'f{len(cuts)-1:02d}.png'\n")
    fx = reel.get("audio_fx") or AUDIO.get(reel["id"])
    if fx is None:  # default: drop after the 2 hook cuts, accent every step cut
        fx = (3.0, [i for i, (_, k) in enumerate(cuts) if k == "punch"][:1], [i for i, (_, k) in enumerate(cuts) if k == "step"])
    drop, sil, acc = fx
    a = beat(total, reel["bpm"], drop, [(c * 1.5, c * 1.5 + 1.0) for c in sil], acc, hash(reel["id"]) % 1000)
    with wave.open(f"{d}/beat.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.tobytes())
    mp4 = os.path.join(OUT, "reels", f"{reel['id']}.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{d}/list.txt", "-i", f"{d}/beat.wav",
                    "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                    "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-shortest", "-movflags", "+faststart", mp4], check=True)
    print(mp4, total)

# ---------- Carousel ----------
def slide(s, i, n, path):
    W, H = 1080, 1350
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im); grid(d, W, H)
    d.text((80, 80), "@lazyops.ai_", font=font("SemiBold", 34), fill=MINT)
    pg = f"{i+1}/{n}"; d.text((W - 80 - d.textlength(pg, font=font("Medium", 32)), 82), pg, font=font("Medium", 32), fill=DIM)
    d.text((80, 220), s["kicker"], font=font("Bold", 34), fill=MINT)
    d.rectangle([80, 275, 180, 283], fill=MINT)
    hs = 104 if s["kind"] == "cover" else 84
    fh = font("ExtraBold", hs)
    y = block(d, wrap(d, s["head"], fh, W - 160), fh, 80, 330, FG, 1.12)
    if s["kind"] == "diagram":
        y += 60
        nodes = s.get("nodes") or [("INPUT", "ideas, emails, forms"), ("AI AGENT", "drafts script + caption"), ("AUTO-PUBLISH", "scheduler posts it")]
        for k, (a, b) in enumerate(nodes):
            top = y + k * 230
            d.rounded_rectangle([80, top, W - 80, top + 150], 28, fill=CARD, outline=MINT if k == 1 else (45, 52, 60), width=4)
            d.text((130, top + 28), a, font=font("ExtraBold", 54), fill=MINT if k == 1 else FG)
            d.text((130, top + 95), b, font=font("Medium", 34), fill=DIM)
            if k < len(nodes) - 1:
                cx = W // 2; d.line([(cx, top + 150), (cx, top + 222)], fill=MINT, width=5)
                d.polygon([(cx - 16, top + 205), (cx + 16, top + 205), (cx, top + 228)], fill=MINT)
    elif s["body"]:
        fb = font("Medium", 40)
        body = s["body"].replace("📌 ", "")
        y += 50
        if s["kind"] == "cta":
            lines = wrap(d, body, fb, W - 240); h = len(lines) * 52
            d.rounded_rectangle([80, y, W - 80, y + h + 80], 30, fill=CARD, outline=MINT, width=4)
            block(d, lines, fb, 120, y + 40, MINT, 1.3)
        else:
            block(d, wrap(d, body, fb, W - 160), fb, 80, y, (185, 192, 200), 1.35)
    if s["kind"] == "cover":
        d.text((80, H - 150), "Swipe →", font=font("Bold", 44), fill=MINT)
    elif i < n - 1:
        d.text((W - 80 - d.textlength("→", font=font("Bold", 48)), H - 140), "→", font=font("Bold", 48), fill=DIM)
    im.save(path)

if __name__ == "__main__":
    for c in CAROUSELS:
        # 1 carousel → carousel/slide_XX.png (legacy); 2+ → carousel/<id>/slide_XX.png
        cdir = os.path.join(OUT, "carousel") if len(CAROUSELS) == 1 else os.path.join(OUT, "carousel", c["id"])
        os.makedirs(cdir, exist_ok=True)
        n = len(c["slides"])
        for i, s in enumerate(c["slides"]): slide(s, i, n, f"{cdir}/slide_{i+1:02d}.png")
    for r in REELS: render_reel(r)

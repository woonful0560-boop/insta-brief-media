"""Original background music for the reels — "cinematic news" style.
Epic but restrained: string-like pads + low pulse ostinato + soft taiko/timpani hits,
gentle build over the reel. No choir, no trailer booms. Usage: python3 music.py <seconds>
Writes bgm.wav in the current directory."""
import numpy as np, wave, sys
SR = 44100; BPM = 100; beat = 60 / BPM; DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 34.0
N = int(SR * DUR); L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(11)

def note(m): return 440 * 2 ** ((m - 69) / 12)

def env(n, a, r):
    e = np.ones(n); A = int(a * SR); Rr = int(r * SR)
    if A + Rr > n: A = n // 2; Rr = n - A
    if A < 1 or Rr < 1: return np.zeros(n)
    e[:A] = np.linspace(0, 1, A); e[-Rr:] *= np.linspace(1, 0, Rr); return e

def onepole(x, a):
    # vectorised-enough one-pole low-pass via scipy-free cumulative approach (chunked loop)
    y = np.empty_like(x); s = 0.0
    for i in range(len(x)): s += a * (x[i] - s); y[i] = s
    return y

def add(buf_l, buf_r, st, sig, pan=0.0):
    n = min(len(sig), N - st)
    if n <= 0 or st < 0: return
    buf_l[st:st + n] += sig[:n] * (1 - pan) ; buf_r[st:st + n] += sig[:n] * (1 + pan)

# progression in D minor: Dm – Bb – F – C  (heroic but serious)
prog = [[50, 57, 62, 65], [46, 53, 58, 62], [41, 48, 53, 57], [48, 55, 60, 64]]
bar = beat * 4; nbars = int(DUR / bar) + 1
intensity = lambda b: min(1.0, 0.45 + 0.55 * b / max(1, nbars - 2))   # slow build

for b in range(nbars):
    ch = prog[b % 4]; st = int(b * bar * SR); n = min(int(bar * SR * 1.1), N - st)
    if n <= 0: break
    t = np.arange(n) / SR; I = intensity(b)
    # string pad: detuned saw-ish (few harmonics) with slow attack
    pad = np.zeros(n)
    for m in ch:
        f = note(m + 12)
        for d in (0.997, 1.0, 1.004):
            for h, g in ((1, 1), (2, 0.45), (3, 0.22), (4, 0.11)):
                pad += g * np.sin(2 * np.pi * f * d * h * t + rng.uniform(0, 6.28))
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5.2 * t)
    pad *= env(n, 0.9, 1.0) * vib * 0.010 * (0.7 + 0.5 * I)
    add(L, R, st, pad * 0.95, -0.08); add(L, R, st, pad * 0.95, 0.08)
    # low strings ostinato (8ths) — the "news urgency" pulse
    for k in range(8):
        s8 = st + int(k * beat / 2 * SR); n8 = int(beat / 2 * SR * 0.95)
        t8 = np.arange(n8) / SR; f = note(ch[0] - 12 + (12 if k in (3, 7) else 0))
        v = sum(g * np.sin(2 * np.pi * f * h * t8) for h, g in ((1, 1), (2, 0.5), (3, 0.25)))
        v *= env(n8, 0.01, 0.12) * (0.055 if k % 2 == 0 else 0.04) * (0.5 + 0.6 * I)
        add(L, R, s8, v)
    # sub bass whole note
    fb = note(ch[0] - 24); nb = int(bar * SR); tb = np.arange(nb) / SR
    add(L, R, st, np.sin(2 * np.pi * fb * tb) * env(nb, 0.05, 0.5) * 0.10)
    # high melody line (horn-ish, soft) from bar 3
    if b >= 2:
        mel = [ch[2] + 12, ch[3] + 12, ch[1] + 24, ch[2] + 12]
        for k, m in enumerate(mel):
            sm = st + int(k * beat * SR); nm = int(beat * SR * 1.1); tm = np.arange(nm) / SR
            f = note(m)
            v = (np.sin(2 * np.pi * f * tm) + 0.3 * np.sin(2 * np.pi * 2 * f * tm)) * env(nm, 0.08, 0.3) * 0.022 * I
            add(L, R, sm, v, 0.15 if k % 2 else -0.15)
    # taiko/timpani hits: beat 1 every bar, plus beat 3 later in the reel
    hits = [0] + ([2] if I > 0.7 else [])
    for k in hits:
        sh = st + int(k * beat * SR); nh = int(0.6 * SR); th = np.arange(nh) / SR
        body = np.sin(2 * np.pi * (55 + 40 * np.exp(-th * 25)) * th) * np.exp(-th * 6)
        noise = onepole(rng.standard_normal(nh), 0.08) * np.exp(-th * 20)
        add(L, R, sh, (body * 0.30 + noise * 0.25) * (0.6 + 0.4 * I))

# soft cymbal swell into the first downbeat and every 4 bars
for b in range(0, nbars, 4):
    end = int(b * bar * SR)
    ns = int(1.2 * SR); st = end - ns
    if st < 0: st = 0; ns = end
    if ns <= 0: continue
    sw = rng.standard_normal(ns); sw = sw - onepole(sw, 0.15)
    sw *= np.linspace(0, 1, ns) ** 2 * 0.03
    add(L, R, st, sw)

# master: fades, gentle compression, modest level
fade = np.ones(N); fi = int(1.0 * SR); fo = int(2.5 * SR)
fade[:fi] = np.linspace(0, 1, fi); fade[-fo:] = np.linspace(1, 0, fo)
L *= fade; R *= fade
for X in (L, R):
    X[:] = np.tanh(X * 1.6) / 1.6
peak = max(abs(L).max(), abs(R).max()); L = L / peak * 0.7; R = R / peak * 0.7
pcm = (np.stack([L, R], 1) * 32767).astype(np.int16)
with wave.open('bgm.wav', 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('ok')

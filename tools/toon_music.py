"""Original background music for ALLGOOD comic reels, one style per story genre.
usage: python3 toon_music.py <mood> <seconds> [out.wav]
moods:
  drama    - cheating / betrayal / suspense: minor key, ticking pizzicato, low pulse, tense strings (think K-drama "something is off")
  romance  - 순정 / love story: soft lo-fi piano + bells + gentle beat, major-7 chords
  comedy   - silly / chaotic: bouncy staccato plucks, walking bass, light swing percussion
  family   - heartwarming / tearjerker: warm piano + strings, slow, hopeful
  mystery  - horror / creepy / thriller: dark drone, music-box melody, heartbeat
  gta      - open-world crime-game vibe (trend, original): 80s Vice-City synthwave + G-funk swing groove, heist energy
The music is fully deterministic per mood (fixed seed), so every episode of a series gets the same track.
Generated from scratch with numpy (no samples, no copyrighted material)."""
import sys, wave
import numpy as np

SR = 44100
mood = sys.argv[1] if len(sys.argv) > 1 else 'drama'
DUR = float(sys.argv[2]) if len(sys.argv) > 2 else 34.0
OUT = sys.argv[3] if len(sys.argv) > 3 else 'bgm.wav'
N = int(SR * DUR)
L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng({'drama': 7, 'romance': 21, 'comedy': 33, 'family': 45, 'mystery': 58, 'gta': 69}.get(mood, 1))

def hz(m): return 440.0 * 2 ** ((m - 69) / 12)

def add(sig, t, gain=1.0, pan=0.0):
    st = int(t * SR); n = min(len(sig), N - st)
    if n <= 0 or st < 0: return
    L[st:st + n] += sig[:n] * gain * (1 - pan); R[st:st + n] += sig[:n] * gain * (1 + pan)

def adsr(n, a=0.01, r=0.1):
    e = np.ones(n); A = max(1, min(int(a * SR), n // 2)); Rr = max(1, min(int(r * SR), n - A))
    e[:A] = np.linspace(0, 1, A); e[-Rr:] *= np.linspace(1, 0, Rr); return e

def lowpass(x, cutoff):
    # simple FFT brick-ish lowpass with soft roll-off
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X *= 1 / (1 + (f / cutoff) ** 4); return np.fft.irfft(X, len(x))

def pluck(m, dur, bright=0.5):
    """Karplus-Strong string (pizzicato / ukulele)."""
    n = int(dur * SR); p = max(2, int(SR / hz(m)))
    buf = rng.uniform(-1, 1, p); buf = lowpass(np.tile(buf, 4), 2000 + 6000 * bright)[:p]
    out = np.zeros(n); d = 0.996 if dur > 0.4 else 0.99
    for i in range(n):
        out[i] = buf[i % p]
        buf[i % p] = d * 0.5 * (buf[i % p] + buf[(i + 1) % p])
    return out * adsr(n, 0.002, 0.05)

def piano(m, dur, vel=1.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    s = sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * (1.2 + k * 0.9)) for k, a in [(1, 1), (2, 0.45), (3, 0.2), (4, 0.1), (5, 0.05)])
    s += 0.15 * np.sin(2 * np.pi * f * 1.003 * t) * np.exp(-t * 1.5)
    return s * adsr(n, 0.004, 0.15) * vel

def bell(m, dur):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    return (np.sin(2 * np.pi * f * t + 2 * np.sin(2 * np.pi * f * 3.5 * t) * np.exp(-t * 4)) * np.exp(-t * 2.5)) * adsr(n, 0.002, 0.2)

def pad(ms, dur, bright=900):
    n = int(dur * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for m in ms:
        for det in (-0.12, 0, 0.12):
            ph = rng.uniform(0, 2 * np.pi)
            s += np.sign(np.sin(2 * np.pi * hz(m + det) * t + ph)) * 0.3 + np.sin(2 * np.pi * hz(m + det) * t + ph)
    s = lowpass(s / (len(ms) * 3), bright)
    return s * adsr(n, min(0.8, dur / 3), min(0.8, dur / 3))

def bass(m, dur, sub=True):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    s = np.sin(2 * np.pi * f * t) + (0.3 * np.sin(2 * np.pi * 2 * f * t) if not sub else 0)
    return s * adsr(n, 0.01, 0.08)

def kick(g=1.0):
    n = int(0.35 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * (45 + 90 * np.exp(-t * 30)) * t) * np.exp(-t * 9) * g

def snare(g=1.0):
    n = int(0.2 * SR); t = np.arange(n) / SR
    return (lowpass(rng.uniform(-1, 1, n), 5000) * 0.8 + 0.3 * np.sin(2 * np.pi * 190 * t)) * np.exp(-t * 18) * g

def hat(g=1.0, open_=False):
    n = int((0.18 if open_ else 0.05) * SR); t = np.arange(n) / SR
    x = rng.uniform(-1, 1, n); x = x - lowpass(x, 7000)
    return x * np.exp(-t * (12 if open_ else 60)) * g

def tick(g=1.0):
    n = int(0.04 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 2400 * t) * np.exp(-t * 120) * g

def heartbeat():
    return np.concatenate([kick(0.9), np.zeros(int(0.02 * SR))]), kick(0.6)

# ---------------------------------------------------------------- arrangements
if mood == 'drama':
    bpm = 92; b = 60 / bpm
    prog = [[57, 60, 64], [53, 57, 60], [50, 53, 57], [52, 56, 59]]   # Am F Dm E (harmonic minor tension)
    roots = [45, 41, 38, 40]
    mel = [76, 74, 72, 71, 72, 69, 71, 68]
    t = 0.0; bar = 0
    while t < DUR:
        c = prog[bar % 4]; r = roots[bar % 4]; sec = bar // 4
        add(pad(c, 4 * b, 700 + 300 * min(sec, 3)), t, 0.22)
        for k in range(8):   # ticking pizzicato ostinato
            add(pluck(c[k % 3] + 12 * (k % 2), b / 2 * 0.9, 0.3), t + k * b / 2, 0.18, -0.3 + 0.6 * (k % 2))
            add(tick(0.04), t + k * b / 2, 1.0, 0.4)
        for k in range(4):
            add(bass(r - 12, b * 0.9), t + k * b, 0.32)
        if sec >= 1:
            add(kick(0.55), t, 1.0); add(kick(0.4), t + 2.5 * b, 1.0)
            add(snare(0.18), t + b, 1.0); add(snare(0.18), t + 3 * b, 1.0)
        if sec >= 2 and bar % 2 == 0:
            for k, m in enumerate(mel[(bar % 4):(bar % 4) + 4]):
                add(piano(m, b * 1.6, 0.55), t + k * b, 0.3, 0.2)
        t += 4 * b; bar += 1
elif mood == 'romance':
    bpm = 78; b = 60 / bpm
    prog = [[65, 69, 72, 76], [62, 65, 69, 72], [58, 62, 65, 69], [60, 64, 67, 70]]  # Fmaj7 Dm7 Bbmaj7 C7
    roots = [41, 38, 46, 36]
    mel = [[81, 79, 77, 76], [77, 76, 74, 72], [74, 76, 77, 79], [79, 77, 76, 72]]
    t = 0.0; bar = 0
    while t < DUR:
        c = prog[bar % 4]; sec = bar // 4
        for k in range(8):
            add(piano(c[[0, 2, 1, 3, 2, 1, 3, 2][k]], b * 1.2, 0.5), t + k * b / 2 + rng.uniform(0, 0.012), 0.22, -0.2)
        add(pad(c, 4 * b, 1200), t, 0.12)
        add(bass(roots[bar % 4], 2 * b), t, 0.3); add(bass(roots[bar % 4] + 7, 2 * b), t + 2 * b, 0.22)
        if sec >= 1:
            for k in range(4):
                add(kick(0.45), t + k * b if k % 2 == 0 else t + k * b + b / 2, 1.0)
                add(hat(0.08), t + k * b + b / 2, 1.0, 0.3)
            add(snare(0.14), t + b, 1.0); add(snare(0.14), t + 3 * b, 1.0)
        for k, m in enumerate(mel[bar % 4]):
            add(bell(m, b * 1.5), t + k * b, 0.09 if sec == 0 else 0.13, 0.25)
        t += 4 * b; bar += 1
elif mood == 'comedy':
    bpm = 120; b = 60 / bpm
    prog = [[60, 64, 67], [65, 69, 72], [67, 71, 74], [60, 64, 67]]   # C F G C
    walk = [[36, 40, 43, 45], [41, 45, 48, 50], [43, 47, 50, 47], [36, 43, 40, 43]]
    mel = [72, 74, 76, 79, 77, 76, 74, 72]
    t = 0.0; bar = 0
    while t < DUR:
        c = prog[bar % 4]
        for k in range(4):
            add(bass(walk[bar % 4][k], b * 0.6, sub=False), t + k * b, 0.3)
            add(pluck(c[0] + 12, b * 0.25, 0.8), t + k * b + b / 2, 0.16, -0.3)
            add(pluck(c[1] + 12, b * 0.25, 0.8), t + k * b + b / 2, 0.12, 0.3)
            add(hat(0.07), t + k * b + b * 0.66, 1.0, 0.4)
        add(kick(0.4), t, 1.0); add(kick(0.4), t + 2 * b, 1.0)
        add(snare(0.16), t + b, 1.0); add(snare(0.16), t + 3 * b, 1.0)
        if bar % 2 == 1 or bar >= 4:
            for k in range(8):
                m = mel[(k + bar) % 8]
                if (k + bar) % 3 != 2: add(pluck(m, b * 0.3, 1.0), t + k * b / 2, 0.2, 0.1)
        t += 4 * b; bar += 1
elif mood == 'family':
    bpm = 70; b = 60 / bpm
    prog = [[60, 64, 67], [55, 59, 62], [57, 60, 64], [53, 57, 60]]   # C G Am F
    roots = [36, 43, 45, 41]
    mel = [[76, 74, 72, 74], [74, 71, 67, 71], [72, 71, 69, 72], [69, 67, 65, 67]]
    t = 0.0; bar = 0
    while t < DUR:
        c = prog[bar % 4]; sec = bar // 4
        for k in range(4):
            add(piano(c[k % 3] + (12 if k == 3 else 0), b * 2, 0.45), t + k * b, 0.24, -0.2)
        add(piano(roots[bar % 4], 4 * b, 0.6), t, 0.25)
        add(pad([m + 12 for m in c], 4 * b, 1500), t, 0.08 + 0.04 * min(sec, 2))
        if sec >= 1:
            for k, m in enumerate(mel[bar % 4]):
                add(piano(m + 12, b * 1.5, 0.5), t + k * b, 0.18, 0.25)
        t += 4 * b; bar += 1
elif mood == 'gta':
    # open-world crime-game vibe (original): Vice-City style 80s synthwave + West-coast G-funk swing, heist tension
    bpm = 96; b = 60 / bpm; sw = b / 2 * 0.16          # swing offset for off-beat 8ths
    prog = [[62, 65, 69, 72], [58, 62, 65, 69], [60, 64, 67, 70], [57, 61, 64, 67]]  # Dm7 Bbmaj7 C7 A7
    roots = [38, 34, 36, 33]
    lead = [[74, 77, 76, 74, 72, 69], [70, 72, 74, 77, 74, 72], [72, 76, 79, 76, 74, 72], [73, 76, 79, 81, 79, 76]]

    def saw_lead(m, dur, glide_from=None):
        n = int(dur * SR); t = np.arange(n) / SR
        f = np.full(n, hz(m))
        if glide_from is not None:
            g = min(n, int(0.06 * SR)); f[:g] = np.linspace(hz(glide_from), hz(m), g)
        ph = 2 * np.pi * np.cumsum(f * (1 + 0.004 * np.sin(2 * np.pi * 5.5 * t))) / SR   # vibrato
        s = np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.15 * np.sin(3 * ph)
        return lowpass(s, 3500) * adsr(n, 0.02, 0.12)

    def gated_snare(g=1.0):
        n = int(0.32 * SR); t = np.arange(n) / SR
        x = lowpass(rng.uniform(-1, 1, n), 6000) * (t < 0.22) * np.exp(-t * 4) + 0.4 * np.sin(2 * np.pi * 180 * t) * np.exp(-t * 20)
        return x * g

    t = 0.0; bar = 0
    while t < DUR:
        c = prog[bar % 4]; r = roots[bar % 4]; sec = bar // 4
        add(pad(c, 4 * b, 1600), t, 0.15)                                   # warm synth chords
        for k in range(8):                                                   # pulsing 8th synth bass (synthwave)
            add(bass(r + (12 if k in (3, 7) else 0), b / 2 * 0.85, sub=False), t + k * b / 2 + (sw if k % 2 else 0), 0.3)
        for k in range(4):                                                   # boom-bap / G-funk groove
            add(kick(0.7), t + k * b if k in (0, 2) else t + k * b + b / 2 if k == 3 else -1, 1.0)
            add(hat(0.08), t + k * b, 1.0, 0.3); add(hat(0.06), t + k * b + b / 2 + sw, 1.0, 0.3)
        add(gated_snare(0.32), t + b, 1.0); add(gated_snare(0.32), t + 3 * b, 1.0)
        if bar % 2 == 1: add(hat(0.08, open_=True), t + 3.5 * b + sw, 1.0, -0.3)
        if sec >= 1:                                                         # glidey lead melody
            prev = None
            for k, m in enumerate(lead[bar % 4]):
                add(saw_lead(m, b * 0.6, prev), t + k * b * 2 / 3, 0.13, 0.15); prev = m
        t += 4 * b; bar += 1
else:  # mystery
    bpm = 66; b = 60 / bpm
    box = [81, 84, 83, 80, 81, 76, 77, 80]
    t = 0.0; bar = 0
    add(pad([33, 40, 45], DUR, 400), 0, 0.35)
    while t < DUR:
        for k in range(8):
            if rng.uniform() < 0.85: add(bell(box[(k + bar * 3) % 8], b), t + k * b / 2, 0.08, 0.3 * np.sin(k))
        a, c2 = heartbeat(); add(a, t, 0.5); add(c2, t + 0.28, 1.0)
        a, c2 = heartbeat(); add(a, t + 2 * b, 0.5); add(c2, t + 2 * b + 0.28, 1.0)
        if bar % 2 == 1: add(pad([45, 46], 4 * b, 600), t, 0.12)
        t += 4 * b; bar += 1

# ---------------------------------------------------------------- master
mix = np.stack([L, R])
fade_in, fade_out = int(0.4 * SR), int(1.8 * SR)
mix[:, :fade_in] *= np.linspace(0, 1, fade_in); mix[:, -fade_out:] *= np.linspace(1, 0, fade_out)
mix = np.tanh(mix / (np.max(np.abs(mix)) + 1e-9) * 1.3) * 0.85
pcm = (mix.T * 32767).astype(np.int16)
with wave.open(OUT, 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('music ok', mood, DUR, OUT)

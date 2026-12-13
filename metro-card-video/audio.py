"""Synthesised sound design + voiceover mix for the metro-card explainer.
usage: python3 audio.py <voDir> <out.wav>
All music / SFX are generated procedurally (no samples). Voiceover = Kokoro TTS wavs v1..v6.wav
"""
import sys, numpy as np, soundfile as sf
from scipy import signal

SR = 44100
DUR = 45.0
N = int(SR * DUR)
rng = np.random.default_rng(42)
L = np.zeros(N); R = np.zeros(N)           # dry bus
MUS_L = np.zeros(N); MUS_R = np.zeros(N)   # music bus (ducked)
REV_L = np.zeros(N); REV_R = np.zeros(N)   # reverb send

def T(d): return np.arange(int(SR * d)) / SR
def add(bus, x, t0, gain=1.0, pan=0.0, rev=0.0):
    """pan -1..1, rev = send amount to reverb"""
    i = int(t0 * SR)
    if i >= N: return
    x = x[: N - i] if i >= 0 else x[-i:]
    i = max(i, 0)
    gl = np.cos((pan + 1) * np.pi / 4); gr = np.sin((pan + 1) * np.pi / 4)
    tgt = {'sfx': (L, R), 'mus': (MUS_L, MUS_R)}[bus]
    tgt[0][i:i + len(x)] += x * gain * gl
    tgt[1][i:i + len(x)] += x * gain * gr
    if rev:
        REV_L[i:i + len(x)] += x * gain * gl * rev
        REV_R[i:i + len(x)] += x * gain * gr * rev

def lp(x, f, o=2): return signal.sosfilt(signal.butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return signal.sosfilt(signal.butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, f1, f2, o=2): return signal.sosfilt(signal.butter(o, [f1, f2], 'band', fs=SR, output='sos'), x)
def env_ad(n, a, d, p=3.0):
    t = np.arange(n) / SR
    e = np.minimum(t / max(a, 1e-4), 1.0) * np.exp(-np.maximum(t - a, 0) * p / max(d, 1e-3))
    return e
def adsr_swell(n, a, r):
    t = np.arange(n) / SR; d = n / SR
    return np.minimum(t / a, 1) * np.minimum((d - t) / r, 1)
def sine(f, d, ph=0): t = T(d); return np.sin(2 * np.pi * f * t + ph)
def sweep(f0, f1, d, expo=True):
    t = T(d)
    f = f0 * (f1 / f0) ** (t / d) if expo else np.linspace(f0, f1, len(t))
    return np.sin(2 * np.pi * np.cumsum(f) / SR)
def noise(d): return rng.standard_normal(int(SR * d))

# ------------------------------------------------------------------ SFX
def whoosh(t0, d=0.9, up=True, gain=.5, pan=0):
    n = noise(d); k = len(n); t = np.arange(k) / k
    lo = lp(n, 500); mid = bp(n, 600, 2800); hi = hp(n, 3500)
    c = (lambda x: x) if up else (lambda x: 1 - x)
    g1 = np.exp(-((c(t) - .15) / .25) ** 2); g2 = np.exp(-((c(t) - .5) / .25) ** 2); g3 = np.exp(-((c(t) - .85) / .22) ** 2)
    x = lo * g1 * 1.4 + mid * g2 * 1.0 + hi * g3 * .6
    e = np.sin(np.pi * t) ** 1.6
    add('sfx', x * e * .35, t0, gain, pan, rev=.25)

def boom(t0, gain=.9):
    t = T(1.8)
    f = 38 + 70 * np.exp(-t * 6)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.2)
    x += lp(noise(1.8), 300) * np.exp(-t * 6) * .7
    add('sfx', x, t0, gain, 0, rev=.3)

def shimmer(t0, d=2.5, gain=.25):
    x = sum(sine(f, d) * np.random.default_rng(int(f)).uniform(.4, 1) for f in [1318, 1760, 2093, 2637, 3136, 3951])
    x *= adsr_swell(len(x), .6, 1.6)
    add('sfx', x * .12, t0, gain, 0, rev=.5)

def tap(t0, gain=.8):
    click = hp(noise(.03), 2500) * env_ad(int(SR * .03), .0005, .01, 4)
    thud = sine(130, .12) * env_ad(int(SR * .12), .002, .05, 4)
    b1 = sine(2093, .06) * env_ad(int(SR * .06), .002, .04, 3)
    b2 = sine(3135, .16) * env_ad(int(SR * .16), .002, .10, 3)
    add('sfx', click * .6, t0, gain); add('sfx', thud * .8, t0, gain)
    add('sfx', b1 * .5, t0 + .015, gain, rev=.15)
    add('sfx', b2 * .5, t0 + .075, gain, rev=.2)

def scan(t0, d=.62, gain=.4):
    half = d / 2
    up = sweep(500, 3400, half); dn = sweep(3400, 600, half)
    x = np.concatenate([up, dn])
    t = np.arange(len(x)) / SR
    x = x * (.6 + .4 * np.sin(2 * np.pi * 26 * t)) * np.sin(np.pi * t / d) ** .5
    x += hp(rng.standard_normal(len(x)), 5000) * .15 * np.sin(np.pi * t / d)
    add('sfx', x, t0, gain, 0, rev=.2)

def beep(t0, f=1568, d=.18, gain=.35, pan=0, rev=.3):
    x = (sine(f, d) + .3 * sine(f * 2, d)) * env_ad(int(SR * d), .004, d * .8, 3)
    add('sfx', x, t0, gain, pan, rev)

def chirp(t0, gain=.12):
    f = rng.choice([1760, 2093, 2349, 2794, 3136, 3520, 4186])
    d = rng.uniform(.03, .07)
    x = sweep(f, f * rng.uniform(.9, 1.35), d) * env_ad(int(SR * d), .002, d * .8, 3)
    add('sfx', x, t0, gain, rng.uniform(-.7, .7), rev=.35)

def chirps(a, b, dens, gain=.12):
    t = a
    while t < b:
        chirp(t, gain); t += rng.exponential(1.0 / dens)

def servo(t0, d=.7, gain=.35):
    t = T(d); f = 90 + 90 * np.sin(np.pi * t / d) ** .7
    x = signal.sawtooth(2 * np.pi * np.cumsum(f) / SR) * .5 + .3 * np.sin(2 * np.pi * np.cumsum(f * 2.01) / SR)
    x = lp(x, 1400) * np.sin(np.pi * t / d) ** .6
    add('sfx', x, t0, gain, 0, rev=.15)
    thunk = sine(75, .2) * env_ad(int(SR * .2), .003, .1, 4)
    thunk[:int(SR*.1)] += lp(noise(.1), 400) * env_ad(int(SR * .1), .001, .04, 4)
    add('sfx', thunk[:min(len(thunk),int(SR*.1))] if False else thunk, t0 + d - .03, gain * 1.2)

def ding(t0, f=1318, gain=.4, pan=0):
    d = 1.6; t = T(d)
    x = sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * dc) for m, a, dc in [(1, 1, 3), (2.76, .35, 5), (5.4, .15, 8), (.5, .3, 2.5)])
    add('sfx', x, t0, gain, pan, rev=.45)

def confirm(t0, gain=.5):
    ding(t0, 987.8, gain * .8, -.1); ding(t0 + .13, 1318.5, gain, .1); ding(t0 + .28, 1975.5, gain * .7, 0)

def tick(t0, f=1900, gain=.18):
    x = sine(f, .02) * env_ad(int(SR * .02), .001, .012, 3)
    add('sfx', x, t0, gain, 0, rev=.1)

def key(t0, gain=.07):
    x = hp(noise(.012), 3000) * env_ad(int(SR * .012), .0005, .006, 3)
    add('sfx', x, t0, gain, rng.uniform(-.2, .2))

def zip_(t0, d=.8, gain=.3, up=True):
    x = sweep(300, 2800, d) if up else sweep(2800, 300, d)
    x *= np.sin(np.pi * np.arange(len(x)) / len(x)) ** 1.5
    x += hp(rng.standard_normal(len(x)), 4000) * .08
    add('sfx', x, t0, gain, 0, rev=.3)

def train(t0, t1, gain=.5):
    d = t1 - t0; n = int(SR * d); t = np.arange(n) / SR
    # speed profile approx the animation: move 14.0-15.9, 16.4-18.3, 18.8-20.5 (global times)
    gt = t + t0
    def seg(a, b): return np.clip((gt - a) / (b - a), 0, 1)
    sp = np.sin(np.pi * seg(14.0, 15.9)) ** .6 * (gt < 16.2) + np.sin(np.pi * seg(16.4, 18.3)) ** .6 * ((gt >= 16.2) & (gt < 18.6)) + np.sin(np.pi * seg(18.8, 20.5)) ** .6 * (gt >= 18.6)
    sp = lp(sp, 8, 1)
    rumble = lp(noise(d), 160) * 3.0 + lp(noise(d), 700) * .6
    x = rumble * (.12 + .88 * sp)
    # wheel clacks with rate ~ speed
    ph = np.cumsum(sp * 7.5) / SR
    clk_idx = np.where(np.diff(np.floor(ph)) > 0)[0]
    for i in clk_idx:
        c = lp(hp(noise(.05), 600), 3500) * env_ad(int(SR * .05), .001, .02, 4)
        j = min(i, n - len(c) - 1)
        x[j:j + len(c)] += c * .55 * (.3 + sp[i])
    # electric whine
    f = 220 + 520 * sp
    w = np.sin(2 * np.pi * np.cumsum(f) / SR) * sp * .05
    x += w
    x = lp(x, 6000)
    add('sfx', x, t0, gain, 0, rev=.12)

def station_ping(t0): ding(t0, 880, .22); ding(t0 + .12, 660, .18)

# ------------------------------------------------------------------ MUSIC
def midi(m): return 440 * 2 ** ((m - 69) / 12)
CHORDS = [  # (start, dur, root midi, third, fifth)
    (0.0, 5.6, 45, [57, 60, 64]),   # Am
    (5.6, 5.6, 41, [53, 57, 60]),   # F
    (11.2, 5.6, 36, [55, 60, 64]),  # C
    (16.8, 5.6, 43, [55, 59, 62]),  # G
    (22.4, 5.6, 45, [57, 60, 64]),  # Am
    (28.0, 5.6, 41, [53, 57, 60]),  # F
    (33.6, 5.6, 36, [55, 60, 64]),  # C
    (39.2, 6.0, 45, [57, 60, 64, 69]),  # Am (resolve)
]
def pad(f, d, bright):
    t = T(d); x = 0
    for det in (-7, -3, 0, 3, 7):
        ff = f * 2 ** (det / 1200)
        x = x + signal.sawtooth(2 * np.pi * ff * t + rng.uniform(0, 6))
    x = lp(x, 400 + 2600 * bright, 2) * .2
    return x * adsr_swell(len(x), 1.8, 2.0)

def build_music():
    for (s, d, root, ch) in CHORDS:
        # brightness grows through the piece
        br = np.clip(s / 40, 0, 1) * .8 + .1
        for m in ch:
            add('mus', pad(midi(m), d + 1.2, br), s, .16, rng.uniform(-.5, .5), rev=.35)
        sub = sine(midi(root), d + .5) * adsr_swell(int(SR * (d + .5)), .5, 1.0)
        add('mus', sub, s, .42)
        add('mus', sine(midi(root + 12), d) * adsr_swell(int(SR * d), .8, 1.0) * .25, s, .22)
    # plucky arpeggio from 5s, 8th notes at 100bpm (0.3s) with dotted-8th echo feel
    beat = .3
    t = 5.0
    k = 0
    pat = [0, 1, 2, 1, 2, 3, 2, 1]
    while t < 43.5:
        s, d, root, ch = next(c for c in reversed(CHORDS) if c[0] <= t)
        notes = (ch + [ch[0] + 12])
        m = notes[pat[k % len(pat)] % len(notes)] + 12
        f = midi(m); dd = .5
        tt = T(dd); x = (np.sin(2 * np.pi * f * tt) + .4 * np.sin(4 * np.pi * f * tt) * np.exp(-tt * 12)) * np.exp(-tt * 7)
        vol = .09 * np.clip((t - 5) / 4, 0, 1) * (1.0 if t < 38 else 1.15) * (1 - .6 * np.clip((t - 43) / 1.0, 0, 1))
        add('mus', x, t, vol, np.sin(k * .7) * .5, rev=.4)
        add('mus', x, t + beat * 1.5, vol * .35, -np.sin(k * .7) * .5, rev=.4)
        t += beat; k += 1
    # soft pulse (kick-ish heartbeat) between 13 and 38
    t = 13.0
    while t < 38.0:
        tt = T(.4); f = 52 + 60 * np.exp(-tt * 30)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9)
        add('mus', x, t, .16 * np.clip((t - 13) / 3, 0, 1) * (1 - np.clip((t - 36) / 2, 0, 1)))
        t += .6
    # intro drone riser 0-5
    d = 5.0; t = T(d)
    dr = sum(np.sin(2 * np.pi * f * t) for f in (55, 82.4, 110)) * (t / d) ** 2
    add('mus', dr * .1, 0, 1, 0, rev=.3)
    # final shimmer swell and tail
    add('mus', sum(sine(midi(m), 5.5) for m in (81, 84, 88, 93)) * adsr_swell(int(SR * 5.5), 1.5, 3.5) * .05, 39.5, 1, 0, rev=.6)

# ------------------------------------------------------------------ SFX TIMELINE (matches scene.html)
def build_sfx():
    boom(.42, .8); shimmer(.5, 2.0, .3)
    whoosh(.9, .9, True, .35)                  # gate rises
    whoosh(1.75, 1.2, True, .6)                # card approaches
    tap(3.0, .85); scan(3.03, .64, .45)
    beep(3.62, 1568, .2, .3); servo(3.75, .75, .35)
    whoosh(4.45, .9, True, .8)                 # transition 1->2
    # scene 2
    whoosh(5.0, .8, False, .35)
    t = T(1.3); x = sweep(200, 1800, 1.3) * np.sin(np.pi * t / 1.3) ** 2
    add('sfx', x, 7.0, .25, 0, rev=.4)         # x-ray dive
    whoosh(7.1, 1.2, True, .4)
    whoosh(8.4, 1.0, False, .3)                # reader rises
    chirps(8.8, 10.2, 7, .13)
    for i in range(10): beep(10.1 + i * .06, 2400 + 140 * i, .05, .12, rev=.2)   # data to system
    for i, tk in enumerate(np.arange(10.4, 11.5, .035)): key(tk)
    confirm(11.55, .45)
    whoosh(12.3, .8, True, .7)
    # scene 3
    train(13.9, 20.7, .55)
    beep(13.7, 880, .25, .2)
    for a in (15.9, 18.3, 20.5): station_ping(a)
    whoosh(20.3, .9, True, .7)
    # scene 4
    whoosh(21.0, 1.0, False, .3)
    for tk in np.arange(21.5, 22.5, .26): tick(tk, 160, .25)   # footsteps (soft thud)
    tap(22.75, .85); scan(22.78, .55, .35)
    beep(23.35, 1175, .2, .22)
    beep(24.3, 1568, .12, .22, -.4); beep(25.0, 1568, .12, .22, .4)
    zip_(25.5, 1.4, .3)
    ding(27.0, 1568, .2)
    whoosh(28.2, .9, True, .7)
    # scene 5
    beep(29.9, 1319, .1, .2); beep(30.9, 1760, .1, .2)
    t = T(.7); add('sfx', sweep(300, 2400, .7) * np.sin(np.pi * t / .7) ** 2, 30.4, .22, 0, rev=.3)
    whoosh(32.05, .6, True, .35)
    for i, tk in enumerate(np.linspace(32.7, 33.5, 14)): tick(tk, 1500 + 40 * i, .2)
    confirm(33.55, .6)
    whoosh(33.9, .8, False, .3)
    servo(34.7, .9, .4); beep(35.0, 1568, .2, .25)
    whoosh(37.1, .9, True, .8)
    # scene 6
    shimmer(38.8, 3.0, .35)
    for i, tk in enumerate((39.0, 39.1, 39.2)): beep(tk, 1760 * (1 + .25 * i), .08, .15, rev=.4)
    ding(40.4, 880, .22); ding(42.0, 659.3, .18)
    add('sfx', sine(55, 3.0) * adsr_swell(int(SR * 3.0), .2, 2.8) * .5, 41.9, .5, 0, rev=.2)

def reverb(x, d=1.8, damp=3.0):
    n = int(SR * d); t = np.arange(n) / SR
    ir = rng.standard_normal(n) * np.exp(-t * damp)
    ir = lp(ir, 5000); ir /= np.sqrt((ir ** 2).sum())
    return signal.fftconvolve(x, ir)[:N]

def main():
    vo_dir, out = sys.argv[1], sys.argv[2]
    build_sfx(); build_music()
    # --- voiceover
    VO_T = [0.6, 5.3, 13.4, 21.4, 30.0, 38.6]
    vo = np.zeros(N)
    for i, t0 in enumerate(VO_T, 1):
        a, sr = sf.read(f'{vo_dir}/v{i}.wav'); a = a if a.ndim == 1 else a[:, 0]
        a = signal.resample_poly(a, SR * 1, sr)
        a = hp(a, 70, 2)
        a = a / np.abs(a).max() * .9
        j = int(t0 * SR); vo[j:j + len(a)] += a[:N - j]
    # gentle warmth + presence, compression
    vo = vo + .25 * lp(vo, 300) + .12 * bp(vo, 2500, 5000)
    env = np.abs(vo); env = signal.sosfilt(signal.butter(1, 6, 'low', fs=SR, output='sos'), env)
    gain = 1 / np.maximum(1, env / .35) ** .5
    vo = vo * gain
    vo /= np.abs(vo).max(); vo *= .92
    duck = signal.sosfilt(signal.butter(1, 3, 'low', fs=SR, output='sos'), np.clip(np.abs(vo) * 4, 0, 1))
    duck = np.clip(duck / max(duck.max(), 1e-6), 0, 1) ** .7
    mg = (1 - .7 * duck) * .62
    # --- mix
    vrl = reverb(vo * .5, 1.2, 4.0)
    rv_l = reverb(REV_L, 2.2, 2.6); rv_r = reverb(REV_R, 2.4, 2.6)
    mL = MUS_L * mg; mR = MUS_R * mg
    outL = L * .9 + mL * 1.0 + rv_l * .55 + vo * 1.25 + vrl * .12
    outR = R * .9 + mR * 1.0 + rv_r * .55 + vo * 1.25 + vrl * .12
    sp=np.abs(vo)>.02
    r=lambda x:20*np.log10(np.sqrt((x[sp]**2).mean())+1e-9)
    print('during speech dB: vo %.1f music %.1f sfx %.1f'%(r(vo),r(mL),r(L)))
    st = np.stack([outL, outR], 1)
    # fade in/out
    fi = np.clip(np.arange(N) / (.05 * SR), 0, 1); fo = np.clip((N - np.arange(N)) / (1.2 * SR), 0, 1)
    st *= (fi * fo)[:, None]
    st = np.tanh(st * 1.1) / np.tanh(1.1)       # soft limiter
    st = st / np.abs(st).max() * .89
    sf.write(out, st.astype(np.float32), SR, subtype='PCM_16')
    print('wrote', out, 'peak', np.abs(st).max(), 'rms dB', 20 * np.log10(np.sqrt((st ** 2).mean())))

main()

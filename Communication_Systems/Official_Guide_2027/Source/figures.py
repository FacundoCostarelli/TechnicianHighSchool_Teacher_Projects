"""Figures of the guide, drawn from scratch. Every function takes the language ('es' or 'en')."""
import math, os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Polygon, Rectangle
from scipy.special import jv
INK, GR, LG, PA = '#14213d', '#5c677d', '#d5dbe3', '#eef3f8'
B, O, T, RED = '#257de0', '#e8590c', '#0a9b7f', '#d6336c'
plt.rcParams.update({'font.family': 'Calibri', 'font.size': 13, 'axes.edgecolor': GR, 'axes.labelcolor': INK, 'text.color': INK, 'xtick.color': GR, 'ytick.color': GR,
    'axes.spines.top': False, 'axes.spines.right': False, 'axes.linewidth': 1, 'lines.linewidth': 2, 'mathtext.fontset': 'custom', 'mathtext.rm': 'Calibri', 'mathtext.it': 'Calibri:italic',
    'mathtext.bf': 'Calibri:bold', 'axes.titlesize': 14, 'axes.titleweight': 'bold', 'axes.titlelocation': 'left', 'legend.frameon': False, 'axes.unicode_minus': True, 'svg.fonttype': 'path', 'svg.hashsalt': 'guide'})
REG = {}
def fig(f): REG[f.__name__] = f; return f
def dec(s, L): return str(s).replace('.', ',') if L == 'es' else str(s)
def new(w=9, h=3.2, n=1, m=1, **k): return plt.subplots(n, m, figsize=(w, h), layout='constrained', **k)
def quiet(a, x=None, y=None):
    a.set_yticks([]); a.set_xticks([])
    if x: a.set_xlabel(x)
    if y: a.set_ylabel(y)
def canvas(w, h):
    f, a = plt.subplots(figsize=(w, h)); f.subplots_adjust(0, 0, 1, 1); a.set_xlim(0, w); a.set_ylim(0, h); a.axis('off'); a.set_aspect('equal'); return f, a
def box(a, x, y, s, w=1.25, h=.72, c=INK, fc=PA, fs=12.5):
    a.add_patch(FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle='round,pad=0,rounding_size=.09', fc=fc, ec=c, lw=1.5)); a.text(x, y, s, ha='center', va='center', fontsize=fs, linespacing=1.05)
def mul(a, x, y, r=.26, s='×'):
    a.add_patch(Circle((x, y), r, fc='white', ec=INK, lw=1.5)); a.text(x, y - .01, s, ha='center', va='center', fontsize=19)
def arr(a, x0, y0, x1, y1, s=None, c=INK, up=.16, fs=12):
    a.annotate('', (x1, y1), (x0, y0), arrowprops=dict(arrowstyle='-|>', color=c, lw=1.5, shrinkA=0, shrinkB=0))
    if s: a.text((x0+x1)/2, (y0+y1)/2 + up, s, ha='center', va='center', fontsize=fs, color=c)
def ant(a, x, y, h=.55, c=INK):
    a.plot([x, x], [y, y+h], color=c, lw=1.6); a.plot([x-.18, x, x+.18], [y+h, y+h-.24, y+h], color=c, lw=1.6)
def stems(a, P, unit='', lab=True, c=B, fmt=None, L='es', cs=None, pad=.06, fs=12):
    m = max(p[1] for p in P); xs = [p[0] for p in P]; r = (max(xs)-min(xs)) or 1
    for i, p in enumerate(P):
        k = (cs[i] if cs else c); p[1] > m*.01 and a.annotate('', (p[0], p[1]), (p[0], 0), arrowprops=dict(arrowstyle='-|>', color=k, lw=2.4, shrinkA=0, shrinkB=0))
        if lab: a.text(p[0], p[1] + m*pad*.5, p[2] if len(p) > 2 else dec(p[1], L) + unit, ha='center', va='bottom', fontsize=fs)
    a.set_ylim(0, m*1.28); a.set_xlim(min(xs)-r*.22, max(xs)+r*.22); a.set_xticks(xs); a.set_xticklabels([dec(x, L) for x in xs]); a.spines['left'].set_visible(False); a.set_yticks([])
t = np.linspace(0, 1, 6000)
# ---------- chapter 1
@fig
def chain(L):
    f, a = canvas(10, 2.5); y = 1.35; E = L == 'en'
    N = ['Source' if E else 'Fuente', 'Transmitter\n(modulator)' if E else 'Transmisor\n(modulador)', 'Channel' if E else 'Canal', 'Receiver\n(demodulator)' if E else 'Receptor\n(demodulador)', 'Destination' if E else 'Destino']
    X = [.9, 2.9, 5, 7.1, 9.1]
    for x, n in zip(X, N): box(a, x, y, n, 1.4, .85, fc='#fff1e8' if n in ('Canal', 'Channel') else PA, c=O if n in ('Canal', 'Channel') else INK)
    for i in range(4): arr(a, X[i]+.7, y, X[i+1]-.7, y)
    arr(a, 5, .3, 5, y-.43, c=O); a.text(5.15, .38, 'Noise, attenuation, interference' if E else 'Ruido, atenuación, interferencia', color=O, va='center')
    for x, s in ((1.9, 'message' if E else 'mensaje'), (3.95, 's(t)'), (6.05, 'r(t)'), (8.1, 'message' if E else 'mensaje')): a.text(x, y+.62, s, ha='center', fontsize=12, color=GR)
    return f
@fig
def bands(L):
    f, a = canvas(10, 2.6); E = L == 'en'
    N = ['VLF', 'LF', 'MF', 'HF', 'VHF', 'UHF', 'SHF', 'EHF']; F = ['3 kHz', '30 kHz', '300 kHz', '3 MHz', '30 MHz', '300 MHz', '3 GHz', '30 GHz', '300 GHz']
    U = ['Submarines||Submarinos', 'Time\nsignals||Señales\nhorarias', 'AM radio||Radio AM', 'Short wave,\nradio hams||Onda corta,\nradioaficionados', 'FM, aircraft||FM, aviones', 'TV, cellular,\nWi-Fi 2.4||TV, celular,\nWi-Fi 2,4', 'Satellite,\n5G, radar||Satélite,\n5G, radar', 'mm-wave\n5G||5G\nmilimétrico']
    import matplotlib.colors as mc
    for i in range(8):
        k = plt.cm.Blues(.18+.09*i); a.add_patch(Rectangle((.5+1.13*i, 1.05), 1.1, .7, fc=k)); a.text(1.05+1.13*i, 1.4, N[i], ha='center', va='center', weight='bold', color='white' if i > 3 else INK, fontsize=14)
        a.text(1.05+1.13*i, .9, U[i].split('||')[0 if E else 1], ha='center', va='top', fontsize=10.5)
    for i, s in enumerate(F): a.text(.5+1.13*i, 1.88, s, ha='center', fontsize=10.5, color=GR)
    a.text(.5, 2.3, 'higher frequency → shorter wavelength → smaller antenna' if E else 'más frecuencia → menor longitud de onda → antena más chica', fontsize=12.5, color=O, weight='bold')
    return f
@fig
def level(L):
    E = L == 'en'; f, a = new(9, 3.5)
    X = [0, 1, 1.001, 4, 4.001, 5]; Y = [40, 40, 40, -10, -10, 20]
    a.plot([0, 1, 4, 5, 6], [40, 40, -10, 20, 20], color=B, lw=2.6); a.axhline(-84, color=O, ls='--'); a.text(.05, -80, 'Noise at the input: −94 dBm + NF 10 dB = −84 dBm' if E else 'Ruido a la entrada: −94 dBm + NF 10 dB = −84 dBm', color=O)
    for x, y, s in ((.5, 47, 'Pt = 40 dBm (10 W)'), (2.75, 24, '10 km × 5 dB/km = −50 dB'), (4, -24, 'Pr = −10 dBm'), (5.5, 27, 'Pout = 20 dBm')): a.text(x, y, s, ha='center')
    a.set_xticks([.5, 2.5, 4.5, 5.5]); a.set_xticklabels(['Transmitter', 'Channel', 'Amplifier +30 dB', 'Load'] if E else ['Transmisor', 'Canal', 'Amplificador +30 dB', 'Carga']); a.set_ylabel('dBm'); a.set_ylim(-100, 62)
    return f
# ---------- chapter 2
@fig
def sine(L):
    E = L == 'en'; f, a = new(9, 2.9); x = np.linspace(0, 2.25, 800); a.plot(x, np.sin(2*np.pi*x), color=B); a.axhline(0, color=GR, lw=1); a.axhline(.707, color=T, ls='--', lw=1.4)
    a.annotate('', (.25, 1.14), (1.25, 1.14), arrowprops=dict(arrowstyle='<|-|>', color=INK)); a.text(.75, 1.2, 'T = 1/f', ha='center')
    a.annotate('', (1.25, 0), (1.25, 1), arrowprops=dict(arrowstyle='<|-|>', color=O)); a.text(1.28, .35, 'Vp', color=O); a.text(1.45, .5, 'Vrms = Vp/√2 ≈ 0.707·Vp' if E else 'Vef = Vp/√2 ≈ 0,707·Vp', color=T)
    a.set_ylim(-1.15, 1.45); quiet(a, 'time' if E else 'tiempo', 'v(t)'); return f
@fig
def square(L):
    E = L == 'en'; f, (a, b) = new(10, 3.2, 1, 2)
    s = np.sign(np.sin(2*np.pi*2*t)); a.plot(t, s, color=LG, lw=2.5); y = sum(4/np.pi/k*np.sin(2*np.pi*2*k*t) for k in (1, 3, 5)); a.plot(t, y, color=B); a.plot(t, 4/np.pi*np.sin(4*np.pi*t), color=O, lw=1.3)
    quiet(a, 'time' if E else 'tiempo'); a.set_title('Sum of harmonics 1 + 3 + 5' if E else 'Suma de armónicas 1 + 3 + 5')
    stems(b, [(k, round(4/np.pi/k, 2)) for k in (1, 3, 5, 7, 9)], L=L); b.set_xticklabels(['f₀', '3f₀', '5f₀', '7f₀', '9f₀']); b.set_title('Spectrum: 4A/(nπ), odd n only' if E else 'Espectro: 4A/(nπ), solo n impar'); return f
@fig
def filters(L):
    E = L == 'en'; f, ax = new(10, 2.8, 1, 3, sharey=True); w = np.logspace(-2, 2, 400); lp = -10*np.log10(1+w**2); hp = -10*np.log10(1+w**-2); q = 3; bp = -10*np.log10(1+(q*(w-1/w))**2)
    for a, y, n in zip(ax, (lp, hp, bp), (('Low-pass', 'High-pass', 'Band-pass') if E else ('Pasa bajos', 'Pasa altos', 'Pasa banda'))):
        a.semilogx(w, y, color=B); a.axhline(-3, color=O, ls='--', lw=1.3); a.set_title(n); a.set_xticks([.01, .1, 1, 10, 100]); a.set_xticklabels(['', '', 'fc' if y is not bp else 'f₀', '', '']); a.minorticks_off(); a.set_ylim(-42, 4); a.set_yticks([0, -20, -40])
    ax[0].set_ylabel('dB'); ax[0].text(.012, -8, '−3 dB', color=O); return f
@fig
def rc(L):
    E = L == 'en'; f, a = canvas(9, 2.3)
    def R(x, y): a.add_patch(Rectangle((x-.35, y-.13), .7, .26, fc=PA, ec=INK, lw=1.5)); a.text(x, y+.3, 'R', ha='center')
    def C(x, y, v=True):
        if v: a.plot([x-.22, x+.22], [y+.06]*2, color=INK, lw=2.4); a.plot([x-.22, x+.22], [y-.06]*2, color=INK, lw=2.4); a.text(x-.4, y, 'C', va='center')
        else: a.plot([x-.06]*2, [y-.22, y+.22], color=INK, lw=2.4); a.plot([x+.06]*2, [y-.22, y+.22], color=INK, lw=2.4); a.text(x, y+.3, 'C', ha='center')
    def ln(*p): a.plot([q[0] for q in p], [q[1] for q in p], color=INK, lw=1.5)
    y, g = 1.6, .4
    ln((.6, y), (1.25, y)); R(1.6, y); ln((1.95, y), (3.6, y)); ln((2.7, y), (2.7, 1.06)); C(2.7, 1); ln((2.7, .94), (2.7, g)); ln((.6, g), (3.6, g))
    ln((5.4, y), (6.34, y)); C(6.4, y, False); ln((6.46, y), (8.4, y)); ln((7.5, y), (7.5, 1.3)); a.add_patch(Rectangle((7.37, .7), .26, .6, fc=PA, ec=INK, lw=1.5)); a.text(7.2, 1, 'R', va='center'); ln((7.5, .7), (7.5, g)); ln((5.4, g), (8.4, g))
    for x, s in ((.45, 'Vi'), (3.8, 'Vo'), (5.25, 'Vi'), (8.6, 'Vo')): a.text(x, 1, s, ha='center', va='center', color=B)
    a.text(2.1, 2.1, 'Low-pass' if E else 'Pasa bajos', ha='center', weight='bold'); a.text(6.9, 2.1, 'High-pass' if E else 'Pasa altos', ha='center', weight='bold'); return f
# ---------- chapter 3
def amwave(a, vmax=30, vmin=10, nc=24, nm=1.6, unit='V', L='es', lab=True, ph=np.pi/2):
    A, m = (vmax+vmin)/2, (vmax-vmin)/(vmax+vmin); e = A*(1+m*np.sin(2*np.pi*nm*t+ph)); a.plot(t, e*np.cos(2*np.pi*nc*t), color=B, lw=1.1); a.plot(t, e, color=O); a.plot(t, -e, color=O); a.axhline(0, color=GR, lw=.8)
    if lab:
        x0 = 0 if ph else .25/nm; x1 = .5/nm if ph else .75/nm
        for x, v, s in ((x0, vmax, 'Vmáx' if L == 'es' else 'Vmax'), (x1, vmin, 'Vmín' if L == 'es' else 'Vmin')):
            a.annotate('', (x, 0), (x, v), arrowprops=dict(arrowstyle='<|-|>', color=INK, lw=1.4, shrinkA=0, shrinkB=0)); a.text(x+.012, v+vmax*.07, f'{s} = {dec(vmax if v == vmax else vmin, L)} {unit}', va='bottom', bbox=dict(fc='white', ec='none', pad=1, alpha=.85))
    a.set_ylim(-vmax*1.12, vmax*1.42); a.set_xlim(-.02, 1)
@fig
def am_env(L, vmax=30, vmin=10, unit='V'):
    f, a = new(9, 3.1); amwave(a, vmax, vmin, L=L, unit=unit); quiet(a, 'time' if L == 'en' else 'tiempo'); a.spines['left'].set_visible(False); return f
def spec(L, P, xl='kHz', unit=' V', cs=None, w=8):
    f, a = new(w, 2.6); stems(a, P, unit, L=L, cs=cs or [T]*(len(P)//2)+[B]*(len(P) % 2)+[T]*(len(P)//2)); a.set_xlabel(('frequency' if L == 'en' else 'frecuencia') + f' [{xl}]'); return f
@fig
def am_spec(L):
    E = L == 'en'; f, (a, b) = new(10, 3, 1, 2)
    stems(a, [(-5, .4, 'mAc/2'), (0, 1, 'Ac'), (5, .4, 'mAc/2')], cs=[T, B, T]); a.set_xticklabels(['fc−fm', 'fc', 'fc+fm']); a.set_title('One tone' if E else 'Un solo tono')
    b.set_xlim(-10, 10); b.set_ylim(0, 1.28); b.add_patch(Polygon([(-7, 0), (-7, .14), (-1, .42), (-1, 0)], fc=T, alpha=.75)); b.add_patch(Polygon([(7, 0), (7, .14), (1, .42), (1, 0)], fc=T, alpha=.75)); b.annotate('', (0, 1), (0, 0), arrowprops=dict(arrowstyle='-|>', color=B, lw=2.4, shrinkA=0, shrinkB=0))
    b.set_xticks([-7, 0, 7]); b.set_xticklabels(['fc−fmax', 'fc', 'fc+fmax'] if E else ['fc−fmáx', 'fc', 'fc+fmáx']); b.set_yticks([]); b.spines['left'].set_visible(False); b.set_title('Voice or music' if E else 'Voz o música'); b.text(-4, .5, 'LSB' if E else 'BLI', ha='center'); b.text(4, .5, 'USB' if E else 'BLS', ha='center')
    b.annotate('', (-7, .72), (7, .72), arrowprops=dict(arrowstyle='<|-|>', color=INK)); b.text(3.4, .76, 'BW = 2·fmax' if E else 'BW = 2·fmáx', ha='center'); return f
@fig
def am_m(L):
    E = L == 'en'; f, ax = new(10, 2.7, 1, 3)
    for a, m, s in zip(ax, (.5, 1, 1.5), (('m = 0.5  correct', 'm = 1  the limit', 'm = 1.5  overmodulated') if E else ('m = 0,5  correcta', 'm = 1  el límite', 'm = 1,5  sobremodulada'))):
        e = 1+m*np.cos(4*np.pi*t); a.plot(t, e*np.cos(2*np.pi*28*t), color=B, lw=1); a.plot(t, abs(e), color=O if m <= 1 else RED); a.plot(t, -abs(e), color=O if m <= 1 else RED); a.set_ylim(-2.7, 2.7); quiet(a); a.set_title(s)
    return f
@fig
def am_pow(L):
    E = L == 'en'; f, a = new(9, 2.6); M = [1, .5, .25]
    for i, m in enumerate(M):
        tot = 1+m*m/2; c = 1/tot*100; a.barh(i, c-.4, color=B, height=.55); a.barh(i, 100-c, left=c, color=T, height=.55); a.text(c/2, i, dec(f'{c:.1f}', L)+' %', va='center', ha='center', color='white', weight='bold'); a.text(101, i, dec(f'{100-c:.1f}', L)+' %', va='center')
    a.set_yticks(range(3)); a.set_yticklabels([dec(f'm = {m:g}', L) for m in M]); a.set_xticks([]); a.spines['bottom'].set_visible(False); a.set_xlim(0, 112); a.set_title('Carrier (blue) and sidebands (green): share of the total power' if E else 'Portadora (azul) y bandas laterales (verde): parte de la potencia total'); return f
# ---------- chapter 4
@fig
def dsb_ssb(L):
    E = L == 'en'; f, ax = new(10, 2.7, 1, 3, sharey=True)
    for i, (a, s) in enumerate(zip(ax, (('Full AM: BW = 2fm', 'DSB-SC: BW = 2fm', 'SSB (USB): BW = fm') if E else ('AM completa: BW = 2fm', 'DBL-PS: BW = 2fm', 'BLU (BLS): BW = fm')))):
        if i < 2: a.add_patch(Polygon([(-7, 0), (-7, .16), (-1, .6), (-1, 0)], fc=T))
        a.add_patch(Polygon([(7, 0), (7, .16), (1, .6), (1, 0)], fc=T))
        if i == 0: a.annotate('', (0, 1), (0, 0), arrowprops=dict(arrowstyle='-|>', color=B, lw=2.6, shrinkA=0, shrinkB=0))
        else: a.plot([0, 0], [0, .9], color=LG, ls=':')
        a.set_xlim(-9, 9); a.set_ylim(0, 1.1); a.set_xticks([0]); a.set_xticklabels(['fc']); a.set_yticks([]); a.spines['left'].set_visible(False); a.set_title(s)
    return f
@fig
def dsb_time(L):
    E = L == 'en'; f, a = new(9, 2.7); m = np.cos(4*np.pi*t); a.plot(t, m*np.cos(2*np.pi*30*t), color=B, lw=1.1); a.plot(t, m, color=O); a.plot(t, -m, color=O, ls='--', lw=1.2)
    for x in (.125, .375): a.annotate('phase jumps 180°' if E else 'la fase salta 180°', (x, 0), (x, 1.2), ha='center', arrowprops=dict(arrowstyle='-|>', color=INK), fontsize=12)
    a.set_ylim(-1.1, 1.4); quiet(a, 'time' if E else 'tiempo'); return f
@fig
def sync(L):
    E = L == 'en'; f, a = canvas(9, 2.3); y = 1.5; arr(a, .4, y, 2.04, y, 'm(t)·cos(2πfct)', up=.22); mul(a, 2.3, y); arr(a, 2.56, y, 4.3, y, '½m(t) + …2fc', up=.22); box(a, 5, y, 'Low-pass\nfilter' if E else 'Filtro\npasa bajos', 1.4, .8); arr(a, 5.7, y, 7.6, y, '½·m(t)·cos θ', up=.22); box(a, 2.3, .4, 'Local osc. cos(2πfct + θ)' if E else 'Osc. local cos(2πfct + θ)', 2.7, .5); arr(a, 2.3, .65, 2.3, y-.26); a.text(7.75, y, 'audio', va='center'); return f
@fig
def ssb_gen(L):
    E = L == 'en'; f, a = canvas(10, 3.5)
    a.text(.2, 3.25, 'Filter method' if E else 'Método de filtrado', weight='bold'); y = 2.55; arr(a, .3, y, 1.44, y, 'm(t)'); mul(a, 1.7, y); arr(a, 1.96, y, 3.7, y, 'DSB-SC' if E else 'DBL-PS'); box(a, 4.6, y, 'Sharp band-pass filter' if E else 'Filtro pasa banda abrupto', 1.8, .62, fs=11); arr(a, 5.5, y, 7, y, 'SSB' if E else 'BLU'); arr(a, 1.7, 1.95, 1.7, y-.26, None); a.text(1.85, 2.0, 'cos(2πfct)', fontsize=11.5)
    a.text(.2, 1.6, 'Phase method' if E else 'Método de fase', weight='bold'); arr(a, .3, .95, 1.2, .95, 'm(t)'); a.plot([1.2, 1.2], [.4, 1.35], color=INK, lw=1.5); arr(a, 1.2, 1.35, 4.34, 1.35); mul(a, 4.6, 1.35, .22); arr(a, 1.2, .4, 2, .4); box(a, 2.5, .4, '−90°', 1, .5); arr(a, 3, .4, 4.38, .4, 'm̂(t)'); mul(a, 4.6, .4, .22)
    a.text(4.95, 1.6, 'cos(2πfct)', fontsize=11.5); a.text(4.95, .1, 'sin(2πfct)' if E else 'sen(2πfct)', fontsize=11.5); a.plot([4.82, 6.6], [1.35, 1.35], color=INK, lw=1.5); a.plot([4.82, 6.6], [.4, .4], color=INK, lw=1.5); arr(a, 6.6, 1.35, 6.6, 1.13); arr(a, 6.6, .4, 6.6, .65); mul(a, 6.6, .89, .24, '±'); arr(a, 6.84, .89, 8.3, .89, 'SSB' if E else 'BLU'); a.text(8.4, .89, '− → USB\n+ → LSB' if E else '− → BLS\n+ → BLI', va='center', fontsize=11.5); return f
# ---------- chapter 5
@fig
def envdet(L):
    E = L == 'en'; f, a = canvas(9, 2.3); g = .35; y = 1.65
    def ln(*p): a.plot([q[0] for q in p], [q[1] for q in p], color=INK, lw=1.5)
    ln((1, y), (2, y)); a.add_patch(Polygon([(2, y+.2), (2, y-.2), (2.34, y)], fc=INK)); ln((2.34, y-.2), (2.34, y+.2)); ln((2.34, y), (7.6, y)); ln((1, g), (7.6, g)); a.text(2.17, y+.32, 'D', ha='center')
    ln((4, y), (4, 1.06)); ln((3.78, 1.06), (4.22, 1.06)); ln((3.78, .94), (4.22, .94)); ln((4, .94), (4, g)); a.text(3.55, 1, 'C', va='center')
    ln((5.6, y), (5.6, 1.3)); a.add_patch(Rectangle((5.47, .7), .26, .6, fc=PA, ec=INK, lw=1.5)); ln((5.6, .7), (5.6, g)); a.text(5.25, 1, 'R', va='center'); a.text(.85, 1, 'AM', color=B, ha='center', va='center'); a.text(7.8, 1, 'envelope' if E else 'envolvente', color=O, va='center'); return f
def rcdet(e, fc, tau):
    v = np.maximum(e*np.cos(2*np.pi*fc*t), 0); o = np.zeros_like(v); k = math.exp(-(t[1]-t[0])/tau)
    for i in range(1, len(v)): o[i] = max(v[i], o[i-1]*k)
    return o
@fig
def rc_choice(L):
    E = L == 'en'; f, ax = new(10, 2.8, 1, 3); e = 1+.7*np.cos(4*np.pi*t)
    for a, tau, s in zip(ax, (.008, .05, .5), (('RC too small: ripple', 'RC correct', 'RC too large: diagonal clipping') if E else ('RC chico: ripple', 'RC correcto', 'RC grande: corte diagonal'))):
        a.plot(t, np.maximum(e*np.cos(2*np.pi*70*t), 0), color=LG, lw=.9); a.plot(t, rcdet(e, 70, tau), color=O if tau == .05 else RED, lw=1.8); quiet(a); a.set_ylim(0, 2); a.set_title(s, fontsize=13)
    return f
@fig
def superhet(L):
    E = L == 'en'; f, a = canvas(11, 2.7); y = 1.7; ant(a, .45, y); a.plot([.45, .7], [y, y], color=INK, lw=1.5)
    N = ['RF filter\n+ amp' if E else 'Filtro +\nampli RF', None, 'IF filter\n455 kHz' if E else 'Filtro FI\n455 kHz', 'IF amp' if E else 'Ampli FI', 'Envelope\ndetector' if E else 'Detector\nenvolvente', 'Audio\namp' if E else 'Ampli\naudio']; X = [1.35, 2.75, 4.15, 5.75, 7.4, 9.05]
    for x, n in zip(X, N): box(a, x, y, n, 1.2, .8) if n else mul(a, x, y)
    arr(a, 1.95, y, 2.49, y, 'fo'); arr(a, 3.01, y, 3.55, y); arr(a, 4.75, y, 5.15, y); arr(a, 6.35, y, 6.8, y); arr(a, 8, y, 8.45, y); arr(a, 9.65, y, 10.1, y); a.add_patch(Polygon([(10.1, y-.14), (10.1, y+.14), (10.28, y+.14), (10.5, y+.36), (10.5, y-.36), (10.28, y-.14)], fc=INK))
    box(a, 2.75, .45, 'Local osc.' if E else 'Osc. local', 1.3, .5); arr(a, 2.75, .7, 2.75, y-.26); a.text(2.9, 1.05, 'fosc = fo + FI' if not E else 'fosc = fo + IF', fontsize=12); a.plot([1.35, 1.35], [y-.4, .45], color=O, ls='--', lw=1.4); a.plot([1.35, 2.1], [.45, .45], color=O, ls='--', lw=1.4); a.text(1.1, .16, 'tuning knob' if E else 'sintonía', color=O, ha='center'); a.plot([7.4, 7.4], [y-.4, .45], color=T, lw=1.4); arr(a, 7.4, .45, 5.75, .45, c=T); arr(a, 5.75, .45, 5.75, y-.4, c=T); a.text(6.6, .22, 'AGC' if E else 'CAG', color=T, ha='center'); return f
@fig
def image_f(L):
    E = L == 'en'; f, a = new(9, 2.7); I = 'IF' if E else 'FI'
    for x, h, c, s in ((455, .7, T, I+'\n455'), (1000, 1, B, 'fo\n1000'), (1455, .8, INK, 'fosc\n1455'), (1910, .9, RED, ('image\n1910' if E else 'imagen\n1910'))): a.annotate('', (x, h), (x, 0), arrowprops=dict(arrowstyle='-|>', color=c, lw=2.6, shrinkA=0, shrinkB=0)); a.text(x, h+.04, s, ha='center', va='bottom')
    for u, v in ((1000, 1455), (1455, 1910)): a.annotate('', (u, .4), (v, .4), arrowprops=dict(arrowstyle='<|-|>', color=GR)); a.text((u+v)/2, .44, I, ha='center', color=GR)
    x = np.linspace(700, 1300, 200); a.fill_between(x, 1.12*np.exp(-((x-1000)/120)**2), color=B, alpha=.12); a.text(800, .62, 'RF filter' if E else 'filtro RF', color=B, ha='center'); a.set_ylim(0, 1.45); a.set_xlim(300, 2100); a.set_yticks([]); a.set_xlabel('kHz'); a.spines['left'].set_visible(False); return f
@fig
def tx_am(L):
    E = L == 'en'; f, a = canvas(10, 3.3)
    a.text(.2, 3.05, 'Low level: modulate first, amplify later (linear, class B)' if E else 'Bajo nivel: primero modulo, después amplifico (lineal, clase B)', weight='bold'); y = 2.3
    box(a, 1.2, y, 'Oscillator fc' if E else 'Oscilador fc', 1.6, .55); arr(a, 2, y, 3, y); box(a, 3.8, y, 'Modulator' if E else 'Modulador', 1.6, .55, c=O, fc='#fff1e8'); arr(a, 4.6, y, 5.6, y); box(a, 6.6, y, 'Linear amplifier' if E else 'Amplificador lineal', 2, .55); arr(a, 7.6, y, 8.6, y); ant(a, 8.6, y); a.text(4.1, 1.72, 'audio', color=GR); arr(a, 3.8, 1.65, 3.8, y-.28)
    a.text(.2, 1.35, 'High level: modulate the last stage (class C, high efficiency)' if E else 'Alto nivel: modulo la última etapa (clase C, alto rendimiento)', weight='bold'); y = .75
    box(a, 1.2, y, 'Oscillator fc' if E else 'Oscilador fc', 1.6, .55); arr(a, 2, y, 3, y); box(a, 3.8, y, 'Driver' if E else 'Excitador', 1.6, .55); arr(a, 4.6, y, 5.6, y); box(a, 6.6, y, 'Class C + modulator' if E else 'Clase C + modulador', 2, .55, c=O, fc='#fff1e8'); arr(a, 7.6, y, 8.6, y); ant(a, 8.6, y); a.text(6.9, .12, 'power audio' if E else 'audio de potencia', color=GR); arr(a, 6.6, .08, 6.6, y-.28); return f
# ---------- chapter 6
@fig
def fm_pm(L):
    E = L == 'en'; f, ax = new(9, 4, 3, 1, sharex=True); m = np.sin(4*np.pi*t); fc = 26; b = 5.5
    ax[0].plot(t, m, color=O); ax[1].plot(t, np.cos(2*np.pi*fc*t - b*np.cos(4*np.pi*t)), color=B, lw=1.2); ax[2].plot(t, np.cos(2*np.pi*fc*t + b*m), color=T, lw=1.2)
    for a, s in zip(ax, (('Message', 'FM: frequency follows m(t)', 'PM: phase follows m(t)') if E else ('Mensaje', 'FM: la frecuencia sigue a m(t)', 'PM: la fase sigue a m(t)'))): quiet(a); a.set_title(s, fontsize=13); a.spines['left'].set_visible(False)
    ax[2].set_xlabel('time' if E else 'tiempo'); return f
@fig
def bessel(L):
    E = L == 'en'; f, a = new(9, 3.3); b = np.linspace(0, 8, 400)
    for n, c in zip(range(4), (B, O, T, RED)): a.plot(b, jv(n, b), color=c)
    for n, x, y in ((0, .55, 1.0), (1, 1.95, .62), (2, 3.15, .52), (3, 4.3, .46)): a.text(x, y, f'$J_{n}$', fontsize=15)
    a.axhline(0, color=GR, lw=.8); a.plot([2.405, 5.52], [0, 0], 'o', color=INK); a.text(2.5, .06, dec('$J_0 = 0$  →  β = 2.405', L), bbox=dict(fc='white', ec='none', pad=1, alpha=.8)); a.set_xlabel('β'); a.set_ylabel('$J_n(β)$'); a.yaxis.set_major_formatter(lambda v, _: dec(f'{v:g}', L)); a.set_ylim(-.45, 1.1); return f
@fig
def fm_spec(L):
    f, ax = new(10, 2.8, 1, 3, sharey=True)
    for a, b in zip(ax, (.5, 2, 5)):
        N = math.ceil(b)+3
        for n in range(-N, N+1): v = abs(jv(abs(n), b)); a.plot([n, n], [0, v], color=B if n == 0 else T, lw=3.4)
        a.axvspan(-(b+1), b+1, color=O, alpha=.1, lw=0); a.set_title(dec(f'β = {b}', L) + f'   BT = {dec(round(2*(b+1), 1), L)} fm'.replace('.0 ', ' ').replace(',0 ', ' ')); a.set_xticks([0]); a.set_xticklabels(['fc']); a.set_xlim(-9, 9); a.set_ylim(0, 1); a.set_yticks([0, .5, 1]); a.set_yticklabels([dec(x, L) for x in (0, .5, 1)])
    ax[0].set_ylabel('$|J_n(β)|$'); return f
@fig
def pll(L):
    E = L == 'en'; f, a = canvas(9, 2.3); y = 1.6; arr(a, .4, y, 1.6, y, 'FM'); box(a, 2.35, y, 'Phase\ndetector' if E else 'Detector\nde fase', 1.5, .8); arr(a, 3.1, y, 4, y); box(a, 4.8, y, 'Low-pass\nfilter' if E else 'Filtro\npasa bajos', 1.6, .8); arr(a, 5.6, y, 8, y, 'audio', up=.2); a.plot([6.6, 6.6], [y, .4], color=INK, lw=1.5); arr(a, 6.6, .4, 5.6, .4); box(a, 4.8, .4, 'VCO', 1.6, .55); a.plot([4, 2.35], [.4, .4], color=INK, lw=1.5); arr(a, 2.35, .4, 2.35, y-.4); return f
@fig
def stereo(L):
    E = L == 'en'; f, a = new(9, 2.7); a.add_patch(Rectangle((.03, 0), 15, .8, fc=B, alpha=.8)); a.annotate('', (19, .6), (19, 0), arrowprops=dict(arrowstyle='-|>', color=O, lw=2.6, shrinkA=0, shrinkB=0)); a.add_patch(Rectangle((23, 0), 30, .5, fc=T, alpha=.8)); a.add_patch(Rectangle((54.6, 0), 4.8, .25, fc=GR))
    for x, y, s in ((7.5, .85, 'L+R (mono)' if E else 'I+D (mono)'), (19, .65, 'pilot\n19 kHz' if E else 'piloto\n19 kHz'), (40, .55, 'L−R in DSB-SC (38 kHz)' if E else 'I−D en DBL-PS (38 kHz)'), (57, .3, 'RDS')): a.text(x, y, s, ha='center', va='bottom')
    a.set_xlim(0, 65); a.set_ylim(0, 1.15); a.set_xticks([0, 15, 19, 23, 38, 53, 57]); a.set_yticks([]); a.set_xlabel('kHz'); a.spines['left'].set_visible(False); return f
# ---------- chapter 7
def pat(th, l):
    with np.errstate(all='ignore'): v = (np.cos(np.pi*l*np.cos(th))-np.cos(np.pi*l))/np.sin(th)
    v = np.nan_to_num(np.abs(v), nan=0, posinf=0); return v/v.max()
@fig
def dipole(L):
    E = L == 'en'; f = plt.figure(figsize=(10, 3.5)); a = f.add_axes([.02, .05, .3, .9]); a.set_xlim(0, 3); a.set_ylim(0, 3.5); a.axis('off')
    a.plot([1.2, 1.2], [.3, 1.6], color=INK, lw=4); a.plot([1.2, 1.2], [1.8, 3.1], color=INK, lw=4); y = np.linspace(.3, 3.1, 100); a.plot(1.2+.8*np.sin(np.pi*(y-.3)/2.8), y, color=O); a.text(2.05, 1.65, 'current' if E else 'corriente', color=O); a.annotate('', (.8, .3), (.8, 3.1), arrowprops=dict(arrowstyle='<|-|>', color=GR)); a.text(.7, 1.7, 'λ/2', ha='right', fontsize=16)
    th = np.linspace(.001, 2*np.pi, 720)
    for i, (y, s) in enumerate(((pat(th, .5), 'Side view: a figure 8' if E else 'De costado: un ocho'), (np.ones_like(th), 'From above: a circle' if E else 'Desde arriba: un círculo'))):
        p = f.add_axes([.35+.32*i, .06, .28, .8], projection='polar'); p.set_theta_zero_location('N'); p.plot(th, y, color=B); p.fill(th, y, color=B, alpha=.12); p.set_xticklabels([]); p.set_yticklabels([]); p.grid(color=LG); p.spines['polar'].set_color(LG); p.set_title(s, loc='center', fontsize=13)
        if i == 0: p.plot([0, 0], [0, .42], color=INK, lw=3); p.plot([np.pi]*2, [0, .42], color=INK, lw=3)
        else: p.plot([0], [0], 'o', color=INK)
    return f
@fig
def antennas(L):
    E = L == 'en'; f, a = canvas(10, 2.7); N = ['Monopole λ/4', 'Dipole λ/2', 'Yagi', 'Dish', 'Patch'] if E else ['Monopolo λ/4', 'Dipolo λ/2', 'Yagi', 'Parabólica', 'Parche']; G = ['5.2 dBi', '2.15 dBi', '7–15 dBi', '30–45 dBi', '6–9 dBi']; W = ['car, handy', 'FM, TV', 'TV aerial', 'satellite', 'phone, GPS'] if E else ['auto, handy', 'FM, TV', 'TV de aire', 'satélite', 'celular, GPS']
    for i in range(5): a.text(1+2*i, .62, N[i], ha='center', weight='bold'); a.text(1+2*i, .36, dec(G[i], L), ha='center', color=O); a.text(1+2*i, .1, W[i], ha='center', color=GR, fontsize=12)
    P = lambda *p, lw=3, c=INK: a.plot([q[0] for q in p], [q[1] for q in p], color=c, lw=lw, solid_capstyle='round')
    P((1, 1.15), (1, 2.4)); P((.4, 1.1), (1.6, 1.1), c=GR, lw=2); P((3, 1.1), (3, 1.72)); P((3, 1.82), (3, 2.45)); P((4.1, 1.75), (5.9, 1.75), lw=1.6, c=GR)
    for k, h in enumerate((.72, .62, .54, .5, .46)): P((4.2+.4*k, 1.75-h), (4.2+.4*k, 1.75+h), c=O if k == 1 else INK)
    y = np.linspace(-.62, .62, 50); a.plot(6.7+.9*y**2, 1.78+y, color=INK, lw=3); P((6.7, 1.78), (7.35, 1.78), lw=1.4, c=GR); a.plot([7.35], [1.78], 'o', color=O, ms=8); P((6.75, 1.78), (6.6, 1.1), lw=2, c=GR)
    a.add_patch(Rectangle((8.35, 1.2), 1.3, 1.1, fc='#dff5ef', ec=T, lw=1.5)); a.add_patch(Rectangle((8.62, 1.4), .76, .7, fc='#e9b949', ec=INK, lw=1.2)); return f
# ---------- chapter 8
@fig
def sampling(L):
    E = L == 'en'; f, ax = new(10, 2.9, 1, 2, sharey=True); x = np.linspace(0, 1, 1200)
    for a, fs, s in zip(ax, (10, 5), (('fs = 10 kHz, f = 3 kHz: correct', 'fs = 4 kHz, f = 3 kHz: a false 1 kHz tone') if E else ('fs = 10 kHz, f = 3 kHz: correcto', 'fs = 4 kHz, f = 3 kHz: aparece un falso 1 kHz'))):
        fs = 10 if fs == 10 else 4; n = np.arange(0, 2.001, 1/fs); X = x*2; a.plot(X, np.sin(2*np.pi*3*X), color=B if fs == 10 else LG, lw=1.6)
        if fs == 4: a.plot(X, -np.sin(2*np.pi*1*X), color=RED)
        a.plot(n, np.sin(2*np.pi*3*n), 'o', color=O, ms=7); a.set_title(s, fontsize=13); a.set_xlabel('ms'); a.set_yticks([]); a.set_xticks([0, .5, 1, 1.5, 2]); a.set_xticklabels([dec(x, L) for x in ('0', '0.5', '1', '1.5', '2')])
    return f
@fig
def quant(L):
    E = L == 'en'; f, a = new(9, 3.3); x = np.linspace(0, 1, 800); s = 3.6*np.sin(2*np.pi*x); a.plot(x, s, color=B); n = np.arange(0, 1.001, 1/12); q = np.clip(np.floor(3.6*np.sin(2*np.pi*n)+1e-9), -4, 3)
    a.step(np.append(n, 1+1/12), np.append(q+.5, q[-1]+.5), where='post', color=O, lw=1.8); a.plot(n, 3.6*np.sin(2*np.pi*n), 'o', color=INK, ms=5)
    for i, k in enumerate(q[:12]): a.text(n[i]+1/24, 4.35, format(int(k)+4, '03b'), ha='center', fontsize=12.5, color=O)
    a.set_yticks(np.arange(-4, 5)); a.set_yticklabels([]); a.grid(axis='y', color=LG); a.set_ylim(-4.3, 5); a.set_xlim(0, 1.02); a.set_xticks([]); a.set_ylabel('8 levels' if E else '8 niveles'); a.set_xlabel('each sample → 3 bits' if E else 'cada muestra → 3 bits'); return f
@fig
def pcm(L):
    E = L == 'en'; f, a = canvas(11, 1.7); y = .9; N = ['Anti-alias\nfilter', 'Sampler\nfs', 'Quantizer\nM levels', 'Encoder\nn bits', 'Line /\nmodulator'] if E else ['Filtro\nantialias', 'Muestreador\nfs', 'Cuantizador\nM niveles', 'Codificador\nn bits', 'Línea /\nmodulador']; X = [1.7, 3.8, 5.9, 8, 10.1]; arr(a, .15, y, 1, y, 'audio')
    for i, (x, n) in enumerate(zip(X, N)):
        box(a, x, y, n, 1.4, .85)
        if i < 4: arr(a, x+.7, y, X[i+1]-.7, y)
    for x, s in ((4.85, 'PAM'), (6.95, 'PAM M'), (9.05, 'R = n·fs')): a.text(x, y+.55, s, ha='center', fontsize=12, color=O)
    return f
@fig
def tdm(L):
    E = L == 'en'; f, a = canvas(10, 2.6); C = [B, O, T, '#7a5af5']
    for i in range(4): a.add_patch(Rectangle((.3, 2.05-.55*i), 1.1, .4, fc=C[i])); a.text(.85, 2.25-.55*i, ('Voice ' if E else 'Voz ')+str(i+1), ha='center', va='center', color='white', weight='bold'); a.plot([1.4, 2.1], [2.25-.55*i, 2.25-.55*i], color=GR); a.plot([2.1], [2.25-.55*i], 'o', color=INK, ms=6)
    a.annotate('', (2.15, 2.2), (3.1, 1.43), arrowprops=dict(arrowstyle='-|>', color=INK, lw=2.4)); a.plot([3.1, 3.7], [1.43, 1.43], color=INK, lw=1.8); a.text(2.75, .5, 'commutator' if E else 'llave rotativa', ha='center', color=GR)
    for k in range(9):
        j = k % 5; c = INK if j == 0 else C[j-1]; a.add_patch(Rectangle((3.75+.66*k, 1.18), .62, .5, fc=c)); a.text(4.06+.66*k, 1.43, 'S' if j == 0 else str(j), ha='center', va='center', color='white', weight='bold')
    a.annotate('', (3.75, 1.88), (7.01, 1.88), arrowprops=dict(arrowstyle='<|-|>', color=GR)); a.text(5.4, 1.98, '1 frame = 1/fs = 125 µs' if E else '1 trama = 1/fs = 125 µs', ha='center'); a.text(3.75, .85, 'S = synchronism' if E else 'S = sincronismo', color=GR); return f
@fig
def linecodes(L):
    E = L == 'en'; b = [1, 0, 1, 1, 0, 0, 1]; f, ax = new(9, 4, 4, 1, sharex=True); N = ['Unipolar NRZ', 'Polar NRZ', 'Bipolar (AMI) RZ', 'Manchester']
    for j, a in enumerate(ax):
        X, Y, s = [], [], 1
        for i, k in enumerate(b):
            if j == 0: v = (k, k)
            elif j == 1: v = (2*k-1,)*2
            elif j == 2:
                v = (s, 0) if k else (0, 0); s = -s if k else s
            else: v = (1, -1) if k else (-1, 1)
            X += [i, i+.5, i+.5, i+1]; Y += [v[0], v[0], v[1], v[1]]
            if j == 0: a.text(i+.5, 1.45, str(k), ha='center', weight='bold', fontsize=14)
        a.plot(X, Y, color=[B, O, T, RED][j]); a.axhline(0, color=LG, lw=1, zorder=0); a.set_ylim(-1.25, 1.3); a.set_yticks([]); a.set_ylabel(N[j], rotation=0, ha='right', va='center'); a.spines['left'].set_visible(False); a.set_xticks(range(8)); a.set_xticklabels([]); a.grid(axis='x', color=LG)
    return f
# ---------- chapter 9
BITS = [1, 0, 1, 1, 0, 0, 1]
def wave(kind, bits=BITS, nc=3):
    x = np.linspace(0, len(bits), 700*len(bits), endpoint=False); i = x.astype(int); b = np.array(bits)[i]
    if kind == 'ook': return x, b*np.cos(2*np.pi*nc*x)
    if kind == 'bpsk': return x, (2*b-1)*np.cos(2*np.pi*nc*x)
    if kind == 'fsk': return x, np.cos(2*np.pi*np.cumsum(nc-1+2*b)*(x[1]-x[0]))
    if kind == 'msk': return x, np.cos(2*np.pi*np.cumsum(1.5+(2*b-1)*.25)*(x[1]-x[0]))
@fig
def binmod(L):
    f, ax = new(9, 4.6, 4, 1, sharex=True); x = np.linspace(0, 7, 4900, endpoint=False); ax[0].plot(x, np.array(BITS)[x.astype(int)], color=INK)
    for i, k in enumerate(BITS): ax[0].text(i+.5, 1.2, str(k), ha='center', weight='bold', fontsize=14)
    for a, k, c in zip(ax[1:], ('ook', 'bpsk', 'fsk'), (B, O, T)): a.plot(*wave(k), color=c, lw=1.4)
    for a, n in zip(ax, ('Bits', 'OOK', 'BPSK', 'FSK')): a.set_yticks([]); a.set_ylabel(n, rotation=0, ha='right', va='center', fontsize=14); a.spines['left'].set_visible(False); a.set_xticks(range(8)); a.set_xticklabels([]); a.grid(axis='x', color=LG)
    return f
@fig
def binspec(L):
    E = L == 'en'; f, ax = new(10, 2.9, 1, 3, sharey=True); x = np.linspace(-4, 4, 1600)
    for a, s in zip(ax, ('OOK', 'BPSK', 'FSK')):
        y = np.sinc(x)**2 if s != 'FSK' else np.maximum(np.sinc(x-1.5)**2, np.sinc(x+1.5)**2); a.plot(x, y, color=B); a.fill_between(x, y, color=B, alpha=.12); a.set_ylim(0, 1.45); a.set_yticks([]); a.spines['left'].set_visible(False); a.set_title(s)
        if s == 'OOK': a.annotate('', (0, 1.25), (0, 0), arrowprops=dict(arrowstyle='-|>', color=O, lw=2.6, shrinkA=0, shrinkB=0)); a.text(.2, 1.2, 'carrier' if E else 'portadora', color=O)
        if s == 'FSK': a.set_xticks([-2.5, -1.5, 1.5, 2.5]); a.set_xticklabels(['', 'f₁', 'f₂', '']); a.annotate('', (-2.5, 1.12), (2.5, 1.12), arrowprops=dict(arrowstyle='<|-|>', color=INK)); a.text(0, 1.17, '2ΔF + 2R', ha='center')
        else: a.set_xticks([-1, 0, 1]); a.set_xticklabels(['fc−R', 'fc', 'fc+R'])
    return f
@fig
def bdet(L):
    E = L == 'en'; f, a = canvas(10, 3.1); a.set_ylim(-.12, 2.98)
    a.text(.2, 2.85, 'Coherent (BPSK, OOK, FSK): needs the carrier' if E else 'Coherente (BPSK, OOK, FSK): necesita la portadora', weight='bold'); y = 2.2; arr(a, .2, y, 1.34, y, 's(t)'); mul(a, 1.6, y); arr(a, 1.86, y, 2.8, y); box(a, 3.7, y, 'Integrate Tb' if E else 'Integra Tb', 1.8, .55); arr(a, 4.6, y, 5.6, y); box(a, 6.5, y, 'Threshold' if E else 'Umbral', 1.8, .55); arr(a, 7.4, y, 8.6, y, 'bits'); arr(a, 1.6, 1.6, 1.6, y-.26); a.text(1.75, 1.63, 'carrier' if E else 'portadora', color=GR)
    a.text(.2, 1.25, 'DPSK: compares with the previous bit, no carrier needed' if E else 'DPSK: compara con el bit anterior, sin portadora', weight='bold'); y = .6; arr(a, .2, y, 2.94, y, None); a.plot([.9, .9], [y, .12], color=INK, lw=1.5); arr(a, .9, .12, 1.3, .12); box(a, 2, .12+.0, 'Delay Tb' if E else 'Retardo Tb', 1.4, .36, fs=11.5); a.plot([2.7, 3.2], [.12, .12], color=INK, lw=1.5); arr(a, 3.2, .12, 3.2, y-.26); mul(a, 3.2, y); arr(a, 3.46, y, 4.4, y); box(a, 5.3, y, 'Integrate Tb' if E else 'Integra Tb', 1.8, .55); arr(a, 6.2, y, 7, y); box(a, 7.8, y, 'Threshold' if E else 'Umbral', 1.6, .55); arr(a, 8.6, y, 9.6, y, 'bits'); return f
@fig
def msk(L):
    E = L == 'en'; f, ax = new(9, 3.6, 2, 1, sharex=True); ax[0].plot(*wave('msk'), color=B, lw=1.4); p = np.cumsum([0]+[90*(2*b-1) for b in BITS]); ax[1].plot(range(8), p, color=O, marker='o'); ax[1].set_yticks([-90, 0, 90, 180]); ax[1].grid(color=LG); ax[1].set_ylabel('phase [°]' if E else 'fase [°]'); ax[0].set_yticks([]); ax[0].spines['left'].set_visible(False)
    for i, k in enumerate(BITS): ax[0].text(i+.5, 1.12, str(k), ha='center', weight='bold')
    ax[0].set_title('MSK: no jumps, ±90° per bit' if E else 'MSK: sin saltos, ±90° por bit', pad=16); ax[1].set_xticks(range(8)); ax[1].set_xticklabels([f'{i}Tb' if i else '0' for i in range(8)]); return f
# ---------- chapter 10
GRAY = {-3: '00', -1: '01', 1: '11', 3: '10'}
def constel(a, kind, lab=True):
    a.axhline(0, color=LG, lw=1.2); a.axvline(0, color=LG, lw=1.2)
    if 'QAM' in kind:
        M = int(kind.split('-')[0]); k = int(math.sqrt(M)); v = [2*i-k+1 for i in range(k)]; r = k-1
        for x in v:
            for y in v:
                a.plot(x/r, y/r, 'o', color=B, ms=8 if k < 6 else 5)
                if lab and k == 4: a.text(x/r, y/r+.09, GRAY[x]+GRAY[y], ha='center', fontsize=10)
    else:
        M = {'BPSK': 2, 'QPSK': 4, '8-PSK': 8}[kind]; th = np.arange(M)*2*np.pi/M + (np.pi/4 if M == 4 else 0); a.add_patch(Circle((0, 0), 1, fill=False, ec=LG, lw=1.2)); a.plot(np.cos(th), np.sin(th), 'o', color=B, ms=9)
        if lab:
            G = {2: ['1', '0'], 4: ['11', '01', '00', '10'], 8: ['000', '001', '011', '010', '110', '111', '101', '100']}[M]
            for q, g in zip(th, G): a.text(1.24*np.cos(q), 1.24*np.sin(q), g, ha='center', va='center')
    a.set_xlim(-1.45, 1.45); a.set_ylim(-1.45, 1.45); a.set_aspect('equal'); a.axis('off'); a.set_title(kind, loc='center')
@fig
def constellations(L):
    f, ax = new(11, 2.9, 1, 4); [constel(a, k) for a, k in zip(ax, ('BPSK', 'QPSK', '8-PSK', '16-QAM'))]; return f
@fig
def qpsk_mod(L):
    E = L == 'en'; f, a = canvas(10, 2.7); y1, y2 = 2.1, .6; arr(a, .2, 1.35, 1, 1.35, 'bits R'); box(a, 1.75, 1.35, 'Serial to\nparallel' if E else 'Serie a\nparalelo', 1.5, .8); a.plot([2.5, 2.9], [1.35, 1.35], color=INK, lw=1.5); a.plot([2.9, 2.9], [y2, y1], color=INK, lw=1.5); arr(a, 2.9, y1, 5.04, y1, 'I  (R/2)', up=.2); arr(a, 2.9, y2, 5.04, y2, 'Q  (R/2)', up=.2); mul(a, 5.3, y1); mul(a, 5.3, y2); box(a, 5.3, 1.35, 'fc   ·   90°', 1.5, .5); arr(a, 5.3, 1.6, 5.3, y1-.26); arr(a, 5.3, 1.1, 5.3, y2+.26); a.plot([5.56, 7.4], [y1, y1], color=INK, lw=1.5); a.plot([5.56, 7.4], [y2, y2], color=INK, lw=1.5); arr(a, 7.4, y1, 7.4, 1.61); arr(a, 7.4, y2, 7.4, 1.09); mul(a, 7.4, 1.35, s='+'); arr(a, 7.66, 1.35, 9.2, 1.35, 'QPSK / QAM'); return f
@fig
def rcos(L):
    E = L == 'en'; f, a = new(9, 3); x = np.linspace(0, 1.15, 600)
    for r, c in ((.001, GR), (.35, B), (1, O)):
        f0 = .5; y = np.where(x < f0*(1-r), 1, np.where(x > f0*(1+r), 0, .5*(1+np.cos(np.pi*(x-f0*(1-r))/(2*f0*r))))); a.plot(x, y, color=c); a.plot(-x, y, color=c)
    a.text(.05, 1.05, dec('r = 0 (ideal)', L), color=GR); a.text(.56, .55, dec('r = 0.35', L), color=B); a.text(.82, .2, 'r = 1', color=O); a.set_xticks([-1, -.5, 0, .5, 1]); a.set_xticklabels(['fc−D', 'fc−D/2', 'fc', 'fc+D/2', 'fc+D']); a.set_yticks([]); a.set_ylim(0, 1.2); a.spines['left'].set_visible(False); a.set_title('Raised cosine: BT = (1 + r)·D' if E else 'Coseno realzado: BT = (1 + r)·D'); return f
@fig
def shannon(L):
    E = L == 'en'; f, a = new(9, 3.4); s = np.linspace(-5, 32, 200); a.plot(s, np.log2(1+10**(s/10)), color=INK); a.fill_between(s, np.log2(1+10**(s/10)), 11, color=RED, alpha=.07); a.text(-3.5, 8.4, 'impossible zone' if E else 'zona imposible', color=RED, fontsize=14)
    for x, y, n in ((9.6, 1, 'BPSK'), (12.6, 2, 'QPSK'), (17.7, 3, '8-PSK'), (19.5, 4, '16-QAM'), (25.6, 6, '64-QAM')): a.plot(x, y, 'o', color=B, ms=8); a.text(x+.7, y-.25, n, va='top')
    a.set_xlabel('S/N [dB]'); a.set_ylabel('bit/s/Hz'); a.set_ylim(0, 10); a.set_xlim(-5, 32); a.set_title('Shannon limit and practical systems (Pe ≈ 10⁻⁵)' if E else 'Límite de Shannon y sistemas reales (Pe ≈ 10⁻⁵)'); return f
@fig
def ofdm(L):
    E = L == 'en'; f, a = new(9, 2.8); x = np.linspace(-1.8, 8.8, 2200); C = plt.cm.viridis(np.linspace(.1, .85, 8))
    for k in range(8): a.plot(x, np.sinc(x-k), color=C[k], lw=1.6); a.plot([k], [1], 'o', color=C[k], ms=5)
    a.axhline(0, color=GR, lw=.8); a.set_yticks([]); a.set_xticks(range(8)); a.set_xticklabels([f'f{i}' for i in range(8)]); a.spines['left'].set_visible(False); a.set_title('OFDM: at each peak, the others are zero' if E else 'OFDM: en cada pico, las demás valen cero'); return f
@fig
def spread(L):
    E = L == 'en'; f, (a, b) = new(10, 2.9, 1, 2); x = np.linspace(-10, 10, 800); a.plot(x, np.exp(-(x/.9)**2), color=B); a.fill_between(x, np.exp(-(x/.9)**2), color=B, alpha=.15); y = .14*np.sinc(x/9)**2; a.plot(x, y, color=O); a.fill_between(x, y, color=O, alpha=.25); a.axhline(.2, color=GR, ls='--', lw=1.2); a.text(-9.6, .23, 'noise' if E else 'ruido', color=GR); a.text(1.1, .8, 'before' if E else 'antes', color=B); a.text(4.6, .05+.2, 'spread' if E else 'ensanchada', color=O); quiet(a, 'frequency' if E else 'frecuencia'); a.set_ylim(0, 1.1); a.set_title('Direct sequence' if E else 'Secuencia directa')
    h = [3, 6, 1, 4, 7, 2, 5, 0]; [b.add_patch(Rectangle((i, k), 1, 1, fc=T)) for i, k in enumerate(h)]; b.set_xlim(0, 8); b.set_ylim(0, 8); b.set_xticks(range(9)); b.set_yticks(range(9)); b.set_xticklabels([]); b.set_yticklabels([]); b.grid(color=LG); b.set_xlabel('time' if E else 'tiempo'); b.set_ylabel('channel' if E else 'canal'); b.set_title('Frequency hopping' if E else 'Saltos de frecuencia'); return f
# ---------- used by exercises
def chainbox(L, N, w=1.5, inp='', out=''):
    n = len(N); g = .55; W = 1+n*w+(n-1)*g+1; f, a = canvas(W, 1.4); y = .65; arr(a, .15, y, 1, y, inp)
    for i, s in enumerate(N):
        x = 1+w/2+i*(w+g); box(a, x, y, s, w, .8); arr(a, x+w/2, y, x+w/2+(g if i < n-1 else .85), y, out if i == n-1 else None)
    return f
def one(L, kind): f, a = new(3.6, 3.4); constel(a, kind); return f
def out(name, fn, L, d):
    f = fn(L); f.savefig(os.path.join(d, f'{name}_{L}.svg'), transparent=True); f.savefig(os.path.join(d, f'{name}_{L}.png'), dpi=200, facecolor='white'); plt.close(f)
if __name__ == '__main__':
    import sys
    os.makedirs('assets/fig', exist_ok=True)
    for n, fn in REG.items():
        if len(sys.argv) > 1 and n not in sys.argv[1:]: continue
        for L in ('es', 'en'): out(n, fn, L, 'assets/fig')

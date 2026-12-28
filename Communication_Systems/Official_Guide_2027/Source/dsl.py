"""Reads the bilingual content files. 'es || en' gives the two languages; one side only means both."""
import math, re
from mathx import loc
def pick(s, L):
    a = re.split(r'\s*\|\|\s*', s.strip())
    return a[0] if L == 'es' or len(a) == 1 else a[1]
US = {'neighbour': 'neighbor', 'Neighbour': 'Neighbor', 'favourite': 'favorite', 'programme': 'program', 'digitise': 'digitize', 'ecognis': 'ecogniz', 'ormalis': 'ormaliz', 'analogue': 'analog', 'Analogue': 'Analog', 'fibre': 'fiber', 'analyser': 'analyzer', 'ormalised': 'ormalized', 'ecognise': 'ecognize', 'uantis': 'uantiz', 'optimised': 'optimized', 'centred': 'centered', 'centre': 'center', 'colour': 'color', 'grey': 'gray', 'metres': 'meters', 'ynchronis': 'ynchroniz', 'torch': 'flashlight', 'phone aerial': 'antenna', 'behaviour': 'behavior', 'kilometer': 'kilometer'}
def tx(s, L):
    s = pick(s, L)
    if L == 'en':
        for a, b in US.items(): s = s.replace(a, b)
    return loc(s, L)
def num(v, f=None):
    """4 significant digits by default; :0 :1 :2 :3 decimals; :e power of ten; :sN significant digits."""
    if isinstance(v, str): return v
    neg = '−' if v < 0 and f != 'e' else ''
    if f and f.isdigit(): s = f'{abs(v):.{f}f}'
    elif f == 'e':
        e = math.floor(math.log10(abs(v))); m = v / 10 ** e
        ms = f'{m:.3g}'
        if float(ms) >= 10: e += 1; ms = f'{m/10:.3g}'
        return (ms.replace('-', '−') + r'\cdot ' if ms != '1' else '') + f'10^{{{e}}}'.replace('-', '−')
    else:
        d = int(f[1:]) if f and f[0] == 's' else 4
        if v == 0: return '0'
        p = d - 1 - math.floor(math.log10(abs(v)))
        s = f'{abs(round(v, p)):.{max(p, 0)}f}'
        if '.' in s: s = s.rstrip('0').rstrip('.')
    if float(s) == 0: neg = ''
    return neg + s
lg = math.log10
NS = dict(lg=lg, log2=math.log2, pi=math.pi, sqrt=math.sqrt, sin=math.sin, cos=math.cos, tan=math.tan, atan=math.atan, deg=math.degrees, rad=math.radians, exp=math.exp, abs=abs, round=round, ceil=math.ceil, floor=math.floor, min=min, max=max, sum=sum, range=range, len=len, bin=bin, format=format, str=str, int=int, zip=zip, list=list, enumerate=enumerate,
          dbm=lambda p: 10 * lg(p * 1000), w=lambda d: 10 ** (d / 10) / 1000, dB=lambda r: 10 * lg(r), dBv=lambda r: 20 * lg(r), x=lambda d: 10 ** (d / 10), NT=lambda b: -174 + 10 * lg(b))
def fill(s, ns):
    def f(m):
        a = re.fullmatch(r'(.*?)(?::(\d|e|s\d))?', m[1], re.S)
        return num(eval(a[1], ns), a[2])
    return re.sub(r'«(.*?)»', f, s)
def exercises(path, pre=""):
    """# chapter level Title | K source | V code | Q statement | F figure | A answer | S caption :: math"""
    out = []; ns = {}
    for raw in open(path, encoding='utf8'):
        l = raw.rstrip('\n')
        if not l.strip() or l.startswith('%%'): continue
        k, _, b = l.partition(' ')
        if k == '#':
            c, lv, t = b.split(' ', 2); ns = dict(NS); out.append(dict(ch=int(c), lv=lv, t=t, q=[], a=[], s=[], k='N', f=None, fs=None)); continue
        e = out[-1]
        if k == 'V': exec(b, ns); continue
        if k in ('F', 'FS'): e['f' if k == 'F' else 'fs'] = fill(b, ns); continue
        if k == 'K': e['k'] = b.strip(); continue
        b = fill(b, ns)
        if k == 'Q': e['q'].append(b)
        elif k == 'A': e['a'].append(b)
        elif k == 'S':
            c, _, m = b.partition(' :: '); e['s'].append((c, m or None))
        else: raise ValueError(f'{path}: {l[:80]}')
    n = {}
    for e in out: n[e['ch']] = n.get(e['ch'], 0) + 1; e['n'] = f"{pre}{e['ch']}.{n[e['ch']]}"
    return out
def blocks(path):
    """Generic block reader for theory, class plans and slides: list of (key, text)."""
    out = []; ns = dict(NS)
    for raw in open(path, encoding='utf8'):
        l = raw.rstrip('\n')
        if not l.strip() or l.startswith('%%'): continue
        k, _, b = l.partition(' ')
        if k == 'V': exec(b, ns); continue
        out.append((k, fill(b, ns)))
    return out

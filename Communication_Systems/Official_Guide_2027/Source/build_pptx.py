import sys, os, re
from PIL import Image
from pptxlib import Deck, width, tallness, aslist, EMU
from mathx import parse
from dsl import tx, exercises, pick
from theory import chapter, cells
from build_html import WHEN
def W(L, es, en): return es if L == 'es' else en
def load(n):
    out = []; sec = None
    for r in open(f'content/p{n:02d}.txt', encoding='utf8'):
        r = r.rstrip('\n')
        if not r.strip() or r.startswith('%%'): continue
        k, _, b = r.partition(' ')
        if k == '%': sec = b; continue
        if k == '=': kd, _, t = b.partition(' '); out.append(dict(kind=kd, title=t, sec=sec, items=[])); sec = None; continue
        out[-1]['items'].append((k, b))
    return out
def tlines(t, w, size): return max(1, -(-len(re.sub(r'[*$\\{}]', '', t)) * size * .5 / 72 // w))
def th(ps, w, size, after=8): return sum(tlines(p, w, size) * size * 1.22 / 72 + after / 72 for p in ps)
def bullets(s, B, box, size=20):
    x, y, w, h = box
    while th(B, w - .35, size) > h and size > 15: size -= 1
    s.ph('body', 1, B, 'Content', box, size=None if size == 20 else size)
def dial(s, n, y):
    x0, x1 = .95, 12.4; st = (x1 - x0 - .6) / 9
    for i in range(46):
        x = x0 + .3 + i * st / 5; big = i % 5 == 0; s.shape(x - (.012 if big else .006), y + (0 if big else .12), .024 if big else .012, .34 if big else .16, 'bg2' if big else 'accent6', name='Dial')
    for i in range(10): s.text(x0 + .3 + i*st - .4, y + .42, .8, .4, str(i+1), 16, 'bg1' if i+1 == n else 'folHlink' if 0 else 'bg2', i+1 == n, 'Dial number', align='ctr', after=0)
    s.sh.append(s.sh.pop()); x = x0 + .3 + (n-1)*st; k = s.shape(x - .035, y - .22, .07, .62, 'accent2', name='Dial needle'); s.sh[-1] = s.sh[-1].replace('<a:schemeClr val="accent2"/>', '<a:srgbClr val="FF7A2F"/>')
def deck(n, L):
    T = lambda t: tx(t, L); name = chapter(n, L)[0][1]; short = W(L, 'Sistemas de Comunicaciones', 'Communication Systems'); D = Deck(L, f'{n}. {name}', f'{short} 2027 · {W(L, "Capítulo", "Chapter")} {n}: {name}')
    for q in load(n):
        g = lambda k: [T(re.sub(r'(?<=\d)\.(?=\d)', '{.}', b) if k in 'HN' else b) for a, b in q['items'] if a == k]; one = lambda k: (g(k) or [None])[0]; kd = q['kind']; B, M, F, A = g('B'), [b for a, b in q['items'] if a == 'M'], one('F'), one('A'); title = T(q['title'])
        s = D.slide({'cover': 'cover', 'ask': 'ask'}.get(kd, 'content' if B and kd in ('fig', 'gif', 'eq', 'table') else 'title')); s.notes = '\n'.join(g('N')); s.sec = T(q['sec']) if q['sec'] else None
        if kd == 'cover':
            s.ph('ctrTitle', 0, [name], 'Title'); s.ph('subTitle', 1, [title], 'Subtitle'); s.text(.9, .7, 9, .5, f'{W(L, "Capítulo", "Chapter")} {n} · {WHEN[n-1][L == "en"]}', 20, 'bg2', True, 'Chapter')
            s.text(.9, 6.55, 11.5, .5, W(L, 'Nivel: escuela secundaria técnica. Contenido de nivel universitario, adaptado para secundaria.', 'Level: technical secondary school. University-level content, adapted for secondary school.'), 14, 'bg2', name='Level'); dial(s, n, 5.05); continue
        s.ph('title', 0, [title], 'Title')
        if kd == 'fig':
            pth = f'assets/fig/{F}_{L}.png'; r = Image.open(pth); r = r.width / r.height; hb = max(1.2, th(B, 5.7 if (len(B) > 2 or M) else 11.7, 20) if B else 0); ph = min(12.1 / r, 5.2 - (hb + .25 if B or M else 0)); 
            if r < 2.4 and not M: s.pic(pth, .6, 1.55, 7.9, 5.1, title); bullets(s, B, (8.8, 1.75, 3.9, 4.7)); continue
            if M: ph = min(ph, 3.3)
            ph = max(ph, 2.6); s.pic(pth, .6, 1.5, 12.1, ph, title); y = 1.5 + ph + .25
            if M:
                s.shape(.6, y, 6.1, 6.75 - y, 'bg2', 'roundRect', 'Formula panel'); yy = y + .15; av = 6.75 - y - .3; hs = av / len(M)
                for m in M: put(s, .85, yy, 5.6, m, 26, hs); yy += hs
                if B: bullets(s, B, (7, y + .05, 5.7, 6.75 - y))
            elif len(B) > 2: k = -(-len(B)//2); bullets(s, B[:k], (.6, y, 5.8, 6.75-y)); s.text(6.9, y, 5.8, 6.75-y, [], 20) if 0 else None; ps = B[k:]; two(s, ps, (6.9, y, 5.8, 6.75-y), B[:k])
            elif B: bullets(s, B, (.6, y, 12.1, 6.75-y))
        elif kd == 'gif':
            im = Image.open(f'assets/gif/{A}_{L}.gif'); s.pic(f'assets/gif/{A}_{L}.gif', .6, 1.6, 8.3, min(5.1, 8.3*im.height/im.width), title); y = 1.7
            for m in M: _, h = s.eq(9.25, y, 3.5, m, 24); y += h + .2
            bullets(s, B, (9.25, y, 3.5, 6.7 - y))
        elif kd == 'eq':
            hs = [0]*len(M); y = 1.6; H = (2.3 if F or B else 4.8); s.shape(.6, y, 12.1, H, 'bg2', 'roundRect', 'Formula panel'); each = (H - .3) / len(M); yy = y + .15
            z0 = 32 if len(M) < 3 else 26
            while max(tallness(aslist(parse(m, L))) for m in M) * z0 / 72 * 1.12 + .06 > each: z0 -= 1
            for m in M:
                put(s, .95, yy, 11.4, m, z0, each); yy += each
            y += H + .25
            if F: s.pic(f'assets/fig/{F}_{L}.png', 5.6 if B else .6, y, 7.1 if B else 12.1, 6.75-y, title); bullets(s, B, (.6, y, 4.8, 6.75-y)) if B else 0
            elif B: bullets(s, B, (.6, y, 12.1, 6.75-y), 22 if 0 else 20)
        elif kd == 'table':
            R = [cells(T(b)) for a, b in q['items'] if a == 'T']; cw = [max(6, max(len(re.sub(r'[*$]', '', r[j])) if j < len(r) else 0 for r in R)) ** .8 for j in range(len(R[0]))]; av = 5.0 - (th(B, 11.7, 20) + .2 if B else 0); rh = min(.72, av / len(R)); s.table(.6, 1.6, 12.1, R, 18 if len(R) < 8 else 16, cw, rh)
            if B: y = 1.6 + rh * len(R) + .3; bullets(s, B, (.6, y, 12.1, 6.8-y))
        elif kd == 'cards':
            K = [(T(b).split(' :: ') + ['', ''])[:3] for a, b in q['items'] if a == 'C']; n_ = len(K); cols = n_ if n_ <= 3 else 2 if n_ == 4 else 3; rows = -(-n_//cols); cw = (12.1 - .3*(cols-1)) / cols; ch = (5.1 - .3*(rows-1)) / rows; col = ['accent1', 'accent2', 'accent3', 'accent4', 'accent5', 'accent6']
            if F: ch = (2.4 - .3*(rows-1)) / rows; s.pic(f'assets/fig/{F}_{L}.png', .6, 1.5, 12.1, 2.6, title)
            y0 = 4.35 if F else 1.6
            need = max(.45 + (.8 if c else 0) + tlines(a, cw-.5, 22)*.4 + th(b.split(' / '), cw-.5, 20, 6) + .15 for a, b, c in K); ch = min(ch, need)
            for i, (a, b, c) in enumerate(K):
                x = .6 + (i % cols)*(cw+.3); y = y0 + (i//cols)*(ch+.3); s.shape(x, y, cw, ch, 'bg2', 'roundRect', 'Card'); hh = 0
                if c: s.text(x+.25, y+.2, cw-.5, .8, c, 34, col[i % 6], True, 'Card figure', after=0); hh = .8
                ta = tlines(a, cw-.5, 22)*.4; s.text(x+.25, y+.2+hh, cw-.5, ta, a, 22, col[i % 6], True, 'Card title', after=0); s.text(x+.25, y+.3+hh+ta, cw-.5, ch-.45-hh-ta, b.split(' / '), 18 if F else 20, name='Card text')
        elif kd == 'ex':
            ref = next(b for a, b in q['items'] if a == 'X').strip()
            if ref.startswith('t'): e = [b for b in chapter(n, L) if b[0] == 'ex'][int(ref[1:])-1]; Q, S, An = e[2], e[3], e[4]; tag = W(L, 'Ejemplo resuelto', 'Worked example'); fg = None
            else: e = next(x for x in exercises(f'content/e{n:02d}.txt') if x['n'] == ref); Q, S, An = [T(x) for x in e['q']], [(T(c), m) for c, m in e['s']], [T(x) for x in e['a']]; tag = f'{W(L, "Ejercicio", "Exercise")} {ref}'; fg = f'assets/ex/{ref}_{L}.png' if e['f'] else None
            s.shape(.6, 1.55, 4.6, 5.2, 'bg2', 'roundRect', 'Statement panel'); s.text(.85, 1.75, 4.1, .4, tag, 16, 'accent2', True, 'Tag', after=0); zz = 19
            while th(Q, 4.1, zz) > (2.6 if fg else 4.3) and zz > 14: zz -= 1
            hq = th(Q, 4.1, zz) + .1; s.text(.85, 2.15, 4.1, 6.55-2.15 if not fg else hq, Q, zz, name='Statement')
            if fg: s.pic(fg, .75, 2.25+hq, 4.3, 4.35-hq, tag)
            def eh(m, w, ez):
                w *= .85
                ps = m.split(r';\quad') if width(aslist(parse(m, L)))*ez/72 > w else [m]
                if max(width(aslist(parse(p, L))) for p in ps)*ez/72 > w: return 99
                return sum(tallness(aslist(parse(p, L)))*ez/72*1.12 + .06 for p in ps)
            def H(sz, ez, side): return [(max(th([c], 2.35, sz, 2), eh(m, 4.0, ez)) if side else th([c], 6.6, sz, 2) + eh(m, 6.6, ez)) if m else th([c], 6.6, sz, 2) for c, m in S]
            best = None
            for side in (0, 1):
                size, es = 18, 24
                while sum(H(size, es, side)) + .14*len(S) > 5.15 and es > 14: es -= 1; size = max(14, 18 if es > 21 else 17 if es > 19 else 16 if es > 17 else 15)
                if best is None or es > best[1] + 1: best = (size, es, side)
            size, es, side = best; hs = H(size, es, side); y = 1.55; gap = min(.3, max(0, 5.15 - sum(hs)) / max(1, len(S)))
            for i, ((c, m), h) in enumerate(zip(S, hs), 1):
                hc = th([c], 2.35 if side and m else 6.6, size, 2); sd = side and m; ids = [s.text(5.55, y, .5, .35, f'{i}', size, 'accent2', True, 'Step number', after=0), s.text(6.0, y, 2.4 if sd else 6.7, h if sd else hc, c, size, name='Step', after=0)]
                if m: k, _ = s.eq(8.6 if sd else 6.0, y if sd else y + hc, 4.1 if sd else 6.6, m, es); ids.append(k)
                s.steps.append(ids); y += h + max(.1, gap)
        elif kd == 'ask':
            s.ph('body', 1, [T(b) for a, b in q['items'] if a == 'Q'], 'Question'); O = B; w = (11.5 - .3*(len(O)-1)) / max(1, len(O))
            for i, o in enumerate(O): s.text(.9 + i*(w+.3), 4.3, w, 1.9, [f'**{"ABCD"[i]}**', o], 22, 'tx1', name='Option', bg='bg1', geom='roundRect', pad=.2)
        elif kd == 'end':
            for i, b in enumerate(g('K')): h = 3.4/len(g('K')); s.text(.6, 1.6+i*h, .6, .5, str(i+1), 28, 'accent2', True, 'Number', after=0); s.text(1.25, 1.65+i*h, 11.4, h-.1, b, 22, name='Key idea')
            s.shape(.6, 5.25, 12.1, 1.5, 'bg2', 'roundRect', 'Homework panel'); s.text(.9, 5.4, 11.5, .4, W(L, 'Para practicar', 'Practice'), 18, 'accent2', True, 'Homework title', after=0); s.text(.9, 5.8, 11.5, .9, one('H'), 18, name='Homework')
        else: raise ValueError(kd)
    os.makedirs('out/slides', exist_ok=True); D.save(f'out/slides/ch{n:02d}_{L}.pptx'); return len(D.S)
def put(s, x, y, w, m, size, box):
    i, h = s.eq(x, y, w, m, size, maxh=box); s.sh[-1] = s.sh[-1].replace(f'<a:off x="{round(x*EMU)}" y="{round(y*EMU)}"/>', f'<a:off x="{round(x*EMU)}" y="{round((y+(box-h)/2)*EMU)}"/>')
def two(s, ps, box, first):
    x, y, w, h = box; size = 20
    while max(th(ps, w-.35, size), th(first, w-.35, size)) > h and size > 15: size -= 1
    i = s.text(x, y, w, h, ps, size, name='Content right', after=10)
    s.sh[-1] = s.sh[-1].replace('<a:pPr algn="l"><a:spcAft><a:spcPts val="1000"/></a:spcAft></a:pPr>', '<a:pPr marL="285750" indent="-285750" algn="l"><a:spcAft><a:spcPts val="1000"/></a:spcAft><a:buClr><a:schemeClr val="accent2"/></a:buClr><a:buFont typeface="Arial"/><a:buChar char="•"/></a:pPr>').replace('lIns="0" tIns="0" rIns="0" bIns="0"', 'lIns="91440" tIns="45720" rIns="91440" bIns="45720"')
if __name__ == '__main__':
    for n in map(int, sys.argv[1:] or range(1, 11)):
        for L in ('es', 'en'): print(n, L, deck(n, L))

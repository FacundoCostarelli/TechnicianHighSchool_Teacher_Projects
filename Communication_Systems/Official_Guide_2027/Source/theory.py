"""Turns content/tNN.txt into a neutral list of blocks for one language."""
from dsl import blocks, tx, pick
def two(b): a, _, c = b.partition(' :: '); return a, c
def cells(s): s = s.strip(); s = ' ' + s if s.startswith('|') else s; return [c.strip() for c in (s + ' ').split(' | ')]
def chapter(n, L):
    out = []; box = None
    for k, b in blocks(f'content/t{n:02d}.txt'):
        dest = out
        if k in ('UP', 'UM'): dest = box
        if k == '#': _, t = b.split(' ', 1); out.append(('title', tx(t, L)))
        elif k in 'IGHPBKDR' and len(k) == 1:
            nm = dict(I='intro', G='goal', H='h', P='p', B='b', K='key', D='did', R='ref')[k]; out.append((nm, tx(b, L)))
        elif k == 'UP': dest.append(('p', tx(b, L)))
        elif k in ('M', 'UM'): m, l = two(b); dest.append(('m', m, tx(l, L) if l else ''))
        elif k in ('FIG', 'X'): m, l = two(b); out.append(('fig' if k == 'FIG' else 'sim', m.strip(), tx(l, L)))
        elif k == 'T':
            r = cells(tx(b, L))
            if out[-1][0] == 'table': out[-1][1].append(r)
            else: out.append(('table', [r]))
        elif k == 'E': out.append(('ex', tx(b, L), [], [], [])); 
        elif k == 'Q': out[-1][2].append(tx(b, L))
        elif k == 'S': c, m = two(b); out[-1][3].append((tx(c, L), m))
        elif k == 'A': out[-1][4].append(tx(b, L))
        elif k == 'U': box = []; out.append(('deep', tx(b, L), box))
        elif k == 'C': q, a = two(b); out.append(('check', tx(q, L), tx(a, L)))
        else: raise ValueError(k)
    return out

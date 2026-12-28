"""Draws the figures that belong to exercises."""
import os, sys, figures as F
from dsl import exercises
def run(path, d, pre=""):
    os.makedirs(d, exist_ok=True)
    for e in exercises(path, pre):
        for k, s in (('f', ''), ('fs', 's')):
            if e[k]:
                for L in ('es', 'en'):
                    f = eval(e[k], dict(vars(F), L=L)); [f.savefig(f'{d}/{e["n"]}{s}_{L}.{x}', **o) for x, o in (('svg', dict(transparent=True)), ('png', dict(dpi=200, transparent=True)))]; F.plt.close(f)
if __name__ == '__main__':
    for n in range(1, 11): run(f'content/e{n:02d}.txt', 'assets/ex'); run(f'content/g{n:02d}.txt', 'assets/ex', 'G')

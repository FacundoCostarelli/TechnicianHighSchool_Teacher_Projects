import os, sys, re
from docxlib import Doc, W, MUT
from dsl import tx, exercises
from theory import chapter, cells
from build_docx import statement, solution, name, lvl
from build_html import WHEN
def load():
    D = {}; n = 0
    for r in open('content/d.txt', encoding='utf8'):
        r = r.rstrip('\n')
        if not r: continue
        k, _, b = r.partition(' ')
        if k == '#': n = int(b); D[n] = []
        else: D[n].append((k, b))
    return D
def bi(c, L):
    a, s, b = c.partition(' || '); return (a if L == 'es' or not s else b).strip()
def split(b): return [c.replace('\0', ' || ') for c in b.replace(' || ', '\0').split(' | ')]
def fix(t): return re.sub(r'(?<=\d)\.(?=\d)', '{.}', t)
def doc(n, L, D):
    B = chapter(n, L); g = lambda k: [b for a, b in D[n] if a == k]; C = g('C')
    d = Doc(L, f'{n}. {B[0][1]}', W(L, f'Resumen para docentes · {len(C)} clases · {WHEN[n-1][0]} de 2027', f'Teacher summary · {len(C)} classes · {WHEN[n-1][1]} 2027').replace('primera semana de agosto de 2027', 'primera semana de agosto de 2027'), W(L, 'Sistemas de Comunicaciones 2027', 'Communication Systems 2027'))
    d.box(lvl(L)); d.p(B[1][1])
    d.h(W(L, 'Qué tienen que poder hacer', 'What they should be able to do'), 2)
    for b in B:
        if b[0] == 'goal': d.b(b[1])
    d.p(f'**{W(L, "Materiales", "Materials")}:** ' + tx(g('M')[0], L))
    d.h(W(L, 'Lo que conviene tener claro antes de entrar al aula', 'What to have clear before going into the classroom'), 2)
    for r in g('R'): d.p(tx(r, L))
    fs = [b for b in B if b[0] == 'm'][:6]
    d.h(W(L, 'Fórmulas del capítulo', 'Formulas of the chapter'), 2)
    for f in fs: d.eq(f[1])
    d.h(W(L, 'Plan clase por clase', 'Class-by-class plan'), 2)
    d.p(W(L, 'Pensado para clases de dos horas cátedra (80 minutos). La columna Diapositivas corresponde al PowerPoint del capítulo; la columna Tarea, a la guía de ejercicios.', 'Designed for double-period classes (80 minutes). The Slides column refers to the chapter PowerPoint; the Homework column, to the exercise guide.'))
    rows = [[W(L, 'Clase', 'Class'), W(L, 'Tema', 'Topic'), W(L, 'Desarrollo', 'Development'), W(L, 'Diapositivas', 'Slides'), W(L, 'Tarea', 'Homework')]]
    for c in C: a, t, v, s, h = split(c); rows.append([a.strip(), f'**{bi(t, L)}**', bi(v, L), s.strip(), fix(h.strip()).replace('{.}', '.')])
    d.table(rows, [1.4, 4, 6.6, 2.4, 2.6], 10)
    d.h(W(L, 'Errores frecuentes y cómo responder', 'Common mistakes and how to respond'), 2)
    d.table([[W(L, 'Error', 'Mistake'), W(L, 'Cómo encararlo', 'How to deal with it')]] + [[f'**{bi(a, L)}**', bi(b, L)] for a, b in map(split, g('E'))], [6, 11], 10)
    ref = g('X')[0]; e = next(x for x in exercises(f'content/e{n:02d}.txt') if x['n'] == ref)
    d.h(W(L, 'Ejemplo para el pizarrón', 'Example for the board'), 2); statement(d, e, L); solution(d, e, L)
    d.h(W(L, 'Preguntas para saber si se entendió', 'Questions to check understanding'), 2)
    for b in B:
        if b[0] == 'check': p = d.p(f'**{b[1]}**'); p.paragraph_format.keep_with_next = True; d.p(b[2])
    d.h(W(L, 'Evaluación', 'Assessment'), 2); d.p(tx(g('V')[0], L))
    d.save(f'out/teacher/ch{n:02d}_{L}.docx')
if __name__ == '__main__':
    os.makedirs('out/teacher', exist_ok=True); D = load()
    for n in map(int, sys.argv[1:] or range(1, 11)):
        for L in ('es', 'en'): doc(n, L, D)

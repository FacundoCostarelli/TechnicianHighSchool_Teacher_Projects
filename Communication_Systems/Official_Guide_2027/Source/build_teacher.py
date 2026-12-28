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
def second(k, wd, L):
    B = dict(l.rstrip('\n').split(' | ', 1) for l in open('content/b.txt', encoding='utf8') if ' | ' in l)
    t = B[k]; one = t.startswith('* '); t = bi(t.removeprefix('* '), L); q = (85, 10, 60, 15) if wd == 1 else (45, 0, 35, 10)
    if one: return f'{q[0]} min {t}'
    return (W(L, '10 min dudas de la tarea; ', '10 min homework questions; ') if q[1] else '') + f'{q[2]} min {t}; ' + W(L, f'{q[3]} min puesta en común', f'{q[3]} min sharing results')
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
    from build_plan import weekdays, MERGE
    wd = weekdays(D); R = {v: k for k, v in MERGE.items()}
    d.p(W(L, 'Martes de 19 a 22 (180 minutos) y viernes de 19:45 a 22 (135 minutos). Cada clase tiene una primera parte de 80 minutos con el tema nuevo, un recreo (15 minutos el martes, 10 el viernes) y una segunda parte de práctica: 85 minutos el martes y 45 el viernes. G1.1 es el ejercicio 1 de la guía grupal del capítulo 1.', 'Tuesdays 19:00 to 22:00 (180 minutes) and Fridays 19:45 to 22:00 (135 minutes). Each class has a first part of 80 minutes with the new topic, a break (15 minutes on Tuesday, 10 on Friday) and a second part of practice: 85 minutes on Tuesday and 45 on Friday. G1.1 is exercise 1 of the group guide for chapter 1.'))
    d.p(W(L, 'Dps.: diapositivas del PowerPoint del capítulo. Tarea: números de la guía de ejercicios. Si cambia el día de una clase, se ajusta solo la segunda parte.', 'Slides: numbers in the chapter PowerPoint. Homework: numbers in the exercise guide. If a class changes day, only the second part needs adjusting.'))
    rows = [[W(L, 'Clase', 'Class'), W(L, 'Primera parte (80 min)', 'First part (80 min)'), W(L, 'Segunda parte', 'Second part'), W(L, 'Dps.', 'Slides'), W(L, 'Tarea', 'Homework')]]
    for c in C:
        a, t, v, s, h = split(c); k = f'{n}.{a.strip()}'; day = W(L, 'martes', 'Tuesday') if wd[k] == 1 else W(L, 'viernes', 'Friday')
        if k in MERGE: sec = W(L, f'La clase {MERGE[k]} (misma noche)', f'Class {MERGE[k]} (same evening)')
        elif k in R: sec = W(L, f'Va después de {R[k]}: ocupa la segunda parte de ese martes', f'It follows {R[k]}: it takes the second part of that Tuesday')
        else: sec = second(k, wd[k], L)
        rows.append([f'**{k}** {day}', f'**{bi(t, L)}.** {bi(v, L)}', sec, s.strip(), fix(h.strip()).replace('{.}', '.')])
    d.table(rows, [1.8, 5.9, 5.5, 1.5, 2.3], 10)
    d.h(W(L, 'Errores frecuentes y cómo responder', 'Common mistakes and how to respond'), 2)
    d.table([[W(L, 'Error', 'Mistake'), W(L, 'Cómo encararlo', 'How to deal with it')]] + [[f'**{bi(a, L)}**', bi(b, L)] for a, b in map(split, g('E'))], [6, 11], 10)
    ref = g('X')[0]; e = next(x for x in exercises(f'content/e{n:02d}.txt') if x['n'] == ref)
    d.h(W(L, 'Ejemplo para el pizarrón', 'Example for the board'), 2); statement(d, e, L); solution(d, e, L)
    d.h(W(L, 'Preguntas para saber si se entendió', 'Questions to check understanding'), 2)
    for b in B:
        if b[0] == 'check': p = d.p(f'**{b[1]}**'); p.paragraph_format.keep_with_next = True; d.p(b[2])
    d.h(W(L, 'Evaluación', 'Assessment'), 2); d.p(tx(g('V')[0], L))
    d.p(W(L, 'La guía grupal del capítulo suma nota y se defiende en la última clase. Consigna, reparto y rúbrica: Group_Exercise_Guide. Soluciones: Teacher_Material.', 'The group guide for the chapter earns extra credit and is defended in the last class. Instructions, assignment sheet and rubric: Group_Exercise_Guide. Solutions: Teacher_Material.') if n != 7 else W(L, 'La guía grupal de este capítulo es optativa y tiene cinco ejercicios.', 'The group guide for this chapter is optional and has five exercises.'))
    d.save(f'out/teacher/ch{n:02d}_{L}.docx')
if __name__ == '__main__':
    os.makedirs('out/teacher', exist_ok=True); D = load()
    for n in map(int, sys.argv[1:] or range(1, 11)):
        for L in ('es', 'en'): doc(n, L, D)

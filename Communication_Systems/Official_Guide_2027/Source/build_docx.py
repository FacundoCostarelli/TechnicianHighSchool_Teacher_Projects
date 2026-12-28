import os, sys
from docxlib import Doc, W, MUT, GR, OR
from dsl import tx, exercises
from theory import chapter
from build_html import LV
def lvl(L): return W(L, '**Nivel: escuela secundaria técnica.** El contenido es de nivel universitario, explicado y adaptado para secundaria.', '**Level: technical secondary school.** The content is university level, explained and adapted for secondary school.')
def name(n, L): return chapter(n, L)[0][1]
def statement(d, e, L, img_dir='assets/ex'):
    d.h(f'{e["n"]}  {tx(e["t"], L)}  ', 3); p = d.d.paragraphs[-1]; r = p.add_run(f'({LV[e["lv"]][L == "en"].lower()})'); r.bold = False; r.font.color.rgb = MUT; r.font.size = r.font.size
    for q in e['q']: d.p(tx(q, L)).paragraph_format.keep_with_next = bool(e['f'])
    if e['f']: d.img(f'{img_dir}/{e["n"]}_{L}.png', 12, tx(e['t'], L))
def solution(d, e, L, img_dir='assets/ex'):
    for i, (c, m) in enumerate(e['s'], 1):
        p = d.step(i, tx(c, L)); p.paragraph_format.keep_with_next = bool(m)
        if m: d.eq(m)
    if e['fs']: d.img(f'{img_dir}/{e["n"]}s_{L}.png', 12, tx(e['t'], L))
    d.box(f'**{W(L, "Respuesta", "Answer")}:** ' + ' '.join(tx(a, L) for a in e['a']), 'E6F5F1')
def guide(L, solved):
    d = Doc(L, W(L, ('Guía resuelta paso a paso' if solved else 'Guía de ejercicios'), ('Step-by-step solved guide' if solved else 'Exercise guide')), W(L, 'Sistemas de Comunicaciones · guía oficial 2027', 'Communication Systems · official guide 2027'), 'Instituto Industrial Luis A. Huergo')
    d.box(lvl(L))
    d.p(W(L, 'Los ejercicios están clasificados por capítulo y por dificultad: **básico** (una o dos cuentas), **intermedio** (nivel de parcial) e **integrador** (junta varios temas).', 'Exercises are classified by chapter and by difficulty: **basic** (one or two calculations), **intermediate** (exam level) and **comprehensive** (several topics together).'))
    d.p(W(L, 'Acá está cada ejercicio con su resolución completa. Conviene mirarla después de haberlo intentado.', 'Here is every exercise with its complete solution. It is best to look at it after having tried.') if solved else W(L, 'Las respuestas están al final de cada capítulo. La resolución completa está en la guía resuelta, con la misma numeración.', 'The answers are at the end of each chapter. The complete solutions are in the solved guide, with the same numbering.'))
    d.p(W(L, 'Adaptados, con datos y redacción propios, de guías y evaluaciones de la materia y de problemas trabajados en Sistemas de Comunicaciones de la UTN FRBA. Preparado por el Ing. y Prof. Facundo Costarelli.', 'Adapted, with original data and wording, from course guides and assessments and from problems worked on in Communication Systems at UTN FRBA. Prepared by Facundo Costarelli, Engineer and Teacher.'), size=9.5, color=MUT)
    d.toc()
    for n in range(1, 11):
        X = exercises(f'content/e{n:02d}.txt'); d.h(f'{n}. {name(n, L)}', 1, True)
        for e in X: statement(d, e, L); solved and solution(d, e, L)
        if not solved:
            d.h(W(L, 'Respuestas', 'Answers'), 2)
            for e in X: d.p(f'**{e["n"]}**  ' + ' '.join(tx(a, L) for a in e['a'])).paragraph_format.space_after = 25400*3
    d.save(f'out/{"solved" if solved else "exercises"}_{L}.docx')
if __name__ == '__main__':
    for L in ('es', 'en'): guide(L, 0); guide(L, 1)

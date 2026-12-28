"""Class plan 2027: dates are computed, holidays are listed in H."""
import os
from datetime import date, timedelta
from docxlib import Doc, W, MUT
from dsl import tx
from build_docx import lvl
from build_teacher import load, split, bi
H = {date(2027,3,26), date(2027,4,2), date(2027,5,25), date(2027,7,9)}
def days(a, b):
    o = []
    while a <= b:
        if a.weekday() in (1, 4) and a not in H: o.append(a)
        a += timedelta(1)
    return o
T1, T2 = days(date(2027,3,2), date(2027,7,16)), days(date(2027,8,3), date(2027,11,26))
SEQ1 = [1, ('Trabajo práctico 1: decibeles, ruido y enlaces', 'Assignment 1: decibels, noise and links'), 2, 3, 4, 5, 6, ('Parcial del primer cuatrimestre (capítulos 1 a 6)', 'First-term midterm (chapters 1 to 6)'), ('Devolución y repaso', 'Feedback and review'), ('Recuperatorio', 'Makeup exam')]
SEQ2 = [7, 8, ('Evaluación de PCM y TDM', 'PCM and TDM test'), 9, ('Evaluación de modulación digital binaria', 'Binary digital modulation test'), 10, ('Parcial del segundo cuatrimestre (capítulos 8 a 10)', 'Second-term midterm (chapters 8 to 10)'), ('Devolución y repaso', 'Feedback and review'), ('Recuperatorio', 'Makeup exam'), ('Cierre de notas', 'Closing of grades')]
def expand(D, S, dates):
    o = []; it = iter(dates)
    for s in S:
        if isinstance(s, tuple): o.append((next(it), None, s))
        else:
            for c in [b for a, b in D[s] if a == 'C']: a, t, v, sl, h = split(c); o.append((next(it), f'{s}.{a.strip()}', (bi(t, 'es'), bi(t, 'en'))))
    assert next(it, None) is None, 'unused dates'; return o
def make(L, D):
    w = lambda a, b: W(L, a, b); d = Doc(L, w('Cronograma de clases 2027', 'Class schedule 2027'), w('Dos clases por semana, martes y viernes, de dos horas cátedra', 'Two double-period classes per week, Tuesday and Friday'), w('Sistemas de Comunicaciones 2027', 'Communication Systems 2027'))
    d.box(lvl(L))
    d.p(w('Es una propuesta. Las fechas suponen inicio el 2 de marzo, receso de invierno del 19 al 30 de julio y cierre el 26 de noviembre. Hay que ajustarlas al calendario escolar oficial, a los feriados que se agreguen y a los días de cursada que asigne la escuela.', 'This is a proposal. The dates assume a start on March 2, a winter break from July 19 to 30 and an end on November 26. They must be adjusted to the official school calendar, to any added holidays and to the class days the school assigns.'))
    d.p(w('Feriados ya descontados: 26 de marzo, 2 de abril, 25 de mayo y 9 de julio.', 'Holidays already excluded: March 26, April 2, May 25 and July 9.'))
    for title, S, dates in ((w('Primer cuatrimestre: modulación analógica', 'First term: analog modulation'), SEQ1, T1), (w('Segundo cuatrimestre: antenas y modulación digital', 'Second term: antennas and digital modulation'), SEQ2, T2)):
        d.h(f'{title} ({len(dates)} {w("clases", "classes")})', 2)
        rows = [[w('Fecha', 'Date'), w('Clase', 'Class'), w('Tema', 'Topic')]]
        for x, c, t in expand(D, S, dates):
            f = f'{("mar", "", "", "vie")[x.weekday()-1]} {x.day:02d}/{x.month:02d}' if L == 'es' else f'{x:%a %b} {x.day}'
            rows.append([f, c or '', t[L == 'en'] if c else f'**{t[L == "en"]}**'])
        d.table(rows, [3, 2, 12], 10.5)
    d.h(w('Cómo ajustarlo', 'How to adjust it'), 2)
    for a in ((w('Si se pierden clases en el primer cuatrimestre, se puede unir 4.3 con 4.4 y 6.6 con 6.7.', 'If classes are lost in the first term, 4.3 and 4.4, and 6.6 and 6.7, can be merged.')), w('Si se pierden en el segundo, se puede unir 9.2 con 9.3 y dejar 10.8 como lectura.', 'If they are lost in the second, 9.2 and 9.3 can be merged and 10.8 left as reading.'), w('El capítulo 7 es de antenas, sin evaluación: puede moverse a cualquier semana que quede cortada.', 'Chapter 7 is about antennas, without assessment: it can move to any week that ends up short.')): d.b(a)
    d.h(w('Trabajos prácticos y evaluaciones', 'Assignments and assessments'), 2)
    d.table([[w('Instancia', 'Item'), w('Contenido', 'Content'), w('Cuándo', 'When')],
      ['TP 1', w('Decibeles, ruido y enlaces', 'Decibels, noise and links'), w('Marzo', 'March')], ['TP 2', w('Filtros pasivos, con informe', 'Passive filters, with report'), w('Clases 2.4 y 2.5', 'Classes 2.4 and 2.5')], ['TP 3', w('Modulador AM de bajo nivel, con informe', 'Low-level AM modulator, with report'), w('Clases 3.6 y 3.7', 'Classes 3.6 and 3.7')], ['TP 4', w('FM, PM y receptor superheterodino', 'FM, PM and superheterodyne receiver'), w('Clase 6.6', 'Class 6.6')], [w('Parcial 1', 'Midterm 1'), w('Capítulos 1 a 6', 'Chapters 1 to 6'), w('Julio', 'July')], [w('Evaluaciones cortas', 'Short tests'), w('PCM y TDM; modulación binaria', 'PCM and TDM; binary modulation'), w('Septiembre y octubre', 'September and October')], [w('Presentación grupal', 'Group presentation'), w('Un sistema real de comunicaciones', 'A real communication system'), w('Clase 10.9', 'Class 10.9')], [w('Parcial 2', 'Midterm 2'), w('Capítulos 8 a 10', 'Chapters 8 to 10'), w('Noviembre', 'November')]], [4, 8, 5], 10.5)
    d.save(f'out/teacher/plan_{L}.docx')
if __name__ == '__main__':
    D = load()
    for x, c, t in expand(D, SEQ1, T1) + expand(D, SEQ2, T2):
        if not c or c.endswith('.1'): print(x, c, t[0])
    for L in ('es', 'en'): make(L, D)

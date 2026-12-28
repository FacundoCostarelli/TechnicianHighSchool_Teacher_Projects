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
MERGE = {'3.3': '3.4', '6.3': '6.4'}  # both on the same Tuesday, one before and one after the break
SEQ1 = [1, ('Trabajo práctico 1: decibeles, ruido y enlaces', 'Assignment 1: decibels, noise and links'), 2, 3, 4, 5, 6, ('Parcial del primer cuatrimestre (capítulos 1 a 6), 180 minutos', 'First-term midterm (chapters 1 to 6), 180 minutes'), ('Devolución y repaso', 'Feedback and review'), ('Recuperatorio, 180 minutos', 'Makeup exam, 180 minutes'), ('Informes y guías grupales pendientes', 'Pending reports and group guides'), ('Cierre de notas', 'Closing of grades')]
SEQ2 = [7, 8, ('Evaluación de PCM y TDM', 'PCM and TDM test'), 9, ('Evaluación de modulación digital binaria', 'Binary digital modulation test'), 10, ('Parcial del segundo cuatrimestre (capítulos 8 a 10), 180 minutos', 'Second-term midterm (chapters 8 to 10), 180 minutes'), ('Devolución y repaso', 'Feedback and review'), ('Recuperatorio, 180 minutos', 'Makeup exam, 180 minutes'), ('Cierre de notas', 'Closing of grades')]
def expand(D, S, dates):
    """(date, class numbers, topic, group guide note)"""
    o = []; it = iter(dates)
    for s in S:
        if isinstance(s, tuple): o.append((next(it), None, s, ('', ''))); continue
        C = [split(b) for a, b in D[s] if a == 'C']; last = f'{s}.{C[-1][0].strip()}'; skip = None
        for c in C:
            k = f'{s}.{c[0].strip()}'
            if k == skip: continue
            T = (bi(c[1], 'es'), bi(c[1], 'en')); n = MERGE.get(k); x = next(it)
            if n: m = next(q for q in C if f'{s}.{q[0].strip()}' == n); skip = n; T = (T[0]+'; '+bi(m[1], 'es'), T[1]+'; '+bi(m[1], 'en')); assert x.weekday() == 1, k
            g = ('Se reparte', 'Handed out') if k == f'{s}.1' else ('Entrega y defensa', 'Submission and defense') if s != 7 and k == (last if s != 10 else '10.8') else ('', '')
            o.append((x, f'{k} + {n}' if n else k, T, tuple(f'{t} G{s}' if t else '' for t in g) if s != 7 else (('Optativa G7', 'Optional G7') if k == '7.1' else ('', ''))))
    assert next(it, None) is None, 'unused dates'; return o
def weekdays(D):
    """class number -> 1 (Tuesday) or 4 (Friday)"""
    o = {}
    for S, d in ((SEQ1, T1), (SEQ2, T2)):
        for x, c, t, g in expand(D, S, d):
            for k in (c or '').split(' + '): o[k] = x.weekday()
    return o
def make(L, D):
    w = lambda a, b: W(L, a, b); d = Doc(L, w('Cronograma de clases 2027', 'Class schedule 2027'), w('Martes de 19 a 22 y viernes de 19:45 a 22', 'Tuesdays 19:00 to 22:00 and Fridays 19:45 to 22:00'), w('Sistemas de Comunicaciones 2027', 'Communication Systems 2027'))
    d.box(lvl(L))
    d.p(w('Es una propuesta. Las fechas suponen inicio el 2 de marzo, receso de invierno del 19 al 30 de julio y cierre el 26 de noviembre. Hay que ajustarlas al calendario escolar oficial y a los feriados que se agreguen. El 21 de septiembre, Día del Estudiante, cae martes: conviene confirmar si hay clase.', 'This is a proposal. The dates assume a start on March 2, a winter break from July 19 to 30 and an end on November 26. They must be adjusted to the official school calendar, and to any added holidays. September 21, Student Day in Argentina, falls on a Tuesday: check whether there is class.'))
    d.p(w('Feriados ya descontados: 26 de marzo, 2 de abril, 25 de mayo y 9 de julio.', 'Holidays already excluded: March 26, April 2, May 25 and July 9.'))
    d.h(w('Cómo se usa el tiempo', 'How the time is used'), 2)
    d.table([['', w('Martes (180 min)', 'Tuesday (180 min)'), w('Viernes (135 min)', 'Friday (135 min)')],
      [w('Primera parte: tema nuevo', 'First part: new topic'), '80 min', '80 min'], [w('Recreo', 'Break'), '15 min', '10 min'], [w('Segunda parte: práctica, laboratorio o guía grupal', 'Second part: practice, lab or group guide'), '85 min', '45 min']], [9, 4, 4], 10.5)
    d.p(w('Los parciales y recuperatorios caen martes, para tener las tres horas completas. Si los recreos de la escuela son otros, la diferencia sale de la segunda parte.', 'Midterms and makeup exams fall on Tuesdays, so that the full three hours are available. If the school breaks are different, take the difference from the second part.'))
    for title, S, dates in ((w('Primer cuatrimestre: modulación analógica', 'First term: analog modulation'), SEQ1, T1), (w('Segundo cuatrimestre: antenas y modulación digital', 'Second term: antennas and digital modulation'), SEQ2, T2)):
        d.h(f'{title} ({len(dates)} {w("clases", "classes")})', 2)
        rows = [[w('Fecha', 'Date'), w('Clase', 'Class'), w('Tema', 'Topic'), w('Guía grupal', 'Group guide')]]
        for x, c, t, g in expand(D, S, dates):
            f = f'{("mar", "", "", "vie")[x.weekday()-1]} {x.day:02d}/{x.month:02d}' if L == 'es' else f'{x:%a %b} {x.day}'
            rows.append([f, c or '', t[L == 'en'] if c else f'**{t[L == "en"]}**', g[L == 'en']])
        d.table(rows, [2.7, 2.3, 8, 4], 10.5)
    d.h(w('Cómo ajustarlo', 'How to adjust it'), 2)
    for a in (w('Si se pierde una clase del primer cuatrimestre, se pueden unir 5.3 y 5.4 en un martes, una antes y otra después del recreo, como ya se hizo con 3.3 y 3.4, y con 6.3 y 6.4.', 'If a class is lost in the first term, 5.3 and 5.4 can be merged on a Tuesday, one before and one after the break, as was already done with 3.3 and 3.4, and with 6.3 and 6.4.'), w('Si se pierde en el segundo, se puede unir 9.2 con 9.3 y dejar 10.8 como lectura.', 'If one is lost in the second, 9.2 and 9.3 can be merged and 10.8 left as reading.'), w('El capítulo 7 es de antenas, sin evaluación: puede moverse a cualquier semana que quede cortada.', 'Chapter 7 is about antennas, without assessment: it can move to any week that ends up short.')): d.b(a)
    d.h(w('Trabajos prácticos y evaluaciones', 'Assignments and assessments'), 2)
    d.table([[w('Instancia', 'Item'), w('Contenido', 'Content'), w('Cuándo', 'When')],
      ['TP 1', w('Decibeles, ruido y enlaces', 'Decibels, noise and links'), w('Marzo', 'March')], ['TP 2', w('Filtros pasivos, con informe', 'Passive filters, with report'), w('Clases 2.4 y 2.5', 'Classes 2.4 and 2.5')], ['TP 3', w('Modulador AM de bajo nivel, con informe', 'Low-level AM modulator, with report'), w('Clases 3.6 y 3.7', 'Classes 3.6 and 3.7')], ['TP 4', w('FM, PM y receptor superheterodino', 'FM, PM and superheterodyne receiver'), w('Clase 6.6', 'Class 6.6')], [w('Parcial 1', 'Midterm 1'), w('Capítulos 1 a 6', 'Chapters 1 to 6'), w('29 de junio', 'June 29')], [w('Evaluaciones cortas', 'Short tests'), w('PCM y TDM; modulación binaria', 'PCM and TDM; binary modulation'), w('3 de septiembre y 8 de octubre', 'September 3 and October 8')], [w('Presentación grupal', 'Group presentation'), w('Un sistema real de comunicaciones', 'A real communication system'), w('Clase 10.9', 'Class 10.9')], [w('Parcial 2', 'Midterm 2'), w('Capítulos 8 a 10', 'Chapters 8 to 10'), w('16 de noviembre', 'November 16')], [w('Guías grupales', 'Group guides'), w('Una por capítulo, con dos ejercicios por alumno', 'One per chapter, with two exercises per student'), w('Última clase de cada capítulo', 'Last class of each chapter')]], [4, 8, 5], 10.5)
    d.save(f'out/teacher/plan_{L}.docx')
if __name__ == '__main__':
    D = load()
    for x, c, t, g in expand(D, SEQ1, T1) + expand(D, SEQ2, T2):
        if not c or g[0]: print(x.strftime('%a %d/%m'), c, t[0], g[0])
    for L in ('es', 'en'): make(L, D)

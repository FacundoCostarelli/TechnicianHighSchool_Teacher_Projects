"""Group exercise guide (students) and its solutions (teachers)."""
from docxlib import Doc, W, MUT
from dsl import tx, exercises
from build_docx import statement, solution, name, lvl
PAIR = [('A', 1, 6), ('B', 2, 7), ('C', 3, 8), ('D', 4, 9), ('E', 5, 10)]
def rubric(d, L):
    w = lambda a, b: W(L, a, b)
    d.table([[w('Qué se mira', 'What is assessed'), w('Puntos', 'Points')],
      [w('**Resolución de tus dos ejercicios:** planteo, cuentas y unidades (2 puntos cada uno).', '**Solution of your two exercises:** set-up, calculations and units (2 points each).'), '4'],
      [w('**Defensa oral:** explicás un ejercicio, elegido por sorteo, y contestás una pregunta.', '**Oral defense:** you explain one exercise, drawn at random, and answer one question.'), '3'],
      [w('**Interpretación:** decís qué significa el resultado y cómo comprobaste que es razonable.', '**Interpretation:** you say what the result means and how you checked that it is reasonable.'), '2'],
      [w('**Trabajo del grupo:** entrega completa, prolija y a tiempo, con la revisión cruzada hecha.', '**Group work:** complete, tidy and on time, with the peer review done.'), '1']], [14.5, 2.5], 10.5)
def guide(L, solved):
    w = lambda a, b: W(L, a, b)
    d = Doc(L, w('Guía grupal: soluciones para docentes', 'Group guide: solutions for teachers') if solved else w('Guía grupal de ejercicios', 'Group exercise guide'), w('Sistemas de Comunicaciones · guía oficial 2027', 'Communication Systems · official guide 2027'), 'Instituto Industrial Luis A. Huergo')
    d.box(lvl(L))
    if solved:
        d.p(w('Son las resoluciones de la guía grupal, con la misma numeración. Cada ejercicio indica en qué ejercicio resuelto se apoya, para ver rápido cuánto cambió el grupo respecto de ese modelo.', 'These are the solutions to the group guide, with the same numbering. Each exercise states which solved exercise it builds on, to see quickly how far the group went beyond that model.'))
        d.h(w('Cómo usarla', 'How to use it'), 2)
        for a in (w('Cada capítulo tiene 10 ejercicios; antenas tiene 5 y es optativo. Los primeros cinco son más cortos y los últimos cinco, más largos: cada alumno hace uno de cada mitad.', 'Each chapter has 10 exercises; antennas has 5 and is optional. The first five are shorter and the last five longer: each student does one from each half.'),
                  w('El primer ejercicio de casi todos los capítulos es muy parecido a uno resuelto. El resto cambia el planteo: parte del resultado, busca una falla, compara opciones o pide decidir.', 'The first exercise in almost every chapter is very similar to a solved one. The rest change the approach: they start from the result, look for a fault, compare options or ask for a decision.'),
                  w('**Defensa:** 3 o 4 minutos por alumno. Se sortea uno de sus dos ejercicios y se cambia un dato en el momento: “¿y si la frecuencia fuera el doble?”. Si el curso es numeroso, alcanza con dos alumnos por grupo, sorteados.', '**Defense:** 3 or 4 minutes per student. Draw one of their two exercises and change one value on the spot: “what if the frequency were doubled?”. In a large class, two students per group, drawn at random, are enough.'),
                  w('**Para que dos grupos no entreguen lo mismo,** se puede pedir a cada grupo que sume su número a un dato (por ejemplo, la distancia o la frecuencia). El método no cambia.', '**So that two groups do not hand in the same work,** ask each group to add its number to one value (for example, the distance or the frequency). The method does not change.'),
                  w('**Nota:** la rúbrica es de 10 puntos. Una forma simple de usarla es sumar hasta un punto al parcial con el promedio de las guías; el criterio final es del docente.', '**Grade:** the rubric is out of 10 points. A simple way to use it is to add up to one point to the midterm based on the average of the guides; the final criterion is up to the teacher.'),
                  w('Este archivo está en un repositorio público. Por eso la defensa oral y el cambio de datos pesan más que la entrega escrita.', 'This file is in a public repository. That is why the oral defense and the changed values matter more than the written submission.')): d.b(a)
        d.h(w('Rúbrica', 'Rubric'), 2); rubric(d, L)
    else:
        d.p(w('Esta guía suma nota. Se resuelve en grupos de 4 o 5: **cada integrante se hace cargo de dos ejercicios** y después los explica. Hay una guía por capítulo, con 10 ejercicios; la de antenas es más corta y optativa.', 'This guide earns extra credit. It is solved in groups of 4 or 5: **each member takes charge of two exercises** and then explains them. There is one guide per chapter, with 10 exercises; the one on antennas is shorter and optional.'))
        d.h(w('Cómo se trabaja', 'How it works'), 2)
        for a in (w('**Repartan los ejercicios** con la tabla de abajo y anoten quién hace cada uno.', '**Share out the exercises** with the table below and write down who does each one.'),
                  w('**Usen la guía resuelta como base.** Cada ejercicio dice en cuál se apoya. Uno es muy parecido; los demás cambian el planteo, así que copiar los pasos no alcanza.', '**Use the solved guide as a starting point.** Each exercise says which one it builds on. One is very similar; the others change the approach, so copying the steps is not enough.'),
                  w('**Escriban todos los pasos:** datos, fórmula, cuenta, unidades y una frase que diga qué significa el resultado.', '**Write down every step:** data, formula, calculation, units and one sentence saying what the result means.'),
                  w('**Revisen lo del compañero.** Cada uno controla los ejercicios de otro y firma en la columna “Revisó”.', '**Check a teammate’s work.** Each member checks someone else’s exercises and signs in the “Checked by” column.'),
                  w('**Defiendan.** En la última clase del capítulo se sortea uno de tus dos ejercicios y lo explicás sin leer.', '**Defend it.** In the last class of the chapter one of your two exercises is drawn and you explain it without reading.')): d.b(a)
        d.h(w('Reparto', 'Assignment sheet'), 2)
        d.table([[w('Alumno', 'Student'), w('Ejercicios', 'Exercises'), w('Nombre', 'Name'), w('Revisó', 'Checked by')]] + [[a, w(f'{i} y {j}', f'{i} and {j}'), '', ''] for a, i, j in PAIR], [2.2, 3, 6.8, 5], 11)
        d.p(w('Si el grupo es de 4, la pareja E queda afuera. En antenas cada uno hace un solo ejercicio.', 'If the group has 4 members, pair E is left out. In antennas each member does just one exercise.'))
        d.h(w('Cómo se califica', 'How it is graded'), 2); rubric(d, L)
    d.p(w('Ejercicios originales, preparados por el Ing. y Prof. Facundo Costarelli a partir de los temas de la guía oficial.', 'Original exercises, prepared by Facundo Costarelli, Engineer and Teacher, based on the topics of the official guide.'), size=9.5, color=MUT)
    d.h(w('Contenido', 'Contents'), 2, True); d.toc()
    for n in range(1, 11):
        X = exercises(f'content/g{n:02d}.txt', 'G'); d.h(f'{n}. {name(n, L)}' + (w(' (optativa)', ' (optional)') if n == 7 else ''), 1, True)
        for e in X:
            statement(d, e, L); d.p(w(f'Ejercicio de apoyo: {e["k"]} de la guía resuelta.', f'Builds on: exercise {e["k"]} of the solved guide.').replace(e['k'], '{0}').format(e['k']), size=9.5, color=MUT)
            if solved: solution(d, e, L)
    d.save(f'out/{"teacher/group" if solved else "group"}_{L}.docx')
if __name__ == '__main__':
    for L in ('es', 'en'): guide(L, 0); guide(L, 1)

# FM, PM y receptor superheterodino

**Descripción Breve:** Unidad completa de 2026 sobre modulación angular: hoja de fórmulas, gráficos, guías de ejercicios con resolución paso a paso, cinco modelos de práctica y el trabajo final, que incluye además el receptor superheterodino de AM. También están los exámenes del segundo cuatrimestre de 2022 a 2024 y el parcial de 2026, con resolución y cinco modelos de práctica.

![Señal de FM en el tiempo](Images/ESP_FM_Time_Domain.png)

---

## Tabla de Contenidos
1. [Temas](#temas)
2. [Contenido](#contenido)
3. [Instalación y Uso](#instalación-y-uso)
4. [Problemas Comunes](#problemas-comunes)
5. [Fuentes De Consulta](#fuentes-de-consulta)
6. [Contribución](#contribución)
7. [Licencia](#licencia)
8. [Autores](#autores)
9. [Reconocimientos](#reconocimientos)

---

## Temas

- Frecuencia instantánea, desviación de frecuencia Δf = kf·Am e índice β = Δf / fm.
- Modulación de fase: β = kp·Am, y comparación con FM.
- Espectro con funciones de Bessel. Una raya es significativa cuando |Jn| ≥ 0,01.
- Ancho de banda de Carson: BW = 2·(Δf + fm). FM de banda angosta y de banda ancha.
- Generación y recepción de FM.
- Receptor superheterodino: oscilador local, frecuencia intermedia y frecuencia imagen.

---

## Contenido

| Material | Contenido |
| :--- | :--- |
| [FM_PM_Formula_Sheet](ESP_FM_PM_Formula_Sheet.pdf) | Fórmulas y tabla de Bessel |
| [FM_PM_Plots_And_Slides](Exercise_Guides/ESP_FM_PM_Plots_And_Slides.pdf) | Gráficos en el tiempo y en frecuencia para la clase |
| [FM_PM_Exercise_Guide](Exercise_Guides/ESP_FM_PM_Exercise_Guide.pdf) | 12 ejercicios y cuestionario, con [versión resuelta](Exercise_Guides/ESP_FM_PM_Exercise_Guide_Solved.pdf) |
| [Guía 1](Exercise_Guides/ESP_FM_PM_Guide_1_Solved.pdf) | 18 ejercicios resueltos: desviación, índice y FM comparada con PM |
| [Guía 2](Exercise_Guides/ESP_FM_PM_Guide_2_Solved.pdf) | 26 ejercicios resueltos: espectro, generación y recepción |
| [Practice_Models](Practice_Models) | Cinco modelos para preparar el trabajo y cinco modelos resueltos del segundo parcial 2026 |
| [Guía del 2.º cuatrimestre de 2025](Exercise_Guides/ESP_Exercise_Guide_2nd_Term_2025.pdf) | 16 ejercicios de FM y PM |
| [Tema A](ESP_TP4_2026_Version_A.pdf) y [tema B](ESP_TP4_2026_Version_B.pdf) | Trabajo práctico 4, octubre de 2026, con resolución del [tema A](ESP_TP4_2026_Version_A_Solution.pdf) y del [tema B](ESP_TP4_2026_Version_B_Solution.pdf) |
| [Modulador de FM con varactor](Exercise_Guides/ESP_Varactor_FM_Modulator_Solved.pdf) | Ejercicio resuelto: tensión de polarización, ajuste fino y desviación de frecuencia |
| Segundo parcial 2022 | [Examen](Exams/ESP_Midterm_2nd_Term_2022.pdf) y [recuperatorio](Exams/ESP_Midterm_2nd_Term_2022_Makeup.pdf) |
| Segundo parcial 2023 y 2024 | [Examen](Exams/ESP_Midterm_2nd_Term_2023_2024.pdf) con [resolución](Exams/ESP_Midterm_2nd_Term_2023_2024_Solution.pdf), [recuperatorio](Exams/ESP_Midterm_2nd_Term_2023_2024_Makeup.pdf) y [recuperatorio 2023, tema 2](Exams/ESP_Midterm_2nd_Term_2023_Makeup_Version_2.pdf) |
| Segundo parcial, sin fecha | [RFID, muestreo y FM](Exams/ESP_Midterm_2nd_Term_RFID_Sampling_And_FM.pdf) |
| Exámenes de materia previa 2022 | [Examen](Exams/ESP_Pending_Subject_Exam_2022.pdf) y [examen de diciembre](Exams/ESP_Pending_Subject_Exam_December_2022.pdf): toda la materia |

---

## Instalación y Uso

**Requisitos Previos:**

- Un lector de PDF. Microsoft Word o LibreOffice solo para editar los archivos `.docx`.

1. Clonar el repositorio:

```bash
git clone https://github.com/FacundoCostarelli/TechnicianHighSchool_Teacher_Projects.git
cd "TechnicianHighSchool_Teacher_Projects/Communication_Systems/FM_PM_And_Superheterodyne_Receiver"
```

2. Leer la hoja de fórmulas, resolver las guías 1 y 2, y después un modelo de práctica con un límite de dos horas.

---

## Problemas Comunes
1. **El ancho de banda real no es igual al de Carson:** Carson es una aproximación. Las guías comparan ambos.
2. **Un mismo examen corresponde a dos años:** los archivos con `2023_2024` en el nombre se usaron en los dos cursos.
3. **No todos los trabajos tienen respuestas:** solo los archivos con `Solution` o `Solved` en el nombre incluyen resultados.
4. **Algunas resoluciones se escribieron a mano en clase:** se publican pasadas en limpio, con los valores calculados de nuevo, por lo que el formato puede diferir del original.
5. **Cada documento tiene dos versiones:** los archivos que empiezan con `ESP_` están en español y los que empiezan con `ENG_` están en inglés. La versión en español es la original.

---

## Fuentes De Consulta
- Lectura sugerida: Tomasi, W. *Sistemas de comunicaciones electrónicas*.

---

## Contribución
Toda colaboración es bienvenida: realizá un fork del repositorio, creá una rama, hacé commit de los cambios y abrí un pull request que los describa.

---

## Licencia
Este proyecto está licenciado bajo la Licencia Pública General GNU v3.0. Ver el archivo [LICENSE](../../LICENSE).

---

## Autores
- Ing. y Prof. Facundo Costarelli: docente de Sistemas de Comunicaciones desde 2022
- Ing. y Prof. Adrián Darío Rosa: docente de Sistemas de Comunicaciones en 2021, 2022, 2023 y 2024
- Ing. y Prof. Carolina Castiglione: docente de Sistemas de Comunicaciones en 2025
- Ing. y Prof. Germán Lenne: docente de Sistemas de Comunicaciones en 2026

---

## Reconocimientos
- Instituto Industrial Luis A. Huergo, Buenos Aires.

**Abreviaturas:** AM: Modulación de Amplitud. FM: Modulación de Frecuencia. PM: Modulación de Fase.

# Teoría de modulación AM

**Descripción Breve:** Parciales, trabajos prácticos escritos y ejercicios de modulación de amplitud de 2021 a 2026, muchos con resolución: índice de modulación, espectro, distribución de potencia, modulador de bajo nivel, detector de envolvente y receptores de AM.

![Modulador por emisor del trabajo de 2022](Images/AM_Modulator_2022.png)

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

- Índice de modulación a partir de la onda en el tiempo o del diagrama trapezoidal: m = (Vmáx − Vmín) / (Vmáx + Vmín).
- Expresión y espectro de AM: portadora y dos bandas laterales.
- Potencia total: Pt = Pc·(1 + m²/2).
- Modulador de bajo nivel: ganancia máxima y mínima a partir de la ganancia en reposo y el índice.
- Receptores: factor y temperatura de ruido, pérdida de inserción, ganancia por etapa, factor de mérito y superheterodino.

---

## Contenido

| Año | Archivos |
| :--- | :--- |
| 2021 | [Valoración de septiembre](ESP_Assessment_September_2021.pdf) |
| 2022 | [Trabajo práctico 1](ESP_TP1_2nd_Term_2022.pdf) y [recuperatorio](ESP_TP1_2nd_Term_2022_Makeup.pdf) |
| 2023 | [Trabajo práctico 1](ESP_TP1_2nd_Term_2023.pdf) |
| 2024 | [Trabajo práctico 1](ESP_TP1_2nd_Term_2024.pdf) y [problemas adicionales](Exercises/ESP_AM_Additional_Problems_2024.pdf) |
| 2025, parcial del 1.º cuatrimestre | [Tema 1](ESP_Midterm_1st_Term_2025_Version_1.pdf), [Tema 2](ESP_Midterm_1st_Term_2025_Version_2.pdf), [Tema 3](ESP_Midterm_1st_Term_2025_Version_3.pdf), [Tema 4](ESP_Midterm_1st_Term_2025_Version_4.pdf). Resoluciones: [tema 1](ESP_Midterm_1st_Term_2025_Version_1_Solution.pdf), [tema 2](ESP_Midterm_1st_Term_2025_Version_2_Solution.pdf), [tema 3](ESP_Midterm_1st_Term_2025_Version_3_Solution.pdf), [tema 4](ESP_Midterm_1st_Term_2025_Version_4_Solution.pdf). [Recuperatorio con resolución](ESP_Midterm_Makeup_1st_Term_2025_Solution.pdf) |
| 2025, 2.º cuatrimestre | Trabajo práctico 1, [tema 1](ESP_TP1_2nd_Term_2025_Version_1.pdf) y [tema 2](ESP_TP1_2nd_Term_2025_Version_2.pdf). Resoluciones: tema 1, [ejercicios 1 a 3](ESP_TP1_2nd_Term_2025_Version_1_Solution_1_To_3.pdf) y [ejercicio 4](ESP_TP1_2nd_Term_2025_Version_1_Solution_4.pdf); tema 2, [ejercicios 1 a 3](ESP_TP1_2nd_Term_2025_Version_2_Solution_1_To_3.pdf) y [ejercicio 4](ESP_TP1_2nd_Term_2025_Version_2_Solution_4.pdf) |
| 2026, parcial del 1.º cuatrimestre | [Tema 1](ESP_Midterm_1st_Term_2026_Version_1.pdf), [Tema 2](ESP_Midterm_1st_Term_2026_Version_2.pdf). Resoluciones: [tema 1](ESP_Midterm_1st_Term_2026_Version_1_Solution.pdf), [tema 2](ESP_Midterm_1st_Term_2026_Version_2_Solution.pdf) |
| Ejercicios | [Modulación de AM](Exercises/ESP_AM_Exercises.pdf), [receptores de AM](Exercises/ESP_AM_Receiver_Exercises.pdf), [guía del 1.º cuatrimestre de 2025](Exercises/ESP_Exercise_Guide_1st_Term_2025.pdf) (decibeles, ruido y AM) y [ejercicios modelo del parcial](Exercises/ESP_Midterm_Model_Exercises_2025.pdf) |

---

## Instalación y Uso

**Requisitos Previos:**

- Un lector de PDF. Microsoft Word o LibreOffice solo para editar los archivos `.docx`.

1. Clonar el repositorio:

```bash
git clone https://github.com/FacundoCostarelli/TechnicianHighSchool_Teacher_Projects.git
cd "TechnicianHighSchool_Teacher_Projects/Communication_Systems/AM_Modulation_Theory"
```

2. Abrir el PDF del trabajo, o la versión `.docx` para adaptarlo.

---

## Problemas Comunes
1. **No todos los trabajos tienen respuestas:** solo los archivos con `Solution` o `Solved` en el nombre incluyen resultados.
2. **Algunas resoluciones se escribieron a mano en clase:** se publican pasadas en limpio, con los valores calculados de nuevo, por lo que el formato puede diferir del original.
3. **Cada documento tiene dos versiones:** los archivos que empiezan con `ESP_` están en español y los que empiezan con `ENG_` están en inglés. La versión en español es la original.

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

**Abreviaturas:** AM: Modulación de Amplitud. m: índice de modulación. Pc: potencia de portadora. Pt: potencia total.

# Análisis de Fourier

**Descripción Breve:** Ejercicios de series y transformada de Fourier aplicadas a comunicaciones: espectro de señales, espectro de potencia, filtrado de armónicos y multiplicación por una portadora. Trabajos, parciales y resoluciones de 2022 a 2024.

---

## Tabla de Contenidos
1. [Contenido](#contenido)
2. [Instalación y Uso](#instalación-y-uso)
3. [Problemas Comunes](#problemas-comunes)
4. [Fuentes De Consulta](#fuentes-de-consulta)
5. [Contribución](#contribución)
6. [Licencia](#licencia)
7. [Autores](#autores)
8. [Reconocimientos](#reconocimientos)

---

## Contenido

| Archivo | Contenido |
| :--- | :--- |
| [TP_2024_Fourier_Series.pdf](ESP_TP_2024_Fourier_Series.pdf) | Series de ondas diente de sierra, cuadrada y triangular usando tabla, suma de ondas y espectro de potencia en dBm |
| [Additional_Problems_2024.pdf](ESP_Additional_Problems_2024.pdf) | Densidad espectral de una exponencial decreciente, producto por un coseno y solapamiento de espectros |
| [Fourier_Analysis_Of_Noisy_Signals.pdf](ESP_Fourier_Analysis_Of_Noisy_Signals.pdf) | Cómo el espectro permite recuperar una señal tapada por ruido |
| [Fourier_Transform_Summary.pdf](ESP_Fourier_Transform_Summary.pdf) | Definición, y transformadas del pulso rectangular y de la exponencial bilateral, paso a paso |
| [Fourier_Analysis_Of_A_Capacitor_Signal.pdf](ESP_Fourier_Analysis_Of_A_Capacitor_Signal.pdf) | Serie exponencial de Fourier de la carga y descarga de un capacitor, reconstruida con 50 armónicos |
| Primer parcial 2022 | [Examen](Exams/ESP_Midterm_1st_Term_2022.pdf) y [recuperatorio](Exams/ESP_Midterm_1st_Term_2022_Makeup.pdf) |
| Primer parcial 2023 | [Temas 1 y 2](Exams/ESP_Midterm_1st_Term_2023.pdf) |
| Recuperatorio del primer parcial 2023 y 2024 | [Examen](Exams/ESP_Midterm_1st_Term_2023_2024_Makeup.pdf) y [resolución](Exams/ESP_Midterm_1st_Term_2023_2024_Makeup_Solution.pdf) |
| Primer parcial 2024 | [Examen](Exams/ESP_Midterm_1st_Term_2024.pdf) |

---

## Instalación y Uso

**Requisitos Previos:**

- Un lector de PDF. Microsoft Word o LibreOffice solo para editar los archivos `.docx`.

1. Clonar el repositorio:

```bash
git clone https://github.com/FacundoCostarelli/TechnicianHighSchool_Teacher_Projects.git
cd "TechnicianHighSchool_Teacher_Projects/Communication_Systems/Fourier_Analysis"
```

2. Abrir el PDF del trabajo, o la versión `.docx` para adaptarlo.

---

## Problemas Comunes
1. **El espectro en dBm necesita una carga:** los ejercicios suponen 50 Ω. Con otra resistencia cambia la potencia de cada armónico.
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

---

## Reconocimientos
- Instituto Industrial Luis A. Huergo, Buenos Aires.

**Abreviaturas:** dBm: decibeles referidos a 1 mW.

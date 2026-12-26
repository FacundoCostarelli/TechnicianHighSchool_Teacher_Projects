# Apuntes de clase 2026

**Descripción Breve:** Apuntes del curso de 2026, clase por clase: teoría, ejemplos resueltos, ejercicios y preguntas sobre ruido, señales, filtros, modulación de amplitud, receptores de AM y modulación de frecuencia y de fase.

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

Cada clase tiene un PDF y un archivo `.docx` editable.

### Fundamentos y ruido

| Clase | Tema |
| :--- | :--- |
| 1 | [Introducción a las comunicaciones e historia](1_Fundamentals_And_Noise/ESP_Class_01_Introduction_And_History.pdf) |
| 2 | [Modulación y demodulación](1_Fundamentals_And_Noise/ESP_Class_02_Modulation_And_Demodulation.pdf) |
| 3 | [Espectro electromagnético](1_Fundamentals_And_Noise/ESP_Class_03_Electromagnetic_Spectrum.pdf) |
| 4 | [Ruido](1_Fundamentals_And_Noise/ESP_Class_04_Noise.pdf) |
| 5 | [Modos de transmisión](1_Fundamentals_And_Noise/ESP_Class_05_Transmission_Modes.pdf) |

### Señales y filtros

| Clase | Tema |
| :--- | :--- |
| 6 | [Análisis de señales](2_Signals_And_Filters/ESP_Class_06_Signal_Analysis.pdf) |
| 7 | [Dominio del tiempo y de la frecuencia](2_Signals_And_Filters/ESP_Class_07_Time_And_Frequency_Domain.pdf) |
| 8 | [Sistemas no lineales e intermodulación](2_Signals_And_Filters/ESP_Class_08_Nonlinear_Systems_And_Intermodulation.pdf) |
| 9 | [Filtros pasivos y activos](2_Signals_And_Filters/ESP_Class_09_Passive_And_Active_Filters.pdf) |
| 10 | [Ejercicios de filtros](2_Signals_And_Filters/ESP_Class_10_Filter_Exercises.pdf) |
| 11 | [Ejercicios de filtros e introducción a la modulación](2_Signals_And_Filters/ESP_Class_11_Filter_Exercises_And_Modulation.pdf) |
| 12 | [Repaso](2_Signals_And_Filters/ESP_Class_12_Review.pdf) |

### Modulación AM

| Clase | Tema |
| :--- | :--- |
| 14 | [Señales de AM y su espectro](3_AM_Modulation/ESP_Class_14_AM_Signals_And_Spectrum.pdf) |
| 15 | [Representación fasorial de AM](3_AM_Modulation/ESP_Class_15_AM_Phasor_Representation.pdf) |
| 16 | [Corriente en AM y señales complejas](3_AM_Modulation/ESP_Class_16_AM_Current_And_Complex_Signals.pdf) |
| 17 | [Ejercicios de AM 10 a 13](3_AM_Modulation/ESP_Class_17_AM_Exercises_10_To_13.pdf) |
| 18 | [Transmisores de AM y ejercicios](3_AM_Modulation/ESP_Class_18_AM_Transmitters_And_Exercises.pdf) |
| 19 | [Señales no senoidales y QAM](3_AM_Modulation/ESP_Class_19_Nonsinusoidal_Signals_And_QAM.pdf) |
| 20 | [Repaso de AM y modulador por emisor](3_AM_Modulation/ESP_Class_20_AM_Review_And_Emitter_Modulator.pdf) |
| 21 | [Modulador clase A](3_AM_Modulation/ESP_Class_21_Class_A_Modulator.pdf) |
| 22 | [Moduladores y detector de envolvente](3_AM_Modulation/ESP_Class_22_Modulators_And_Envelope_Detector.pdf) |
| 23 | [Modulador de potencia media](3_AM_Modulation/ESP_Class_23_Medium_Power_Modulator.pdf) |
| 24-25 | [Modulador en emisor común](3_AM_Modulation/ESP_Class_24_25_Common_Emitter_Modulator.pdf) |
| Extra | [Ejercicio de AM 14 resuelto](3_AM_Modulation/ESP_AM_Exercise_14_Solved.pdf) |
| Extra | [Ejercicios de AM 11 a 13 resueltos](3_AM_Modulation/ESP_AM_Exercises_11_To_13_Solved.pdf) |

### Receptor de AM

| Clase | Tema |
| :--- | :--- |
| 26 | [Repaso de transmisores](4_AM_Receiver/ESP_Class_26_Transmitter_Review.pdf) |
| 26 | [Anexo: detector de envolvente](4_AM_Receiver/ESP_Class_26_Annex_Envelope_Detector.pdf) |
| 27 | [Receptor superheterodino](4_AM_Receiver/ESP_Class_27_Superheterodyne_Receiver.pdf) |
| 28 | [Frecuencia imagen](4_AM_Receiver/ESP_Class_28_Image_Frequency.pdf) |
| 29 | [Potencia del receptor y control automático de ganancia](4_AM_Receiver/ESP_Class_29_Receiver_Power_And_AGC.pdf) |
| 30 | [Espectro a lo largo del receptor](4_AM_Receiver/ESP_Class_30_Receiver_Spectrum.pdf) |

### FM y PM

| Clase | Tema |
| :--- | :--- |
| 31 | [Modulación angular](5_FM_And_PM/ESP_Class_31_Angle_Modulation.pdf) |
| 32 | [Ecuaciones de FM y PM](5_FM_And_PM/ESP_Class_32_FM_PM_Equations.pdf) |
| 33 | [Espectro de FM y funciones de Bessel](5_FM_And_PM/ESP_Class_33_FM_Spectrum_And_Bessel.pdf) |
| 34 | [Generación de FM](5_FM_And_PM/ESP_Class_34_FM_Generation.pdf) |
| 35 | [Recepción de FM](5_FM_And_PM/ESP_Class_35_FM_Reception.pdf) |

El [resumen de fórmulas](ESP_Formula_Summary.pdf) reúne en una página las expresiones más usadas del curso.

La modulación digital tiene su propia carpeta, con apuntes y presentaciones: [Digital_Modulation](../Digital_Modulation/README_ESP.md).

---

## Instalación y Uso

**Requisitos Previos:**

- Un lector de PDF. Microsoft Word o LibreOffice solo para editar los archivos `.docx`.

1. Clonar el repositorio:

```bash
git clone https://github.com/FacundoCostarelli/TechnicianHighSchool_Teacher_Projects.git
cd "TechnicianHighSchool_Teacher_Projects/Communication_Systems/Class_Notes_2026"
```

2. Seguir las clases en orden. Cada una parte de los temas de la clase anterior.
3. Practicar con los ejercicios de las carpetas de [decibeles](../Decibels_Noise_And_Radio_Links/README_ESP.md), [filtros](../Filters_Lab/README_ESP.md), [AM](../AM_Modulation_Theory/README_ESP.md) y [FM y PM](../FM_PM_And_Superheterodyne_Receiver/README_ESP.md).

---

## Problemas Comunes
1. **No hay clase 13:** ese día no tiene apunte. La numeración es la del curso.
2. **Algunos temas aparecen en más de una clase:** varias clases empiezan con un repaso o repiten ejercicios a propósito.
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
- Ing. y Prof. Germán Lenne: docente de Sistemas de Comunicaciones en 2026

---

## Reconocimientos
- Instituto Industrial Luis A. Huergo, Buenos Aires.

**Abreviaturas:** AM: Modulación de Amplitud. FM: Modulación de Frecuencia. PM: Modulación de Fase. QAM: Modulación de Amplitud en Cuadratura.

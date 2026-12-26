# Modulación digital

**Descripción Breve:** Unidad completa de cinco clases preparada en 2026, desde el concepto de bit y símbolo hasta 64-QAM. Cada clase tiene un apunte para el docente y una presentación con simulaciones animadas. Una guía con 20 ejercicios resueltos cierra la unidad.

![Animación de los mismos bits en ASK, FSK y PSK](Images/ESP_ASK_FSK_PSK.gif)

---

## Tabla de Contenidos
1. [Contenido](#contenido)
2. [Estructura de las clases](#estructura-de-las-clases)
3. [Simulaciones](#simulaciones)
4. [Instalación y Uso](#instalación-y-uso)
5. [Problemas Comunes](#problemas-comunes)
6. [Fuentes De Consulta](#fuentes-de-consulta)
7. [Contribución](#contribución)
8. [Licencia](#licencia)
9. [Autores](#autores)
10. [Reconocimientos](#reconocimientos)

---

## Contenido

| Clase | Apunte | Presentación | Temas |
| :--- | :--- | :--- | :--- |
| 1 | [PDF](Class_Notes/ESP_Class_1_From_Bits_to_the_Carrier.pdf), [Word](Class_Notes/ESP_Class_1_From_Bits_to_the_Carrier.docx) | [PDF](Slides/ESP_Class_1_From_Bits_to_the_Carrier_Slides.pdf), [PowerPoint](Slides/ESP_Class_1_From_Bits_to_the_Carrier_Slides.pptx) | Bit, símbolo y baudio, constelaciones, ancho de banda, filtro de coseno realzado y eficiencia espectral |
| 2 | [PDF](Class_Notes/ESP_Class_2_OOK_BPSK_DPSK.pdf), [Word](Class_Notes/ESP_Class_2_OOK_BPSK_DPSK.docx) | [PDF](Slides/ESP_Class_2_OOK_BPSK_DPSK_Slides.pdf), [PowerPoint](Slides/ESP_Class_2_OOK_BPSK_DPSK_Slides.pptx) | OOK, BPSK y DPSK, filtro acoplado y lazo de Costas |
| 3 | [PDF](Class_Notes/ESP_Class_3_FSK_MSK_GMSK.pdf), [Word](Class_Notes/ESP_Class_3_FSK_MSK_GMSK.docx) | [PDF](Slides/ESP_Class_3_FSK_MSK_GMSK_Slides.pdf), [PowerPoint](Slides/ESP_Class_3_FSK_MSK_GMSK_Slides.pptx) | FSK, ortogonalidad, ancho de banda de Carson, MSK y GMSK |
| 4 | [PDF](Class_Notes/ESP_Class_4_QPSK_MPSK.pdf), [Word](Class_Notes/ESP_Class_4_QPSK_MPSK.docx) | [PDF](Slides/ESP_Class_4_QPSK_MPSK_Slides.pdf), [PowerPoint](Slides/ESP_Class_4_QPSK_MPSK_Slides.pptx) | Modulador I/Q, QPSK, 8-PSK, código Gray, ruido, OQPSK y π/4-QPSK |
| 5 | [PDF](Class_Notes/ESP_Class_5_QAM_and_Comparison.pdf), [Word](Class_Notes/ESP_Class_5_QAM_and_Comparison.docx) | [PDF](Slides/ESP_Class_5_QAM_and_Comparison_Slides.pdf), [PowerPoint](Slides/ESP_Class_5_QAM_and_Comparison_Slides.pptx) | 16-QAM, 64-QAM, factor de cresta, límite de Shannon y tabla comparativa |

La [guía de ejercicios](ESP_Digital_Modulation_Exercise_Guide_Solved.pdf) ([Word](ESP_Digital_Modulation_Exercise_Guide_Solved.docx)) tiene un formulario, 20 ejercicios, 10 preguntas de verdadero o falso, las respuestas y las resoluciones paso a paso.

---

## Estructura de las clases

Cada apunte incluye:

- Objetivos y un plan sugerido de 2 horas, con cambios para clases de 1 h 30 y de 2 h 30.
- Teoría con fórmulas, figuras, errores típicos y notas para el docente.
- Cuatro ejemplos resueltos, por ejemplo el módem Bell 202, GMSK en GSM y un transponder satelital.
- Tabla de resumen, preguntas para hacer en clase y ocho preguntas de opción múltiple con sus respuestas.

---

## Simulaciones

Las presentaciones incluyen siete animaciones. Esta baja la relación señal a ruido de 28 dB a 6 dB con la misma potencia media: 16-QAM es la primera en fallar, y QPSK la última.

![Efecto del ruido en QPSK, 8-PSK y 16-QAM](Images/ESP_Noise_And_Constellations.gif)

Esta cambia el factor de roll-off r del filtro de coseno realzado. El ancho de banda crece con r, y el pulso siempre cruza por cero en los instantes de los otros símbolos.

![Filtro de coseno realzado y su pulso](Images/ESP_Raised_Cosine_Filter.gif)

---

## Instalación y Uso

**Requisitos Previos:**

- Un lector de PDF. Microsoft Word o LibreOffice solo para editar los archivos `.docx`.
- PowerPoint para ver las animaciones, en modo presentación.

1. Clonar el repositorio:

```bash
git clone https://github.com/FacundoCostarelli/TechnicianHighSchool_Teacher_Projects.git
cd "TechnicianHighSchool_Teacher_Projects/Communication_Systems/Digital_Modulation"
```

2. Seguir las clases en orden: leer el apunte y después abrir la presentación de la misma clase.
3. Resolver los ejercicios de la guía que corresponden a cada clase, y verificarlos con las respuestas de la parte B.

---

## Problemas Comunes
1. **Las animaciones no se mueven en los PDF:** abrir la versión de PowerPoint.
2. **Algunos números de diapositiva se refieren a una presentación de Doallo:** pertenece a su autor y no está incluida.
3. **Cada documento tiene dos versiones:** los archivos que empiezan con `ESP_` están en español y los que empiezan con `ENG_` están en inglés. La versión en español es la original.

---

## Fuentes De Consulta
- Couch, L. *Sistemas de comunicación digitales y analógicos*.
- Doallo: diapositivas sobre modulación digital.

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

**Abreviaturas:** ASK: Modulación por Desplazamiento de Amplitud. FSK: Modulación por Desplazamiento de Frecuencia. PSK: Modulación por Desplazamiento de Fase. QAM: Modulación de Amplitud en Cuadratura. OOK: Modulación por Encendido y Apagado. MSK: Modulación por Desplazamiento Mínimo.

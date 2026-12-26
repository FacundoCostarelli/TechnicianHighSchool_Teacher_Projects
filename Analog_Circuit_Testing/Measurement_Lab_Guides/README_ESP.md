# Guías de laboratorio de mediciones

**Descripción Breve:** Guías de laboratorio de la materia Análisis y Mediciones de Ensayos de Circuitos Electrónicos Analógicos (AMESEA): uso de multímetros, teoremas de circuitos, voltímetros de alterna y osciloscopios, con tablas de medición para completar.

![Banco de medición de voltímetros de alterna](Images/ESP_AC_Voltmeter_Bench.png)

---

## Tabla de Contenidos
1. [Guías](#guías)
2. [Instalación y Uso](#instalación-y-uso)
3. [Problemas Comunes](#problemas-comunes)
4. [Fuentes De Consulta](#fuentes-de-consulta)
5. [Contribución](#contribución)
6. [Licencia](#licencia)
7. [Autores](#autores)
8. [Reconocimientos](#reconocimientos)

---

## Guías

| Guía | Contenido |
| :--- | :--- |
| [TP1_TP2_Ohm_Law_And_Meters](ESP_TP1_TP2_Ohm_Law_And_Meters.pdf) | Ley de Ohm, leyes de Kirchhoff y uso de voltímetro y amperímetro |
| [TP3_Circuit_Theorems](ESP_TP3_Circuit_Theorems.pdf) | Superposición, Thévenin, Norton y máxima transferencia de potencia |
| [TP4_AC_Voltmeters](ESP_TP4_AC_Voltmeters.pdf) | Voltímetro digital comparado con True RMS en ondas senoidal, cuadrada y triangular, y respuesta en frecuencia de 10 Hz a 10 kHz |
| [AC_Voltmeters_Theory_And_Solved_Exercise](ESP_AC_Voltmeters_Theory_And_Solved_Exercise.pdf) | Cómo funcionan los voltímetros de valor medio, True RMS y analógicos, paso a paso, con un ejercicio resuelto |
| [TP3_TP4_Calculated_Values](ESP_TP3_TP4_Calculated_Values.pdf) | Valores calculados para comparar con las mediciones de las guías 3 y 4 |
| [TP5_Oscilloscopes](ESP_TP5_Oscilloscopes.pdf) | Tiempo de crecimiento, ancho de banda y puntas ×1 y ×10 |

---

## Instalación y Uso

**Requisitos Previos:**

- Un lector de PDF. Microsoft Word o LibreOffice solo para editar los archivos `.docx`.
- Fuente de continua, generador de funciones, multímetros digital y True RMS, frecuencímetro y osciloscopio con puntas.

1. Clonar el repositorio:

```bash
git clone https://github.com/FacundoCostarelli/TechnicianHighSchool_Teacher_Projects.git
cd "TechnicianHighSchool_Teacher_Projects/Analog_Circuit_Testing/Measurement_Lab_Guides"
```

2. Imprimir la guía y completar sus tablas durante la medición.

---

## Problemas Comunes
1. **El multímetro común mide mal las ondas no senoidales:** mide el valor medio y supone una senoidal. Es lo que demuestra la guía 4.
2. **Los flancos se ven redondeados con la punta ×10:** compensar la punta antes de medir.
3. **Cada documento tiene dos versiones:** los archivos que empiezan con `ESP_` están en español y los que empiezan con `ENG_` están en inglés. La versión en español es la original.

---

## Fuentes De Consulta
- Manuales de los instrumentos del laboratorio.

---

## Contribución
Toda colaboración es bienvenida: realizá un fork del repositorio, creá una rama, hacé commit de los cambios y abrí un pull request que los describa.

---

## Licencia
Este proyecto está licenciado bajo la Licencia Pública General GNU v3.0. Ver el archivo [LICENSE](../../LICENSE).

---

## Autores
- Ing. y Prof. Adrián Darío Rosa
- Ing. y Prof. Facundo Costarelli: docente de AMESEA en 2025

---

## Reconocimientos
- Instituto Industrial Luis A. Huergo, Buenos Aires.

**Abreviaturas:** RMS: valor eficaz (Root Mean Square). True RMS: valor eficaz verdadero.

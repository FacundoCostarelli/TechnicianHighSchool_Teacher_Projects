# Laboratorio de modulador AM de bajo nivel

**Descripción Breve:** Trabajo de laboratorio para diseñar, simular, armar y medir un modulador de AM de bajo nivel con un transistor. Un oscilador Colpitts genera la portadora y la señal de audio la modula. Versiones de 2022 a 2026.

![Modulador AM Colpitts y salida simulada](Images/Colpitts_AM_Modulator.png)

---

## Tabla de Contenidos
1. [Circuito](#circuito)
2. [Consignas](#consignas)
3. [Instalación y Uso](#instalación-y-uso)
4. [Problemas Comunes](#problemas-comunes)
5. [Fuentes De Consulta](#fuentes-de-consulta)
6. [Contribución](#contribución)
7. [Licencia](#licencia)
8. [Autores](#autores)
9. [Reconocimientos](#reconocimientos)

---

## Circuito

- Transistor 2N2222 con fuente de 12 V, resistencia de emisor de 1,2 kΩ y corriente de colector de unos 5 mA.
- Tanque LC con capacitor dividido, cuya frecuencia es f ≈ 1 / (2π·√(L·Cs)), con Cs = C1·C2 / (C1 + C2).
- Capacitor de salida de 1 µF y carga de 1 kΩ.
- Cada grupo diseña el tanque para su propia portadora: 550 kHz, 800 kHz, 1 MHz o 1,5 MHz en 2026, con L = 10 µH.

---

## Consignas

1. Diseñar el oscilador y medir amplitud y frecuencia de la portadora.
2. Agregar la señal modulante y obtener el índice de modulación con la forma de onda y con el diagrama trapezoidal (modo X-Y).
3. En la versión de 2022, reemplazar el generador por un micrófono con su preamplificador con BC548.

| Archivo | Contenido |
| :--- | :--- |
| [TP2_2nd_Term_2022](ESP_TP2_2nd_Term_2022.pdf) | Versión con micrófono |
| [TP2_2nd_Term_2023_2025](ESP_TP2_2nd_Term_2023_2025.pdf) | Versión usada de 2023 a 2025 |
| [TP3_2026_Low_Level_AM_Modulator](ESP_TP3_2026_Low_Level_AM_Modulator.pdf) | Versión ampliada, con teoría de osciladores |
| [Schematics](Schematics) | Circuito con y sin micrófono |
| [Simulation](Simulation) | Plantilla de LTspice |
| [Resultados de laboratorio](../Lab_Results_2025_2026/README_ESP.md) | Lo que obtuvieron los grupos en 2025 y 2026 |

![Modulador con micrófono](Images/ESP_Colpitts_With_Microphone.png)

---

## Instalación y Uso

**Requisitos Previos:**

- Un lector de PDF. Microsoft Word o LibreOffice solo para editar los archivos `.docx`.
- LTspice para abrir los archivos `.asc`.
- Generador de funciones y osciloscopio con modo X-Y para el laboratorio.

1. Clonar el repositorio:

```bash
git clone https://github.com/FacundoCostarelli/TechnicianHighSchool_Teacher_Projects.git
cd "TechnicianHighSchool_Teacher_Projects/Communication_Systems/AM_Modulator_Lab"
```

2. Abrir el PDF del trabajo, o la versión `.docx` para adaptarlo.
3. Abrir `Simulation/BJT_NPN_AM_Modulator.asc` en LTspice y completar los valores de los componentes con el diseño propio.

---

## Problemas Comunes
1. **La simulación no corre tal como está publicada:** los valores están vacíos a propósito, porque los calcula el estudiante.
2. **El oscilador no arranca en LTspice:** darle una perturbación inicial, por ejemplo con una fuente que suba desde cero.
3. **La frecuencia es menor que la calculada:** el protoboard y el transistor agregan capacidad al tanque.
4. **Cada documento tiene dos versiones:** los archivos que empiezan con `ESP_` están en español y los que empiezan con `ENG_` están en inglés. La versión en español es la original.

---

## Fuentes De Consulta
- Lectura sugerida: Tomasi, W. *Sistemas de comunicaciones electrónicas*.
- Hojas de datos del 2N2222 y del BC548.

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

**Abreviaturas:** AM: Modulación de Amplitud. LC: inductor-capacitor.

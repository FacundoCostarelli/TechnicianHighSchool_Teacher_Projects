# Laboratorio de filtros

**Descripción Breve:** Trabajos de laboratorio para diseñar, simular, armar y medir filtros pasivos y activos, y trazar su respuesta en frecuencia. Cada grupo recibe su tipo de filtro, frecuencia de corte y señales de prueba.

![Bancos de medición de los filtros pasa bajos y pasa altos](Images/ESP_Filter_Test_Benches.png)

---

## Tabla de Contenidos
1. [Filtros pasivos](#filtros-pasivos)
2. [Filtros activos](#filtros-activos)
3. [Simulación](#simulación)
4. [Instalación y Uso](#instalación-y-uso)
5. [Problemas Comunes](#problemas-comunes)
6. [Fuentes De Consulta](#fuentes-de-consulta)
7. [Contribución](#contribución)
8. [Licencia](#licencia)
9. [Autores](#autores)
10. [Reconocimientos](#reconocimientos)

---

## Filtros pasivos

Diseñar un filtro RC, simularlo en LTspice, armarlo y comparar los valores calculados, simulados y medidos. La frecuencia de corte es fc = 1 / (2π·R·C).

| Grupo | Filtro | Corte | Onda cuadrada |
| :---: | :--- | :---: | :--- |
| [1](Passive_Filters/Group_Data/ESP_Group_1.pdf) | Pasa bajos | 5 kHz | 4 y 10 kHz |
| [2](Passive_Filters/Group_Data/ESP_Group_2.pdf) | Pasa altos | 5 kHz | 0,5 y 10 kHz |
| [3](Passive_Filters/Group_Data/ESP_Group_3.pdf) | Pasa bajos | 10 kHz | 1 y 15 kHz |
| [4](Passive_Filters/Group_Data/ESP_Group_4.pdf) | Pasa altos | 10 kHz | 1 y 20 kHz |

Lo que midieron los grupos de 2025 está en [Resultados de laboratorio](../Lab_Results_2025_2026/README_ESP.md).

- [TP2_2023](Passive_Filters/ESP_TP2_2023.pdf) y [TP2_2026_Assignment](Passive_Filters/ESP_TP2_2026_Assignment.pdf): dos versiones de la consigna.
- [Simulation_Report_Guidelines](Passive_Filters/ESP_Simulation_Report_Guidelines.pdf): pautas para presentar el informe de simulación.
- [Square_Wave_Response_Slides](Passive_Filters/ESP_Square_Wave_Response_Slides.pdf): fotografías del osciloscopio de los dos filtros con entradas cuadradas por debajo y por encima de la frecuencia de corte.

---

## Filtros activos

[TP2_2024_Active_Filters](Active_Filters/ESP_TP2_2024_Active_Filters.pdf): diseño de un filtro activo con la ganancia, frecuencia de corte y tipo dados a cada grupo, armado en protoboard, medición y curva del módulo en dB sobre eje logarítmico.

---

## Simulación

[Band_Pass_Frequency_Response.asc](Simulation/Band_Pass_Frequency_Response.asc): ejemplo en LTspice de una red RC pasa banda (100 nF, 5,6 kΩ, 47 kΩ, 1 nF) excitada por una onda cuadrada de ±5 V con período de 2 ms.

Videos tutoriales grabados para este laboratorio:

- [Tutorial básico de LTspice: respuesta en frecuencia](https://youtu.be/Yu4wT1yEgn0) · [subtítulos en español](Subtitles/ESP_LTspice_1_Frequency_Response.srt)
- [Tutorial básico de LTspice: respuesta de salida con entrada senoidal](https://youtu.be/x3BXIxUsyPs) · [subtítulos en español](Subtitles/ESP_LTspice_2_Sine_Input.srt)
- [Tutorial básico de LTspice: respuesta de salida con entrada cuadrada](https://youtu.be/6d8fu5c9unA) · [subtítulos en español](Subtitles/ESP_LTspice_3_Square_Input.srt)

El audio está en español. También hay [subtítulos en inglés](Subtitles).

---

## Instalación y Uso

**Requisitos Previos:**

- Un lector de PDF. Microsoft Word o LibreOffice solo para editar los archivos `.docx`.
- LTspice para abrir los archivos `.asc`.
- Generador de funciones, osciloscopio de dos canales y frecuencímetro para el laboratorio.

1. Clonar el repositorio:

```bash
git clone https://github.com/FacundoCostarelli/TechnicianHighSchool_Teacher_Projects.git
cd "TechnicianHighSchool_Teacher_Projects/Communication_Systems/Filters_Lab"
```

2. Abrir el PDF del trabajo, o la versión `.docx` para adaptarlo.
3. Abrir el archivo `.asc` en LTspice y ejecutarlo.

---

## Problemas Comunes
1. **El ejemplo muestra una respuesta temporal:** está configurado como análisis transitorio (`.tran 10ms`). Para el diagrama de Bode, reemplazar esa directiva por un análisis `.ac`. La fuente ya tiene definida su amplitud AC.
2. **El corte medido no coincide con el calculado:** usar el valor real de los componentes y considerar la resistencia de salida del generador.
3. **Cada documento tiene dos versiones:** los archivos que empiezan con `ESP_` están en español y los que empiezan con `ENG_` están en inglés. La versión en español es la original.

---

## Fuentes De Consulta
- Ayuda de LTspice, Analog Devices.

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

**Abreviaturas:** AC: Corriente Alterna. fc: frecuencia de corte. RC: resistencia-capacitor.

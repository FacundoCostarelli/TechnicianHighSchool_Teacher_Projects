# Proyectos docentes en la escuela técnica

[English](README.md) | **Español**

Apuntes de clase, trabajos prácticos, guías de laboratorio, ejercicios y resoluciones usados como docente de electrónica en el Instituto Industrial Luis A. Huergo (Buenos Aires, Argentina), en las materias Sistemas de Comunicaciones y Análisis y Mediciones de Ensayos de Circuitos Electrónicos Analógicos (AMESEA). Cada carpeta tiene su propia documentación, y cada documento está en español (`ESP_`, el original) y en inglés (`ENG_`).

---

## Proyectos

### Sistemas de Comunicaciones

| Proyecto | Descripción | Herramientas |
| :--- | :--- | :--- |
| [Guía oficial 2027](Communication_Systems/Official_Guide_2027/README_ESP.md) | Curso completo en diez capítulos: teoría interactiva con animaciones, 105 ejercicios con respuestas y resoluciones, otros 95 para trabajo grupal, presentaciones y resúmenes docentes | HTML, PowerPoint, Word, PDF |
| [Evaluaciones 2026](Communication_Systems/Assessments_2026/README_ESP.md) | Índice de los exámenes y trabajos prácticos de 2026, con resoluciones | Word, PDF |
| [Apuntes de clase 2026](Communication_Systems/Class_Notes_2026/README_ESP.md) | Teoría, ejemplos resueltos y ejercicios de todo el curso, clase por clase | Word, PDF |
| [Apuntes de teoría](Communication_Systems/Theory_Notes/README_ESP.md) | Señales, ruido, antenas, AM, BLU, FM y transistores, de Adrián Darío Rosa | PDF |
| [Decibeles, ruido y radioenlaces](Communication_Systems/Decibels_Noise_And_Radio_Links/README_ESP.md) | Balances de potencia, índice de ruido y relación señal a ruido, 2022 a 2026 | Word, PDF |
| [Análisis de Fourier](Communication_Systems/Fourier_Analysis/README_ESP.md) | Series, transformada y espectro de potencia, con parciales | Word, PDF |
| [Laboratorio de filtros](Communication_Systems/Filters_Lab/README_ESP.md) | Filtros pasivos y activos: diseño, simulación y medición | LTspice |
| [Teoría de modulación AM](Communication_Systems/AM_Modulation_Theory/README_ESP.md) | Parciales, trabajos y resoluciones: índice de modulación, espectro, potencia y receptores | Word, PDF |
| [Laboratorio de modulador AM](Communication_Systems/AM_Modulator_Lab/README_ESP.md) | Modulador de bajo nivel con oscilador Colpitts | LTspice |
| [FM, PM y receptor superheterodino](Communication_Systems/FM_PM_And_Superheterodyne_Receiver/README_ESP.md) | Unidad completa con guías resueltas, modelos de práctica y exámenes | Word, PDF |
| [Modulación digital](Communication_Systems/Digital_Modulation/README_ESP.md) | Cinco clases con apunte y presentación, y 20 ejercicios resueltos | Word, PowerPoint |
| [Resultados de laboratorio 2025 y 2026](Communication_Systems/Lab_Results_2025_2026/README_ESP.md) | Mediciones, formas de onda y placas de los laboratorios de filtros y AM | CSV |

### Ensayos de circuitos analógicos (AMESEA)

| Proyecto | Descripción | Herramientas |
| :--- | :--- | :--- |
| [Apuntes de teoría](Analog_Circuit_Testing/Theory_Notes/README_ESP.md) | Circuitos, magnetismo, corriente alterna y resonancia, de Adrián Darío Rosa | PDF |
| [Guías de laboratorio de mediciones](Analog_Circuit_Testing/Measurement_Lab_Guides/README_ESP.md) | Multímetros, teoremas de circuitos, voltímetros de alterna y osciloscopios | Word, PDF |
| [Análisis de circuitos](Analog_Circuit_Testing/Circuit_Analysis/README_ESP.md) | Redes de resistencias, nodos, superposición, capacitores y alterna | PDF |
| [Exámenes](Analog_Circuit_Testing/Exams/README_ESP.md) | Exámenes de 2024 y 2025, varios con resolución | Word, PDF |

---

## Primeros Pasos
```bash
git clone https://github.com/FacundoCostarelli/TechnicianHighSchool_Teacher_Projects.git
```
Para descargar una sola carpeta:

```bash
git clone --filter=blob:none --sparse https://github.com/FacundoCostarelli/TechnicianHighSchool_Teacher_Projects.git
cd TechnicianHighSchool_Teacher_Projects
git sparse-checkout set "Communication_Systems/AM_Modulator_Lab"
```
En Windows, algunas rutas son largas. Si el checkout falla, ejecutar antes `git config --global core.longpaths true`.

---

## Sobre el material
Se publican apuntes de clase, consignas, ejercicios, resoluciones y un [resumen de resultados de laboratorio](Communication_Systems/Lab_Results_2025_2026/README_ESP.md). El resumen usa mediciones y fotografías recortadas de los trabajos de los estudiantes, sin identificarlos. El repositorio no contiene nombres, caras, informes completos ni calificaciones de estudiantes.

---

## Licencia
Licenciado bajo la [Licencia Pública General GNU v3.0](LICENSE), salvo el material de terceros (apuntes de teoría de Adrián Darío Rosa, figuras de libros, logo de la escuela, fotografías tomadas por estudiantes), que conserva sus propios términos.

---

## Autor
Ing. y Prof. Facundo Costarelli, docente de electrónica: Sistemas de Comunicaciones desde 2022, y AMESEA en 2025. Varios trabajos fueron escritos por otros docentes de la escuela o junto con ellos: Ing. y Prof. Adrián Darío Rosa (Sistemas de Comunicaciones en 2021, 2022, 2023 y 2024), Ing. y Prof. Carolina Castiglione (2025) e Ing. y Prof. Germán Lenne (2026). Los autores figuran en cada carpeta.

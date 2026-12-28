# Technical High School Teaching Projects

**English** | [Español](README_ESP.md)

Class notes, assignments, laboratory guides, exercises and solutions used as an electronics teacher at Instituto Industrial Luis A. Huergo (Buenos Aires, Argentina), in the courses Communication Systems and Analog Electronic Circuit Analysis, Measurement and Testing (AMESEA). Every folder has its own documentation, and every document has an English version (`ENG_`) and the original in Spanish (`ESP_`).

---

## Projects

### Communication Systems

| Project | Description | Tools |
| :--- | :--- | :--- |
| [Official guide 2027](Communication_Systems/Official_Guide_2027/README_ENG.md) | Full course in ten chapters: interactive theory with animations, 105 exercises with answers and solutions, 95 more for group work, slides and teacher summaries | HTML, PowerPoint, Word, PDF |
| [Assessments 2026](Communication_Systems/Assessments_2026/README_ENG.md) | Index of the 2026 exams and assignments, with solutions | Word, PDF |
| [Class notes 2026](Communication_Systems/Class_Notes_2026/README_ENG.md) | Theory, solved examples and exercises of the whole course, class by class | Word, PDF |
| [Theory notes](Communication_Systems/Theory_Notes/README_ENG.md) | Signals, noise, antennas, AM, SSB, FM and transistors, by Adrián Darío Rosa | PDF |
| [Decibels, noise and radio links](Communication_Systems/Decibels_Noise_And_Radio_Links/README_ENG.md) | Power budgets, noise figure and signal-to-noise ratio, 2022 to 2026 | Word, PDF |
| [Fourier analysis](Communication_Systems/Fourier_Analysis/README_ENG.md) | Series, transform and power spectrum, with midterm exams | Word, PDF |
| [Filters lab](Communication_Systems/Filters_Lab/README_ENG.md) | Passive and active filters: design, simulation and measurement | LTspice |
| [AM modulation theory](Communication_Systems/AM_Modulation_Theory/README_ENG.md) | Midterm exams, assignments and solutions: modulation index, spectrum, power and receivers | Word, PDF |
| [AM modulator lab](Communication_Systems/AM_Modulator_Lab/README_ENG.md) | Low-level modulator with Colpitts oscillator | LTspice |
| [FM, PM and superheterodyne receiver](Communication_Systems/FM_PM_And_Superheterodyne_Receiver/README_ENG.md) | Complete unit with solved guides, practice models and exams | Word, PDF |
| [Digital modulation](Communication_Systems/Digital_Modulation/README_ENG.md) | Five classes with notes and slides, and 20 solved exercises | Word, PowerPoint |
| [Lab results 2025 and 2026](Communication_Systems/Lab_Results_2025_2026/README_ENG.md) | Measurements, waveforms and boards of the filter and AM labs | CSV |

### Analog circuit testing (AMESEA)

| Project | Description | Tools |
| :--- | :--- | :--- |
| [Theory notes](Analog_Circuit_Testing/Theory_Notes/README_ENG.md) | Circuits, magnetism, alternating current and resonance, by Adrián Darío Rosa | PDF |
| [Measurement lab guides](Analog_Circuit_Testing/Measurement_Lab_Guides/README_ENG.md) | Multimeters, circuit theorems, AC voltmeters and oscilloscopes | Word, PDF |
| [Circuit analysis](Analog_Circuit_Testing/Circuit_Analysis/README_ENG.md) | Resistor networks, nodes, superposition, capacitors and AC | PDF |
| [Exams](Analog_Circuit_Testing/Exams/README_ENG.md) | Exams from 2024 and 2025, several with solutions | Word, PDF |

---

## Getting Started
```bash
git clone https://github.com/FacundoCostarelli/TechnicianHighSchool_Teacher_Projects.git
```
To download only one folder:

```bash
git clone --filter=blob:none --sparse https://github.com/FacundoCostarelli/TechnicianHighSchool_Teacher_Projects.git
cd TechnicianHighSchool_Teacher_Projects
git sparse-checkout set "Communication_Systems/AM_Modulator_Lab"
```
On Windows, some paths are long. If the checkout fails, run `git config --global core.longpaths true` first.

---

## About the material
Class notes, assignments, exercises, solutions and a [summary of lab results](Communication_Systems/Lab_Results_2025_2026/README_ENG.md) are published. The summary uses measurements and cropped photographs from the students' work, without identifying them. The repository contains no student names, faces, full reports or grades.

---

## License
Licensed under the [GNU General Public License v3.0](LICENSE), except for third-party material (theory notes by Adrián Darío Rosa, figures from books, school logo, photographs taken by students), which keeps its own terms.

---

## Author
Eng. and Prof. Facundo Costarelli, electronics teacher: Communication Systems since 2022, and AMESEA in 2025. Several assignments were written by or together with other teachers of the school: Eng. and Prof. Adrián Darío Rosa (Communication Systems in 2021, 2022, 2023 and 2024), Eng. and Prof. Carolina Castiglione (2025) and Eng. and Prof. Germán Lenne (2026). The authors are named in each folder.

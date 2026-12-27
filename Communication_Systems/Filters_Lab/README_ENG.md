# Filters Lab

**Brief Description:** Laboratory assignments to design, simulate, build and measure passive and active filters, and to plot their frequency response. Each group receives its own filter type, cutoff frequency and test signals.

![Test benches for the low-pass and high-pass filters](Images/ENG_Filter_Test_Benches.png)

---

## Table of Contents
1. [Passive filters](#passive-filters)
2. [Active filters](#active-filters)
3. [Simulation](#simulation)
4. [Installation and Usage](#installation-and-usage)
5. [Common Issues](#common-issues)
6. [References](#references)
7. [Contribution](#contribution)
8. [License](#license)
9. [Authors](#authors)
10. [Acknowledgments](#acknowledgments)

---

## Passive filters

Design an RC filter, simulate it in LTspice, build it and compare calculated, simulated and measured values. The cutoff frequency is fc = 1 / (2π·R·C).

| Group | Filter | Cutoff | Square wave |
| :---: | :--- | :---: | :--- |
| [1](Passive_Filters/Group_Data/ENG_Group_1.pdf) | Low-pass | 5 kHz | 4 and 10 kHz |
| [2](Passive_Filters/Group_Data/ENG_Group_2.pdf) | High-pass | 5 kHz | 0.5 and 10 kHz |
| [3](Passive_Filters/Group_Data/ENG_Group_3.pdf) | Low-pass | 10 kHz | 1 and 15 kHz |
| [4](Passive_Filters/Group_Data/ENG_Group_4.pdf) | High-pass | 10 kHz | 1 and 20 kHz |

What the 2025 groups measured is in [Lab results](../Lab_Results_2025_2026/README_ENG.md).

- [TP2_2023](Passive_Filters/ENG_TP2_2023.pdf) and [TP2_2026_Assignment](Passive_Filters/ENG_TP2_2026_Assignment.pdf): two versions of the assignment.
- [Simulation_Report_Guidelines](Passive_Filters/ENG_Simulation_Report_Guidelines.pdf): how to present the simulation report.
- [Square_Wave_Response_Slides](Passive_Filters/ENG_Square_Wave_Response_Slides.pdf): oscilloscope photographs of both filters with square-wave inputs below and above the cutoff frequency.

---

## Active filters

[TP2_2024_Active_Filters](Active_Filters/ENG_TP2_2024_Active_Filters.pdf): design of an active filter with the gain, cutoff frequency and type given to each group, assembly on a breadboard, measurement and magnitude plot in dB on a logarithmic axis.

---

## Simulation

[Band_Pass_Frequency_Response.asc](Simulation/Band_Pass_Frequency_Response.asc): LTspice example of a band-pass RC network (100 nF, 5.6 kΩ, 47 kΩ, 1 nF) driven by a ±5 V square wave with a period of 2 ms.

Video tutorials recorded for this lab (in Spanish):

- [Basic LTspice tutorial: frequency response](https://youtu.be/Yu4wT1yEgn0) · [English subtitles](Subtitles/ENG_LTspice_1_Frequency_Response.srt)
- [Basic LTspice tutorial: output response to a sine input](https://youtu.be/x3BXIxUsyPs) · [English subtitles](Subtitles/ENG_LTspice_2_Sine_Input.srt)
- [Basic LTspice tutorial: output response to a square input](https://youtu.be/6d8fu5c9unA) · [English subtitles](Subtitles/ENG_LTspice_3_Square_Input.srt)

The audio is in Spanish.

---

## Installation and Usage

**Prerequisites:**

- A PDF reader. Microsoft Word or LibreOffice only to edit the `.docx` files.
- LTspice to open the `.asc` files.
- Function generator, two-channel oscilloscope and frequency counter for the laboratory.

1. Clone the repository:

```bash
git clone https://github.com/FacundoCostarelli/TechnicianHighSchool_Teacher_Projects.git
cd "TechnicianHighSchool_Teacher_Projects/Communication_Systems/Filters_Lab"
```

2. Open the PDF of the assignment, or the `.docx` version to adapt it.
3. Open the `.asc` file in LTspice and run it.

---

## Common Issues
1. **The example shows a time response:** it is set up as a transient analysis (`.tran 10ms`). For the Bode plot, replace that directive with an `.ac` analysis. The source already has its AC amplitude set.
2. **The measured cutoff differs from the calculated one:** use the real value of the components and consider the output resistance of the generator.
3. **Each document has two versions:** files that start with `ENG_` are in English and files that start with `ESP_` are in Spanish. The Spanish version is the original; if something is not clear in the translation, check it there.

---

## References
- LTspice help, Analog Devices.

---

## Contribution
Contributions are welcome: fork the repository, create a branch, commit your changes and open a pull request describing them.

---

## License
This project is licensed under the GNU General Public License v3.0. See the [LICENSE](../../LICENSE) file.

---

## Authors
- Eng. and Prof. Facundo Costarelli: teacher of Communication Systems since 2022
- Eng. and Prof. Adrián Darío Rosa: teacher of Communication Systems in 2021, 2022, 2023 and 2024
- Eng. and Prof. Carolina Castiglione: teacher of Communication Systems in 2025
- Eng. and Prof. Germán Lenne: teacher of Communication Systems in 2026

---

## Acknowledgments
- Instituto Industrial Luis A. Huergo, Buenos Aires.

**Abbreviations:** AC: Alternating Current. fc: cutoff frequency. RC: resistor-capacitor.

# Measurement Lab Guides

**Brief Description:** Laboratory guides of the course Analog Electronic Circuit Analysis, Measurement and Testing (AMESEA): use of multimeters, circuit theorems, AC voltmeters and oscilloscopes, with measurement tables to complete.

![AC voltmeter test bench](Images/ENG_AC_Voltmeter_Bench.png)

---

## Table of Contents
1. [Guides](#guides)
2. [Installation and Usage](#installation-and-usage)
3. [Common Issues](#common-issues)
4. [References](#references)
5. [Contribution](#contribution)
6. [License](#license)
7. [Authors](#authors)
8. [Acknowledgments](#acknowledgments)

---

## Guides

| Guide | Content |
| :--- | :--- |
| [TP1_TP2_Ohm_Law_And_Meters](ENG_TP1_TP2_Ohm_Law_And_Meters.pdf) | Ohm's law, Kirchhoff's laws and use of voltmeter and ammeter |
| [TP3_Circuit_Theorems](ENG_TP3_Circuit_Theorems.pdf) | Superposition, Thévenin, Norton and maximum power transfer |
| [TP4_AC_Voltmeters](ENG_TP4_AC_Voltmeters.pdf) | Digital voltmeter compared with True RMS for sine, square and triangular waves, and frequency response from 10 Hz to 10 kHz |
| [AC_Voltmeters_Theory_And_Solved_Exercise](ENG_AC_Voltmeters_Theory_And_Solved_Exercise.pdf) | How average-responding, True RMS and analog voltmeters work, step by step, with a solved exercise |
| [TP3_TP4_Calculated_Values](ENG_TP3_TP4_Calculated_Values.pdf) | Calculated values to compare with the measurements of guides 3 and 4 |
| [TP5_Oscilloscopes](ENG_TP5_Oscilloscopes.pdf) | Rise time, bandwidth and ×1 and ×10 probes |

---

## Installation and Usage

**Prerequisites:**

- A PDF reader. Microsoft Word or LibreOffice only to edit the `.docx` files.
- DC supply, function generator, digital and True RMS multimeters, frequency counter and oscilloscope with probes.

1. Clone the repository:

```bash
git clone https://github.com/FacundoCostarelli/TechnicianHighSchool_Teacher_Projects.git
cd "TechnicianHighSchool_Teacher_Projects/Analog_Circuit_Testing/Measurement_Lab_Guides"
```

2. Print the guide and complete its tables during the measurement.

---

## Common Issues
1. **The common multimeter reads non-sinusoidal waves wrongly:** it measures the average and assumes a sine wave. That is what guide 4 demonstrates.
2. **The edges look rounded with the ×10 probe:** compensate the probe before measuring.
3. **Each document has two versions:** files that start with `ENG_` are in English and files that start with `ESP_` are in Spanish. The Spanish version is the original; if something is not clear in the translation, check it there.

---

## References
- Manuals of the laboratory instruments.

---

## Contribution
Contributions are welcome: fork the repository, create a branch, commit your changes and open a pull request describing them.

---

## License
This project is licensed under the GNU General Public License v3.0. See the [LICENSE](../../LICENSE) file.

---

## Authors
- Eng. and Prof. Adrián Darío Rosa
- Eng. and Prof. Facundo Costarelli: teacher of AMESEA in 2025

---

## Acknowledgments
- Instituto Industrial Luis A. Huergo, Buenos Aires.

**Abbreviations:** AC: Alternating Current. DC: Direct Current. RMS: Root Mean Square.

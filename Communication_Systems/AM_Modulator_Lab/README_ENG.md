# Low-Level AM Modulator Lab

**Brief Description:** Laboratory assignment to design, simulate, build and measure a low-level AM modulator with a transistor. A Colpitts oscillator generates the carrier and the audio signal modulates it. Versions from 2022 to 2026.

![Colpitts AM modulator and simulated output](Images/Colpitts_AM_Modulator.png)

---

## Table of Contents
1. [Circuit](#circuit)
2. [Assignments](#assignments)
3. [Installation and Usage](#installation-and-usage)
4. [Common Issues](#common-issues)
5. [References](#references)
6. [Contribution](#contribution)
7. [License](#license)
8. [Authors](#authors)
9. [Acknowledgments](#acknowledgments)

---

## Circuit

- 2N2222 transistor with 12 V supply, 1.2 kΩ emitter resistor and a collector current of about 5 mA.
- LC tank with split capacitor, whose frequency is f ≈ 1 / (2π·√(L·Cs)), with Cs = C1·C2 / (C1 + C2).
- 1 µF output capacitor and 1 kΩ load.
- Each group designs the tank for its own carrier: 550 kHz, 800 kHz, 1 MHz or 1.5 MHz in 2026, with L = 10 µH.

---

## Assignments

1. Design the oscillator and measure the amplitude and frequency of the carrier.
2. Add the modulating signal and obtain the modulation index from the waveform and from the trapezoidal pattern (X-Y mode).
3. In the 2022 version, replace the generator with a microphone and its BC548 preamplifier.

| File | Content |
| :--- | :--- |
| [TP2_2nd_Term_2022](ENG_TP2_2nd_Term_2022.pdf) | Version with microphone |
| [TP2_2nd_Term_2023_2025](ENG_TP2_2nd_Term_2023_2025.pdf) | Version used from 2023 to 2025 |
| [TP3_2026_Low_Level_AM_Modulator](ENG_TP3_2026_Low_Level_AM_Modulator.pdf) | Extended version, with theory about oscillators |
| [Schematics](Schematics) | Circuit with and without microphone |
| [Simulation](Simulation) | LTspice template |
| [Lab results](../Lab_Results_2025_2026/README_ENG.md) | What the groups obtained in 2025 and 2026 |

![Modulator with microphone](Images/ENG_Colpitts_With_Microphone.png)

---

## Installation and Usage

**Prerequisites:**

- A PDF reader. Microsoft Word or LibreOffice only to edit the `.docx` files.
- LTspice to open the `.asc` files.
- Function generator and oscilloscope with X-Y mode for the laboratory.

1. Clone the repository:

```bash
git clone https://github.com/FacundoCostarelli/TechnicianHighSchool_Teacher_Projects.git
cd "TechnicianHighSchool_Teacher_Projects/Communication_Systems/AM_Modulator_Lab"
```

2. Open the PDF of the assignment, or the `.docx` version to adapt it.
3. Open `Simulation/BJT_NPN_AM_Modulator.asc` in LTspice and complete the component values with your design.

---

## Common Issues
1. **The simulation does not run as published:** the values are left blank on purpose, because the student has to calculate them.
2. **The oscillator does not start in LTspice:** give it an initial disturbance, for example with a supply that rises from zero.
3. **The frequency is lower than calculated:** the breadboard and the transistor add capacitance to the tank.
4. **Each document has two versions:** files that start with `ENG_` are in English and files that start with `ESP_` are in Spanish. The Spanish version is the original; if something is not clear in the translation, check it there.

---

## References
- Suggested reading: Tomasi, W. *Electronic Communications Systems*.
- 2N2222 and BC548 datasheets.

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

**Abbreviations:** AM: Amplitude Modulation. LC: inductor-capacitor.

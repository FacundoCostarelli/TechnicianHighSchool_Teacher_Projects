# Lab Results 2025 and 2026

**Brief Description:** Summary of what the students built and measured in the two Communication Systems labs: RC filters (2025) and the low-level AM modulator (2025 and 2026). It contains measurements, oscilloscope screens and boards, without names, faces or grades.

![AM modulator boards built by the students](Images/ENG_AM_Boards.jpg)

---

## Table of Contents
1. [Passive filters, 2025](#passive-filters-2025)
2. [AM modulator, 2025 and 2026](#am-modulator-2025-and-2026)
3. [What Was Learned](#what-was-learned)
4. [Installation and Usage](#installation-and-usage)
5. [Common Issues](#common-issues)
6. [References](#references)
7. [Contribution](#contribution)
8. [License](#license)
9. [Authors](#authors)
10. [Acknowledgments](#acknowledgments)

---

## Passive filters, 2025

Four groups calculated, simulated and measured one RC filter each. The assignment is in [Filters_Lab](../Filters_Lab/README_ENG.md).

![Measured and ideal frequency response of the four filters](Images/ENG_Filter_Frequency_Response.png)

| Filter | Components | Calculated cutoff | Measured cutoff (-3 dB) |
| :--- | :--- | :--- | :--- |
| Low-pass, 5 kHz | 220 Ω + 100 Ω (316 Ω measured), 100 nF | 5.04 kHz | 4.6 kHz |
| Low-pass, 10 kHz | 150 Ω + 10 Ω, 100 nF | 9.95 kHz | 12.8 kHz |
| High-pass, 5 kHz | 1200 Ω + 220 Ω, 22 nF | 5.09 kHz | 5.0 kHz |
| High-pass, 10 kHz | 150 Ω + 10 Ω, 100 nF | 9.95 kHz | Not reached |

- The measured cutoff was interpolated for this summary between the two readings around 0.707.
- The two 5 kHz filters follow the ideal curve closely.
- The 10 kHz high-pass stayed at 0.2 instead of rising to 1. The report attributes it to the instrument settings or to the breadboard wiring. It is kept here because it shows why a measurement has to be compared with the calculation.
- All the readings are in [Filter_Measurements_2025.csv](Data/Filter_Measurements_2025.csv).

With a square wave, the low-pass rounds the edges, and above the cutoff the output looks like a triangular wave. The high-pass keeps the edges and lets the flat part decay.

![Response of the filters to a square wave](Images/ENG_Square_Wave_Response.jpg)

---

## AM modulator, 2025 and 2026

Each group received a carrier frequency and designed the Colpitts oscillator with L = 10 µH, a 2N2222 or similar transistor and a collector current of about 5 mA. The assignment is in [AM_Modulator_Lab](../AM_Modulator_Lab/README_ENG.md).

| Year | Assigned carrier | Tank capacitors | Calculated carrier | Obtained | Modulation index |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 2025 | 550 kHz | (47 + 4.7) nF and 10 nF | 550 kHz | Board working, 5.14 mA on breadboard | About 0.3 (photo) |
| 2025 | 800 kHz | 27 nF and 4.7 nF | 795 kHz | Board working, 4.93 mA | About 0.5 (photo) |
| 2025 | 1 MHz | 8.2 nF and 3.39 nF | 1.03 MHz | Board working, 4.93 mA simulated | About 0.2 (photo) |
| 2025 | 1.5 MHz | 2.2 nF and 2.2 nF | 1.52 MHz | Board working, 3.92 mA on breadboard | About 0.1 (photo) |
| 2026 | 550 kHz | (47 + 4.7) nF and 10 nF | 550 kHz | 833 kHz on the oscilloscope | 0.43 (report), about 0.65 (photo) |
| 2026 | 800 kHz | 10 nF and 10 nF | 712 kHz | 701 kHz, simulation only | 0.085 (simulated) |
| 2026 | 1 MHz | 5 nF and 5 nF | 1.01 MHz | 951 kHz simulated, board working | 0.28 (simulated), about 0.2 (photo) |
| 2026 | 1.5 MHz | 2.2 nF and 2.2 nF | 1.52 MHz | Board working | 0.55 (simulated), about 0.2 (photo) |

- The calculated carrier was recomputed for this summary from the capacitors used.
- The values marked "photo" were estimated from the height of the envelope in the photographs, so they are approximate. The others come from the reports.
- In 2026, the 800 kHz group chose 10 nF capacitors; about 7.9 nF each were needed to reach the assigned frequency.

![Modulated output of each group](Images/ENG_AM_Outputs.jpg)

The photographs show the output of the final boards; for 1 MHz in 2026 the simulation is also included. The 800 kHz group of 2026 delivered only a simulation, so it is not in the figure.

---

## What Was Learned

Problems described in the reports, useful for the next groups:

- **Loaded generator:** a square wave applied to the filter is already deformed at the input, which the simulation did not show.
- **Wrong resistor:** a 220 Ω resistor soldered in place of the 1.2 kΩ emitter resistor cost one group the transistor and the coil. Measure each component before soldering it.
- **Too much modulating signal:** with 20 Vpp instead of 2 Vpp the transistor saturates and only half of the envelope is modulated.
- **Type of capacitor:** polyester coupling capacitors gave wrong results on one breadboard, and electrolytic ones solved it. Another group recommends ceramic capacitors for the tank.
- **Stray capacitance and long leads:** the breadboard adds noise, and long connections move the carrier. The printed circuit gave the cleanest signals.
- **First board that fails:** two groups had to redo the printed circuit, with more space between components and larger pads.

---

## Installation and Usage

**Prerequisites:**

- A spreadsheet program to open the `.csv` file.

1. Clone the repository:

```bash
git clone https://github.com/FacundoCostarelli/TechnicianHighSchool_Teacher_Projects.git
cd "TechnicianHighSchool_Teacher_Projects/Communication_Systems/Lab_Results_2025_2026"
```

2. Open `Data/Filter_Measurements_2025.csv`. The columns are the filter, the frequency, the input and output voltages, the measured transfer and the ideal one.
3. Compare your own measurements with the ideal curve before writing the report.

---

## Common Issues
1. **The voltage columns of the 10 kHz high-pass are empty:** that report gives only the transfer, not the voltages.
2. **A spreadsheet in Spanish shows the numbers as text:** the file uses commas as separators and points as decimals. Import it with those settings.
3. **There are no filter results from 2026:** no reports of that lab from 2026 were available.

---

## References
- Suggested reading: Tomasi, W. *Electronic Communications Systems*.
- Lab reports of the 5th-year electronics course, 2025 and 2026 (not published).

---

## Contribution
Contributions are welcome: fork the repository, create a branch, commit your changes and open a pull request describing them.

---

## License
This project is licensed under the GNU General Public License v3.0. See the [LICENSE](../../LICENSE) file.

---

## Authors
- Eng. and Prof. Facundo Costarelli: summary. Teacher of Communication Systems since 2022
- 5th-year students of 2025 and 2026: circuits, measurements and photographs. Their names are omitted to protect their privacy.
- Eng. and Prof. Carolina Castiglione (2025) and Eng. and Prof. Germán Lenne (2026): teachers of the course

---

## Acknowledgments
- Instituto Industrial Luis A. Huergo, Buenos Aires.

**Abbreviations:** AM: Amplitude Modulation. RC: resistor-capacitor.

# Decibels, Noise and Radio Links

**Brief Description:** Assignments and exercises from 2021 to 2026 about power budgets in communication systems: decibels, thermal noise, noise figure, signal-to-noise ratio and channel attenuation.

![Radio link with receiver gains](Images/ENG_Radio_Link.png)

---

## Table of Contents
1. [Topics](#topics)
2. [Contents](#contents)
3. [Installation and Usage](#installation-and-usage)
4. [Common Issues](#common-issues)
5. [References](#references)
6. [Contribution](#contribution)
7. [License](#license)
8. [Authors](#authors)
9. [Acknowledgments](#acknowledgments)

---

## Topics

- Power in dBm and dBW, gain and attenuation in dB, antenna gain in dBi.
- Noise power at room temperature: N (dBm) = −174 + 10·log(BW), with BW in Hz.
- Output signal-to-noise ratio in dB: (S/N)o = Pt − A − N − NF.
- Current and voltage gain needed for a given output power.
- Sine wave parameters, wavelength and frequency. The 2022 assignment also includes Fourier series.

---

## Contents

| Folder | Content |
| :--- | :--- |
| [2022](2022) | Assignment 1 and makeup |
| [2023](2023) | Assignment 1 |
| [2024](2024) | Assignment 1 and makeup |
| [2025](2025) | Assignment 1, versions 1 and 2, makeup, and special exam with solutions for [version 1](2025/ENG_TP1_2025_Special_Exam_Version_1_Solution.pdf) and [version 2](2025/ENG_TP1_2025_Special_Exam_Version_2_Solution.pdf) |
| [2026](2026) | Assignment 1, versions 1 and 2, with solutions for [version 1](2026/ENG_TP1_2026_Version_1_Solution.pdf) and [version 2](2026/ENG_TP1_2026_Version_2_Solution.pdf) |
| [Exercises](Exercises) | Formula sheet, [notes on the decibel with solved exercises](Exercises/ENG_Decibel_Notes_And_Exercises_Solved.pdf), [solved exercise on maximum bandwidth](Exercises/ENG_Maximum_Bandwidth_Exercise_Solved.pdf), 2021 noise exercises, review for the 2026 assignment and a solved real case: the 5.2 GHz link between a Wi-Fi access point and an outdoor NanoStation, 50 m apart with a wall between them |

---

## Installation and Usage

**Prerequisites:**

- A PDF reader. Microsoft Word or LibreOffice only to edit the `.docx` files.

1. Clone the repository:

```bash
git clone https://github.com/FacundoCostarelli/TechnicianHighSchool_Teacher_Projects.git
cd "TechnicianHighSchool_Teacher_Projects/Communication_Systems/Decibels_Noise_And_Radio_Links"
```

2. Open the PDF of the assignment, or the `.docx` version to adapt it.
3. Start with `Exercises/ENG_Decibel_Formula_Sheet.pdf` and then solve the review exercises.

---

## Common Issues
1. **Not every assignment has an answer key:** only the files with `Solution` or `Solved` in the name include results.
2. **Some solutions were written by hand in class:** they are published as typed versions with the values calculated again, so they can differ in format from the original.
3. **Each document has two versions:** files that start with `ENG_` are in English and files that start with `ESP_` are in Spanish. The Spanish version is the original; if something is not clear in the translation, check it there.

---

## References
- Suggested reading: Tomasi, W. *Electronic Communications Systems*.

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

**Abbreviations:** A: channel attenuation. BW: bandwidth. NF: noise figure. Pt: transmitted power. S/N: signal-to-noise ratio.

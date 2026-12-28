# FM, PM and Superheterodyne Receiver

**Brief Description:** Complete 2026 unit on angle modulation: formula sheet, plots, exercise guides with step-by-step solutions, five practice models and the final assignment, which also covers the AM superheterodyne receiver. It also includes the second-term exams from 2022 to 2024 and the 2026 midterm, with solutions and five practice exams.

![FM signal in the time domain](Images/ENG_FM_Time_Domain.png)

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

- Instantaneous frequency, frequency deviation Δf = kf·Am and index β = Δf / fm.
- Phase modulation: β = kp·Am, and comparison with FM.
- Spectrum with Bessel functions. A line is significant when |Jn| ≥ 0.01.
- Carson bandwidth: BW = 2·(Δf + fm). Narrowband and wideband FM.
- Generation and reception of FM.
- Superheterodyne receiver: local oscillator, intermediate and image frequency.

---

## Contents

| Material | Content |
| :--- | :--- |
| [FM_PM_Formula_Sheet](ENG_FM_PM_Formula_Sheet.pdf) | Formulas and Bessel table |
| [FM_PM_Plots_And_Slides](Exercise_Guides/ENG_FM_PM_Plots_And_Slides.pdf) | Time and spectrum plots for class |
| [FM_PM_Exercise_Guide](Exercise_Guides/ENG_FM_PM_Exercise_Guide.pdf) | 12 exercises and questionnaire, with a [solved version](Exercise_Guides/ENG_FM_PM_Exercise_Guide_Solved.pdf) |
| [Guide 1](Exercise_Guides/ENG_FM_PM_Guide_1_Solved.pdf) | 18 solved exercises: deviation, index and FM compared with PM |
| [Guide 2](Exercise_Guides/ENG_FM_PM_Guide_2_Solved.pdf) | 26 solved exercises: spectrum, generation and reception |
| [Practice_Models](Practice_Models) | Five models to prepare the assignment and five solved models of the 2026 second midterm |
| [2nd-term guide 2025](Exercise_Guides/ENG_Exercise_Guide_2nd_Term_2025.pdf) | 16 exercises on FM and PM |
| [Version A](ENG_TP4_2026_Version_A.pdf) and [version B](ENG_TP4_2026_Version_B.pdf) | Assignment 4, October 2026, with solutions for [version A](ENG_TP4_2026_Version_A_Solution.pdf) and [version B](ENG_TP4_2026_Version_B_Solution.pdf) |
| [Varactor FM modulator](Exercise_Guides/ENG_Varactor_FM_Modulator_Solved.pdf) | Solved exercise: bias voltage, fine adjustment and frequency deviation |
| 2nd-term midterm 2022 | [Exam](Exams/ENG_Midterm_2nd_Term_2022.pdf) and [makeup](Exams/ENG_Midterm_2nd_Term_2022_Makeup.pdf) |
| 2nd-term midterm 2023 and 2024 | [Exam](Exams/ENG_Midterm_2nd_Term_2023_2024.pdf) with [solution](Exams/ENG_Midterm_2nd_Term_2023_2024_Solution.pdf), [makeup](Exams/ENG_Midterm_2nd_Term_2023_2024_Makeup.pdf) and [makeup 2023, version 2](Exams/ENG_Midterm_2nd_Term_2023_Makeup_Version_2.pdf) |
| 2nd-term midterm, undated | [RFID, sampling and FM](Exams/ENG_Midterm_2nd_Term_RFID_Sampling_And_FM.pdf) |
| Pending subject exams 2022 | [Exam](Exams/ENG_Pending_Subject_Exam_2022.pdf) and [December exam](Exams/ENG_Pending_Subject_Exam_December_2022.pdf): the whole course |

---

## Installation and Usage

**Prerequisites:**

- A PDF reader. Microsoft Word or LibreOffice only to edit the `.docx` files.

1. Clone the repository:

```bash
git clone https://github.com/FacundoCostarelli/TechnicianHighSchool_Teacher_Projects.git
cd "TechnicianHighSchool_Teacher_Projects/Communication_Systems/FM_PM_And_Superheterodyne_Receiver"
```

2. Read the formula sheet, solve guides 1 and 2, and then a practice model with a two-hour limit.

---

## Common Issues
1. **The real bandwidth is not equal to the Carson value:** Carson is an approximation. The guides compare both.
2. **One exam covers two years:** the files named `2023_2024` were used in both courses.
3. **Not every assignment has an answer key:** only the files with `Solution` or `Solved` in the name include results.
4. **Some solutions were written by hand in class:** they are published as typed versions with the values calculated again, so they can differ in format from the original.
5. **Each document has two versions:** files that start with `ENG_` are in English and files that start with `ESP_` are in Spanish. The Spanish version is the original; if something is not clear in the translation, check it there.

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

**Abbreviations:** AM: Amplitude Modulation. FM: Frequency Modulation. PM: Phase Modulation.

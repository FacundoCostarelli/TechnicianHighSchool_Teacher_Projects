# Fourier Analysis

**Brief Description:** Exercises about Fourier series and transform applied to communications: signal spectrum, power spectrum, filtering of harmonics and multiplication by a carrier. Assignments, midterm exams and solutions from 2022 to 2024.

---

## Table of Contents
1. [Contents](#contents)
2. [Installation and Usage](#installation-and-usage)
3. [Common Issues](#common-issues)
4. [References](#references)
5. [Contribution](#contribution)
6. [License](#license)
7. [Authors](#authors)
8. [Acknowledgments](#acknowledgments)

---

## Contents

| File | Content |
| :--- | :--- |
| [TP_2024_Fourier_Series.pdf](ENG_TP_2024_Fourier_Series.pdf) | Series of sawtooth, square and triangular waves using a table, sum of waveforms and power spectrum in dBm |
| [Additional_Problems_2024.pdf](ENG_Additional_Problems_2024.pdf) | Spectral density of a decaying exponential, product by a cosine and spectral overlap |
| [Fourier_Analysis_Of_Noisy_Signals.pdf](ENG_Fourier_Analysis_Of_Noisy_Signals.pdf) | How the spectrum recovers a signal hidden by noise |
| [Fourier_Transform_Summary.pdf](ENG_Fourier_Transform_Summary.pdf) | Definition, and transforms of the rectangular pulse and of the two-sided exponential, step by step |
| [Fourier_Analysis_Of_A_Capacitor_Signal.pdf](ENG_Fourier_Analysis_Of_A_Capacitor_Signal.pdf) | Exponential Fourier series of the charge and discharge of a capacitor, rebuilt with 50 harmonics |
| 1st-term midterm 2022 | [Exam](Exams/ENG_Midterm_1st_Term_2022.pdf) and [makeup](Exams/ENG_Midterm_1st_Term_2022_Makeup.pdf) |
| 1st-term midterm 2023 | [Versions 1 and 2](Exams/ENG_Midterm_1st_Term_2023.pdf) |
| 1st-term makeup 2023 and 2024 | [Exam](Exams/ENG_Midterm_1st_Term_2023_2024_Makeup.pdf) and [solution](Exams/ENG_Midterm_1st_Term_2023_2024_Makeup_Solution.pdf) |
| 1st-term midterm 2024 | [Exam](Exams/ENG_Midterm_1st_Term_2024.pdf) |

---

## Installation and Usage

**Prerequisites:**

- A PDF reader. Microsoft Word or LibreOffice only to edit the `.docx` files.

1. Clone the repository:

```bash
git clone https://github.com/FacundoCostarelli/TechnicianHighSchool_Teacher_Projects.git
cd "TechnicianHighSchool_Teacher_Projects/Communication_Systems/Fourier_Analysis"
```

2. Open the PDF of the assignment, or the `.docx` version to adapt it.

---

## Common Issues
1. **The spectrum in dBm requires a load:** the exercises assume 50 Ω. With another resistance, the power of each harmonic changes.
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

---

## Acknowledgments
- Instituto Industrial Luis A. Huergo, Buenos Aires.

**Abbreviations:** dBm: decibels relative to 1 mW.

# Digital Modulation

**Brief Description:** Complete unit of five classes prepared in 2026, from the concept of bit and symbol to 64-QAM. Each class has notes for the teacher and a presentation with animated simulations. A guide with 20 solved exercises closes the unit.

![Animation of the same bits in ASK, FSK and PSK](Images/ENG_ASK_FSK_PSK.gif)

---

## Table of Contents
1. [Contents](#contents)
2. [Class structure](#class-structure)
3. [Simulations](#simulations)
4. [Installation and Usage](#installation-and-usage)
5. [Common Issues](#common-issues)
6. [References](#references)
7. [Contribution](#contribution)
8. [License](#license)
9. [Authors](#authors)
10. [Acknowledgments](#acknowledgments)

---

## Contents

| Class | Notes | Slides | Topics |
| :--- | :--- | :--- | :--- |
| 1 | [PDF](Class_Notes/ENG_Class_1_From_Bits_to_the_Carrier.pdf), [Word](Class_Notes/ENG_Class_1_From_Bits_to_the_Carrier.docx) | [PDF](Slides/ENG_Class_1_From_Bits_to_the_Carrier_Slides.pdf), [PowerPoint](Slides/ENG_Class_1_From_Bits_to_the_Carrier_Slides.pptx) | Bit, symbol and baud, constellations, bandwidth, raised cosine filter and spectral efficiency |
| 2 | [PDF](Class_Notes/ENG_Class_2_OOK_BPSK_DPSK.pdf), [Word](Class_Notes/ENG_Class_2_OOK_BPSK_DPSK.docx) | [PDF](Slides/ENG_Class_2_OOK_BPSK_DPSK_Slides.pdf), [PowerPoint](Slides/ENG_Class_2_OOK_BPSK_DPSK_Slides.pptx) | OOK, BPSK and DPSK, matched filter and Costas loop |
| 3 | [PDF](Class_Notes/ENG_Class_3_FSK_MSK_GMSK.pdf), [Word](Class_Notes/ENG_Class_3_FSK_MSK_GMSK.docx) | [PDF](Slides/ENG_Class_3_FSK_MSK_GMSK_Slides.pdf), [PowerPoint](Slides/ENG_Class_3_FSK_MSK_GMSK_Slides.pptx) | FSK, orthogonality, Carson bandwidth, MSK and GMSK |
| 4 | [PDF](Class_Notes/ENG_Class_4_QPSK_MPSK.pdf), [Word](Class_Notes/ENG_Class_4_QPSK_MPSK.docx) | [PDF](Slides/ENG_Class_4_QPSK_MPSK_Slides.pdf), [PowerPoint](Slides/ENG_Class_4_QPSK_MPSK_Slides.pptx) | I/Q modulator, QPSK, 8-PSK, Gray code, noise, OQPSK and π/4-QPSK |
| 5 | [PDF](Class_Notes/ENG_Class_5_QAM_and_Comparison.pdf), [Word](Class_Notes/ENG_Class_5_QAM_and_Comparison.docx) | [PDF](Slides/ENG_Class_5_QAM_and_Comparison_Slides.pdf), [PowerPoint](Slides/ENG_Class_5_QAM_and_Comparison_Slides.pptx) | 16-QAM, 64-QAM, crest factor, Shannon limit and comparison table |

The [exercise guide](ENG_Digital_Modulation_Exercise_Guide_Solved.pdf) ([Word](ENG_Digital_Modulation_Exercise_Guide_Solved.docx)) has a formula sheet, 20 exercises, 10 true or false questions, the answers and the step-by-step solutions.

---

## Class structure

Each set of notes includes:

- Objectives and a suggested plan for 2 hours, with changes for classes of 1 h 30 and 2 h 30.
- Theory with formulas, figures, common mistakes and notes for the teacher.
- Four solved examples, for instance the Bell 202 modem, GMSK in GSM and a satellite transponder.
- Summary table, questions to ask in class and eight multiple-choice questions with their answers.

---

## Simulations

The presentations include seven animations. This one reduces the signal-to-noise ratio from 28 dB to 6 dB with the same average power: 16-QAM starts to fail first, and QPSK last.

![Effect of noise on QPSK, 8-PSK and 16-QAM](Images/ENG_Noise_And_Constellations.gif)

This one changes the roll-off factor r of the raised cosine filter. The bandwidth grows with r, and the pulse always crosses zero at the instants of the other symbols.

![Raised cosine filter and its pulse](Images/ENG_Raised_Cosine_Filter.gif)

---

## Installation and Usage

**Prerequisites:**

- A PDF reader. Microsoft Word or LibreOffice only to edit the `.docx` files.
- PowerPoint to see the animations, in presentation mode.

1. Clone the repository:

```bash
git clone https://github.com/FacundoCostarelli/TechnicianHighSchool_Teacher_Projects.git
cd "TechnicianHighSchool_Teacher_Projects/Communication_Systems/Digital_Modulation"
```

2. Follow the classes in order: read the notes, then open the presentation of the same class.
3. Solve the exercises of the guide that correspond to each class, and check them with the answers in part B.

---

## Common Issues
1. **The animations do not move in the PDF files:** open the PowerPoint version.
2. **Some slide numbers refer to a presentation by Doallo:** it belongs to its author and is not included.
3. **Each document has two versions:** files that start with `ENG_` are in English and files that start with `ESP_` are in Spanish. The Spanish version is the original; if something is not clear in the translation, check it there.

---

## References
- Couch, L. *Digital and Analog Communication Systems*.
- Doallo: slides on digital modulation.

---

## Contribution
Contributions are welcome: fork the repository, create a branch, commit your changes and open a pull request describing them.

---

## License
This project is licensed under the GNU General Public License v3.0. See the [LICENSE](../../LICENSE) file.

---

## Authors
- Eng. and Prof. Facundo Costarelli: teacher of Communication Systems since 2022
- Eng. and Prof. Germán Lenne: teacher of Communication Systems in 2026

---

## Acknowledgments
- Instituto Industrial Luis A. Huergo, Buenos Aires.

**Abbreviations:** ASK: Amplitude Shift Keying. FSK: Frequency Shift Keying. PSK: Phase Shift Keying. QAM: Quadrature Amplitude Modulation. OOK: On-Off Keying. MSK: Minimum Shift Keying.

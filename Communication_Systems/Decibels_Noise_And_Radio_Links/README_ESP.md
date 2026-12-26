# Decibeles, ruido y radioenlaces

**Descripción Breve:** Trabajos prácticos y ejercicios de 2021 a 2026 sobre balances de potencia en sistemas de comunicaciones: decibeles, ruido térmico, índice de ruido, relación señal a ruido y atenuación del canal.

![Radioenlace con las ganancias del receptor](Images/ESP_Radio_Link.png)

---

## Tabla de Contenidos
1. [Temas](#temas)
2. [Contenido](#contenido)
3. [Instalación y Uso](#instalación-y-uso)
4. [Problemas Comunes](#problemas-comunes)
5. [Fuentes De Consulta](#fuentes-de-consulta)
6. [Contribución](#contribución)
7. [Licencia](#licencia)
8. [Autores](#autores)
9. [Reconocimientos](#reconocimientos)

---

## Temas

- Potencia en dBm y dBW, ganancia y atenuación en dB, ganancia de antena en dBi.
- Potencia de ruido a temperatura ambiente: N (dBm) = −174 + 10·log(BW), con BW en Hz.
- Relación señal a ruido a la salida en dB: (S/N)o = Pt − A − N − NF.
- Ganancia de corriente y de tensión necesaria para una potencia de salida dada.
- Parámetros de una senoidal, longitud de onda y frecuencia. El trabajo de 2022 incluye además series de Fourier.

---

## Contenido

| Carpeta | Contenido |
| :--- | :--- |
| [2022](2022) | Trabajo práctico 1 y recuperatorio |
| [2023](2023) | Trabajo práctico 1 |
| [2024](2024) | Trabajo práctico 1 y recuperatorio |
| [2025](2025) | Trabajo práctico 1, temas 1 y 2, recuperatorio, y examen especial con resolución del [tema 1](2025/ESP_TP1_2025_Special_Exam_Version_1_Solution.pdf) y del [tema 2](2025/ESP_TP1_2025_Special_Exam_Version_2_Solution.pdf) |
| [2026](2026) | Trabajo práctico 1, temas 1 y 2, con resolución del [tema 1](2026/ESP_TP1_2026_Version_1_Solution.pdf) y del [tema 2](2026/ESP_TP1_2026_Version_2_Solution.pdf) |
| [Exercises](Exercises) | Hoja de fórmulas, [apunte del decibel con ejercicios resueltos](Exercises/ESP_Decibel_Notes_And_Exercises_Solved.pdf), [ejercicio resuelto de ancho de banda máximo](Exercises/ESP_Maximum_Bandwidth_Exercise_Solved.pdf), ejercicios de ruido de 2021, repaso para el trabajo de 2026 y un caso real resuelto: el enlace de 5,2 GHz entre un punto de acceso Wi-Fi y un NanoStation exterior, a 50 m y con una pared de por medio |

---

## Instalación y Uso

**Requisitos Previos:**

- Un lector de PDF. Microsoft Word o LibreOffice solo para editar los archivos `.docx`.

1. Clonar el repositorio:

```bash
git clone https://github.com/FacundoCostarelli/TechnicianHighSchool_Teacher_Projects.git
cd "TechnicianHighSchool_Teacher_Projects/Communication_Systems/Decibels_Noise_And_Radio_Links"
```

2. Abrir el PDF del trabajo, o la versión `.docx` para adaptarlo.
3. Empezar por `Exercises/ESP_Decibel_Formula_Sheet.pdf` y después resolver los ejercicios de repaso.

---

## Problemas Comunes
1. **No todos los trabajos tienen respuestas:** solo los archivos con `Solution` o `Solved` en el nombre incluyen resultados.
2. **Algunas resoluciones se escribieron a mano en clase:** se publican pasadas en limpio, con los valores calculados de nuevo, por lo que el formato puede diferir del original.
3. **Cada documento tiene dos versiones:** los archivos que empiezan con `ESP_` están en español y los que empiezan con `ENG_` están en inglés. La versión en español es la original.

---

## Fuentes De Consulta
- Lectura sugerida: Tomasi, W. *Sistemas de comunicaciones electrónicas*.

---

## Contribución
Toda colaboración es bienvenida: realizá un fork del repositorio, creá una rama, hacé commit de los cambios y abrí un pull request que los describa.

---

## Licencia
Este proyecto está licenciado bajo la Licencia Pública General GNU v3.0. Ver el archivo [LICENSE](../../LICENSE).

---

## Autores
- Ing. y Prof. Facundo Costarelli: docente de Sistemas de Comunicaciones desde 2022
- Ing. y Prof. Adrián Darío Rosa: docente de Sistemas de Comunicaciones en 2021, 2022, 2023 y 2024
- Ing. y Prof. Carolina Castiglione: docente de Sistemas de Comunicaciones en 2025
- Ing. y Prof. Germán Lenne: docente de Sistemas de Comunicaciones en 2026

---

## Reconocimientos
- Instituto Industrial Luis A. Huergo, Buenos Aires.

**Abreviaturas:** A: atenuación del canal. BW: ancho de banda. NF: índice de ruido. Pt: potencia transmitida. S/N: relación señal a ruido.

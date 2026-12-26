# Resultados de laboratorio 2025 y 2026

**Descripción Breve:** Resumen de lo que armaron y midieron los estudiantes en los dos laboratorios de Sistemas de Comunicaciones: filtros RC (2025) y modulador AM de bajo nivel (2025 y 2026). Contiene mediciones, pantallas de osciloscopio y placas, sin nombres, caras ni notas.

![Placas del modulador AM armadas por los estudiantes](Images/ESP_AM_Boards.jpg)

---

## Tabla de Contenidos
1. [Filtros pasivos, 2025](#filtros-pasivos-2025)
2. [Modulador AM, 2025 y 2026](#modulador-am-2025-y-2026)
3. [Lo que se aprendió](#lo-que-se-aprendió)
4. [Instalación y Uso](#instalación-y-uso)
5. [Problemas Comunes](#problemas-comunes)
6. [Fuentes De Consulta](#fuentes-de-consulta)
7. [Contribución](#contribución)
8. [Licencia](#licencia)
9. [Autores](#autores)
10. [Reconocimientos](#reconocimientos)

---

## Filtros pasivos, 2025

Cuatro grupos calcularon, simularon y midieron un filtro RC cada uno. La consigna está en [Filters_Lab](../Filters_Lab/README_ESP.md).

![Respuesta en frecuencia medida e ideal de los cuatro filtros](Images/ESP_Filter_Frequency_Response.png)

| Filtro | Componentes | Corte calculado | Corte medido (-3 dB) |
| :--- | :--- | :--- | :--- |
| Pasa bajos, 5 kHz | 220 Ω + 100 Ω (316 Ω medidos), 100 nF | 5,04 kHz | 4,6 kHz |
| Pasa bajos, 10 kHz | 150 Ω + 10 Ω, 100 nF | 9,95 kHz | 12,8 kHz |
| Pasa altos, 5 kHz | 1200 Ω + 220 Ω, 22 nF | 5,09 kHz | 5,0 kHz |
| Pasa altos, 10 kHz | 150 Ω + 10 Ω, 100 nF | 9,95 kHz | No se alcanzó |

- El corte medido se interpoló para este resumen entre las dos lecturas que rodean a 0,707.
- Los dos filtros de 5 kHz siguen de cerca la curva ideal.
- El pasa altos de 10 kHz se quedó en 0,2 en lugar de subir a 1. El informe lo atribuye a la configuración de los instrumentos o al armado en el protoboard. Se conserva porque muestra por qué hay que comparar la medición con el cálculo.
- Todas las lecturas están en [Filter_Measurements_2025.csv](Data/Filter_Measurements_2025.csv).

Con una onda cuadrada, el pasa bajos redondea los flancos y, por encima del corte, la salida parece triangular. El pasa altos conserva los flancos y deja caer la parte plana.

![Respuesta de los filtros a una onda cuadrada](Images/ESP_Square_Wave_Response.jpg)

---

## Modulador AM, 2025 y 2026

Cada grupo recibió una frecuencia de portadora y diseñó el oscilador Colpitts con L = 10 µH, un transistor 2N2222 o similar y una corriente de colector de unos 5 mA. La consigna está en [AM_Modulator_Lab](../AM_Modulator_Lab/README_ESP.md).

| Año | Portadora asignada | Capacitores del tanque | Portadora calculada | Obtenido | Índice de modulación |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 2025 | 550 kHz | (47 + 4,7) nF y 10 nF | 550 kHz | Placa funcionando, 5,14 mA en protoboard | Cerca de 0,3 (foto) |
| 2025 | 800 kHz | 27 nF y 4,7 nF | 795 kHz | Placa funcionando, 4,93 mA | Cerca de 0,5 (foto) |
| 2025 | 1 MHz | 8,2 nF y 3,39 nF | 1,03 MHz | Placa funcionando, 4,93 mA simulados | Cerca de 0,2 (foto) |
| 2025 | 1,5 MHz | 2,2 nF y 2,2 nF | 1,52 MHz | Placa funcionando, 3,92 mA en protoboard | Cerca de 0,1 (foto) |
| 2026 | 550 kHz | (47 + 4,7) nF y 10 nF | 550 kHz | 833 kHz en el osciloscopio | 0,43 (informe), cerca de 0,65 (foto) |
| 2026 | 800 kHz | 10 nF y 10 nF | 712 kHz | 701 kHz, solo simulación | 0,085 (simulado) |
| 2026 | 1 MHz | 5 nF y 5 nF | 1,01 MHz | 951 kHz simulados, placa funcionando | 0,28 (simulado), cerca de 0,2 (foto) |
| 2026 | 1,5 MHz | 2,2 nF y 2,2 nF | 1,52 MHz | Placa funcionando | 0,55 (simulado), cerca de 0,2 (foto) |

- La portadora calculada se recalculó para este resumen con los capacitores usados.
- Los valores marcados "foto" se estimaron con la altura de la envolvente en las fotografías, por lo que son aproximados. Los demás salen de los informes.
- En 2026, el grupo de 800 kHz eligió capacitores de 10 nF; hacían falta unos 7,9 nF cada uno para llegar a la frecuencia asignada.

![Salida modulada de cada grupo](Images/ESP_AM_Outputs.jpg)

Las fotos muestran la salida de las placas finales; en 1 MHz de 2026 se agrega la simulación. El grupo de 800 kHz de 2026 entregó solo la simulación, por eso no figura en la imagen.

---

## Lo que se aprendió

Problemas descriptos en los informes, útiles para los próximos grupos:

- **Generador cargado:** la onda cuadrada aplicada al filtro ya aparece deformada en la entrada, algo que la simulación no mostraba.
- **Resistencia equivocada:** una resistencia de 220 Ω soldada en lugar de la de emisor de 1,2 kΩ le costó a un grupo el transistor y la bobina. Conviene medir cada componente antes de soldarlo.
- **Modulante excesiva:** con 20 Vpp en lugar de 2 Vpp el transistor se satura y se modula solo la mitad de la envolvente.
- **Tipo de capacitor:** los capacitores de acople de poliéster dieron resultados erróneos en un protoboard y se resolvió con electrolíticos. Otro grupo recomienda capacitores cerámicos para el tanque.
- **Capacidades parásitas y conexiones largas:** el protoboard agrega ruido y las conexiones largas corren la portadora. El circuito impreso dio las señales más limpias.
- **Primera placa que falla:** dos grupos tuvieron que rehacer el circuito impreso, con más separación entre componentes y contactos más grandes.

---

## Instalación y Uso

**Requisitos Previos:**

- Un programa de planillas de cálculo para abrir el archivo `.csv`.

1. Clonar el repositorio:

```bash
git clone https://github.com/FacundoCostarelli/TechnicianHighSchool_Teacher_Projects.git
cd "TechnicianHighSchool_Teacher_Projects/Communication_Systems/Lab_Results_2025_2026"
```

2. Abrir `Data/Filter_Measurements_2025.csv`. Las columnas son el filtro, la frecuencia, las tensiones de entrada y salida, la transferencia medida y la ideal.
3. Comparar las mediciones propias con la curva ideal antes de escribir el informe.

---

## Problemas Comunes
1. **Las columnas de tensión del pasa altos de 10 kHz están vacías:** ese informe da solo la transferencia, no las tensiones.
2. **La planilla en español muestra los números como texto:** el archivo usa comas como separador y puntos como decimales. Importarlo con esa configuración.
3. **No hay resultados de filtros de 2026:** no había informes de ese laboratorio de 2026.

---

## Fuentes De Consulta
- Lectura sugerida: Tomasi, W. *Sistemas de comunicaciones electrónicas*.
- Informes de laboratorio de 5.º año de Electrónica, 2025 y 2026 (no publicados).

---

## Contribución
Toda colaboración es bienvenida: realizá un fork del repositorio, creá una rama, hacé commit de los cambios y abrí un pull request que los describa.

---

## Licencia
Este proyecto está licenciado bajo la Licencia Pública General GNU v3.0. Ver el archivo [LICENSE](../../LICENSE).

---

## Autores
- Ing. y Prof. Facundo Costarelli: resumen. Docente de Sistemas de Comunicaciones desde 2022
- Estudiantes de 5.º año de 2025 y 2026: circuitos, mediciones y fotografías. Sus nombres se omiten para proteger su privacidad.
- Ing. y Prof. Carolina Castiglione (2025) e Ing. y Prof. Germán Lenne (2026): docentes del curso

---

## Reconocimientos
- Instituto Industrial Luis A. Huergo, Buenos Aires.

**Abreviaturas:** AM: Modulación de Amplitud. RC: resistencia-capacitor.

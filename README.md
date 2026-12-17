<a name="readme-top"></a>

<div align="center">

[![Contribuidores](https://img.shields.io/github/contributors/AlcoTalco/visionscene-ai?style=for-the-badge&color=2980b9)](https://github.com/AlcoTalco/visionscene-ai/graphs/contributors)
[![Forks](https://img.shields.io/github/forks/AlcoTalco/visionscene-ai?style=for-the-badge&color=64748b)](https://github.com/AlcoTalco/visionscene-ai/forks)
[![Estrellas](https://img.shields.io/github/stars/AlcoTalco/visionscene-ai?style=for-the-badge&color=eab308)](https://github.com/AlcoTalco/visionscene-ai/stargazers)
[![Issues](https://img.shields.io/github/issues/AlcoTalco/visionscene-ai?style=for-the-badge&color=64748b)](https://github.com/AlcoTalco/visionscene-ai/issues)

# VisionScene AI

¿Qué significa realmente ver para una inteligencia artificial?

[Reportar error](https://github.com/AlcoTalco/visionscene-ai/issues) · [Sugerir algo](https://github.com/AlcoTalco/visionscene-ai/issues)

</div>

<details>
<summary>Tabla de contenidos</summary>

- [¿Por qué nació?](#por-qué-nació)
- [Características principales](#características-principales)
  - [Capturas de pantalla](#capturas-de-pantalla)
- [Arquitectura](#arquitectura)
- [Para empezar](#para-empezar)
  - [Prerequisitos](#prerequisitos)
  - [Instalación](#instalación)
- [Contribuir al proyecto](#contribuir-al-proyecto)
- [Stack tecnológico](#stack-tecnológico)

</details>

## ¿Por qué nació?

¿Identificar objetos es suficiente para comprender una escena? Exploré esas diferencias durante un laboratorio universitario guiado de visión artificial, utilizando YOLO para observar detecciones, máscaras y relaciones geométricas de los objetos.

## Características principales

- Detección de objetos y segmentación por instancia con modelos preentrenados.
- Experimentación con segmentación semántica y relaciones espaciales en el laboratorio original.
- La demo pública permite cargar una imagen, comparar predicciones y ver relaciones de izquierda a derecha calculadas mediante coordenadas 2D.

### Capturas de pantalla

![Resumen visual de métricas del laboratorio](./assets/metricas.svg)

*Gráfico elaborado con los resultados registrados. Las fotografías del material académico no se incluyen en esta versión pública. La aplicación permite experimentar con imágenes propias.*

El registro original incluye una prueba de detección con mAP50 de 0,935 y una prueba semántica con mIoU de 0,533. Se usaron únicamente cuatro imágenes de validación por conjunto; estos resultados describen la demostración y no estiman la capacidad de generalización. [Resultados registrados](./resultados.json).

<p align="right">(<a href="#readme-top">volver arriba</a>)</p>

## Arquitectura

```mermaid
flowchart TD
 A[Imagen de prueba] --> B[YOLO]
 B --> C[Predicciones y máscaras]
 C --> D[Relaciones geométricas]
 D --> E[Interfaz de exploración]
```

## Para empezar

### Prerequisitos

- Python 3.10 o 3.11, Streamlit y Ultralytics YOLO.
- CPU o GPU compatible; la primera ejecución descarga los pesos del modelo solicitado.

### Instalación

```sh
git clone https://github.com/AlcoTalco/visionscene-ai.git
cd visionscene-ai
python -m venv .venv
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Activa el entorno virtual antes de instalar. La demo pública es una implementación breve de las ideas exploradas en el laboratorio original, que también utilizaba FastAPI, MongoDB y segmentación semántica. El material del docente y los datasets se mantienen fuera del repositorio. Usa imágenes de prueba para las que tengas autorización.

<p align="right">(<a href="#readme-top">volver arriba</a>)</p>

## Contribuir al proyecto

Si encuentras un error o tienes una idea para mejorar esta versión pública, puedes abrir un issue. Las contribuciones al código de esta demostración son bienvenidas. [Abrir un issue](https://github.com/AlcoTalco/visionscene-ai/issues).

## Stack tecnológico

| Tecnología | Uso |
|---|---|
| Python | Inferencia y procesamiento de datos |
| YOLO / Ultralytics | Detección y segmentación |
| Streamlit | Interfaz de exploración |
| NumPy y Pillow | Manipulación de imágenes |

<p align="right">(<a href="#readme-top">volver arriba</a>)</p>

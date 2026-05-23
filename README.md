# tp-clima: Análisis Climático

Este proyecto está diseñado para realizar un análisis de datos climáticos globales. La configuración inicial incluye la clonación de un repositorio Git, la estructuración de carpetas para scripts, datos y resultados, y la preparación para la gestión de versiones.

## Estructura del Proyecto

El proyecto sigue una estructura de carpetas clara:

- `scripts/`: Contendrá los scripts de Python para el procesamiento y análisis de datos.
- `datos/`: Almacenará los datasets crudos y procesados.
- `resultados/`: Guardará los gráficos, reportes y otros resultados del análisis.

## Datos

El dataset principal utilizado es `temperaturas.csv`, descargado desde `datahub.io`. Este archivo contiene datos mensuales de temperatura global.

## Configuración Inicial

El proceso inicial del notebook realiza las siguientes tareas:

1.  Configuración global de usuario Git.
2.  Clonación del repositorio `https://github.com/GeraRustik/mi-practica-utn-OE.`.
3.  Creación de la estructura de carpetas (`scripts`, `datos`, `resultados`).
4.  Creación de un archivo `.gitignore` para excluir archivos como `__pycache__`, `.ipynb_checkpoints`, `*.log` y `*.csv`.
5.  Descarga del archivo `temperaturas.csv` al directorio `datos/`.
6.  Creación y push de la rama `feature/analisis-climatico`.

## Cómo Empezar

1.  **Clonar el repositorio:**
    ```bash
    !git clone https://github.com/GeraRustik/mi-practica-utn-OE.
    %cd mi-practica-utn-OE.
    ```
2.  **Configurar Git (si no lo has hecho):**
    ```bash
    !git config --global user.email "gerarustik@gmail.com"
    !git config --global user.name "Gerardo Rustik"
    ```
3.  **Ejecutar las celdas del notebook** para configurar el entorno, descargar datos y crear la rama de desarrollo.

---
**Desarrollado por:** Gerardo Rustik

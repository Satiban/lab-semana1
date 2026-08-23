# Lab Semana 1 Titanic

- Persona A: Steve Tiban
- Persona B: Stephania Cardenas
- Dataset: https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv
- Tarea: clasificacion
- Variable objetivo: Survived (0 = No sobrevive, 1 = Sobrevive)
- Objetivo del proyecto: Implementar un flujo colaborativo para ciencia de datos usando `uv`, `pytest` y `Git`. El pipeline carga, reporta y limpia los datos del Titanic, realiza análisis exploratorios y estadísticos con `pandas` y `numpy`, y genera una regresión lineal por mínimos cuadrados entre la edad de los pasajeros y sus tarifas pagadas.

## Como correr
uv sync

uv run pytest -q

uv run python main.py


## Hallazgos
(A) Se identificaron 3 columnas con valores nulos: Cabin, Age y Embarked, con un porcentaje de nulos de 77.1%, 19.9% y 0.2% respectivamente

(B)  Se probaron las 5 funciones de analisis (filtrar, resumen_por_grupo, 
  zscore, top_k, recta_minimos_cuadrados) con un dataset de prueba de 4 filas

  - **filtrar:** Seleccionó correctamente 2 registros con valor mayor a 20
  - **resumen_por_grupo:** Detectó una diferencia de 20 puntos entre el 
  promedio del grupo "a" (15.0) y el grupo "b" (35.0)
  - **zscore:** Normalizó la columna dejando media 0 y desviación 1
  -**top_k:** Identificó los 2 valores más altos (30.0 y 40.0)
  - **recta_minimos_cuadrados:** Encontró la pendiente (a=2) y el intercepto (b=1)

## Decisiones de limpieza
- **Cabin:** Se decidio eliminar la columna completa debido a que presentaba un 77.1% de nulos, lo que introduciria demasiado ruido si se intentaba imputar.
- **Age:** Se decidio imputar los 177 valores nulos (19.9%) utilizando la mediana debido a que es una variable numerica continua, para asi evitar distorsion por valores atipicos en la distribucion de edades.
- **Embarked:** Se decidio imputar los 2 valores nulos (0.2%) utilizando la moda (puerto 's'), debido a que es una variable categorica.
- **Estandarizacion:** Se aplicaron operaciones de limpieza de texto (.str.strip().str.lower()), eliminacion de duplicados y conversion de infinitos a NaN.

## Preguntas de investigacion
- **Pregunta 1:** uv sync puede reconstruir el entorno gracias al archivo uv.lock, que sí está versionado en el repositorio. Ese archivo guarda la lista exacta de cada paquete instalado junto con su versión precisa y su hash de integridad, así que cualquiera que lo tenga puede recrear un entorno idéntico.

- **Pregunta 2:** pytest usa Python y los paquetes que estén activos en la terminal en ese momento.
uv run pytest en cambio siempre usa el entorno virtual correcto del proyecto (.venv/, sincronizado con uv.lock), sin depender de activación manual ni de qué versión de Python esté instalado.

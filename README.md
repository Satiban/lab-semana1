# Lab Semana 1 Titanic

- Persona A: Steve Tiban
- Persona B: Stephania Cardenas
- Dataset: https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv
- Tarea: clasificacion Variable objetivo: Survived

## Como correr
uv sync
uv run pytest -q
uv run python main.py

## Hallazgos
(B)  Se probaron las 5 funciones de analisis (filtrar, resumen_por_grupo, 
  zscore, top_k, recta_minimos_cuadrados) con un dataset de prueba de 4 filas

  - **filtrar:** Seleccionó correctamente 2 registros con valor mayor a 20
  - **resumen_por_grupo:** Detectó una diferencia de 20 puntos entre el 
  promedio del grupo "a" (15.0) y el grupo "b" (35.0)
  - **zscore:** Normalizó la columna dejando media 0 y desviación 1
  -**top_k:** Identificó los 2 valores más altos (30.0 y 40.0)
  - **recta_minimos_cuadrados:** Encontró la pendiente (a=2) y el intercepto (b=1)

## Decisiones de limpieza
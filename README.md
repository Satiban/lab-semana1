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
(A) Se identificaron 3 columnas con valores nulos: Cabin, Age y Embarked, con un porcentaje de nulos de 77.1%, 19.9% y 0.2% respectivamente

## Decisiones de limpieza
- **Cabin:** Se decidio eliminar la columna completa debido a que presentaba un 77.1% de nulos, lo que introduciria demasiado ruido si se intentaba imputar.
- **Age:** Se decidio imputar los 177 valores nulos (19.9%) utilizando la mediana debido a que es una variable numerica continua, para asi evitar distorsion por valores atipicos en la distribucion de edades.
- **Embarked:** Se decidio imputar los 2 valores nulos (0.2%) utilizando la moda (puerto 's'), debido a que es una variable categorica.
- **Estandarizacion:** Se aplicaron operaciones de limpieza de texto (.str.strip().str.lower()), eliminacion de duplicados y conversion de infinitos a NaN.
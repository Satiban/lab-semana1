import os

import numpy as np
import pandas as pd


# Cargar el dataset titanic
def cargar(url, na_values=None):
    return pd.read_csv(url, na_values=na_values)


# Reporte de nulos
def reporte_nulos(df):
    nulos = df.isna().sum()
    porcentaje = (df.isna().mean()) * 100
    reporte = pd.DataFrame({"nulos": nulos, "porcentaje": porcentaje})
    return reporte.sort_values(by="porcentaje", ascending=False)


# Flujo de limpieza
def limpiar(df):
    df_limpio = df.copy()

    # 1 Reemplazo de infinitos
    df_limpio = df_limpio.replace([np.inf, -np.inf], np.nan)

    # 2 Eliminar duplicados
    df_limpio = df_limpio.drop_duplicates()

    # 3 Limpieza de texto
    columnas_texto = df_limpio.select_dtypes(include=["object", "string"]).columns
    for col in columnas_texto:
        df_limpio[col] = df_limpio[col].astype(str).str.strip().str.lower()
        df_limpio[col] = df_limpio[col].replace("nan", np.nan)

    # 4 Tratamiento de faltantes columna por columna
    # Acuerdo con el reporte, 3 columnas presentan nulos: Cabin, Age y Embarked

    # Cabin: Eliminamos la columna debido a que presenta un porcentaje de nulos muy alto 77.1%
    col_cabin = "cabin" if "cabin" in df_limpio.columns else "Cabin"
    if col_cabin in df_limpio.columns:
        df_limpio = df_limpio.drop(columns=[col_cabin])

    # Age: Al ser una variable numérica continua y presentar un porcentaje de nulos del 19.9%,
    # reemplazamos los nulos de la columna con la mediana de la misma
    col_age = "age" if "age" in df_limpio.columns else "Age"
    if col_age in df_limpio.columns:
        df_limpio[col_age] = df_limpio[col_age].fillna(df_limpio[col_age].median())

    # Embarked: Al ser una variable categórica y presentar un porcentaje de nulos del 0.2%,
    # reemplazamos los nulos de la columna con la moda de la misma
    col_embarked = "embarked" if "embarked" in df_limpio.columns else "Embarked"
    if col_embarked in df_limpio.columns:
        moda_embarked = df_limpio[col_embarked].mode()[0]
        df_limpio[col_embarked] = df_limpio[col_embarked].fillna(moda_embarked)

    # 5 Retornamos el dataframe limpio
    return df_limpio.reset_index(drop=True)


# Guardar el dataframe limpio en formato parquet
def guardar(df, ruta):
    directorio = os.path.dirname(ruta)
    if directorio:
        os.makedirs(directorio, exist_ok=True)
    df.to_parquet(ruta, index=False)


if __name__ == "__main__":
    # Comenzamos cargando el dataset titanic desde la URL
    url_titanic = (
        "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
    )
    df_raw = cargar(url_titanic)

    print("=== 1 Exploración inicial del dataset ===")
    print(df_raw.head())  # Observamos las primeras filas del dataset
    print(df_raw.info())  # Muestra tipos de datos y nulos
    print(df_raw.shape)  # Dimension del dataset

    print("\n=== 2 Reporte de Nulos Inicial ===")
    print(reporte_nulos(df_raw))  # Imprimimos el reporte de nulos

    print("Aplicando limpieza...")
    df_clean = limpiar(df_raw)  # Aplicamos el flujo de limpieza solicitado
    print("Limpieza completada...")

    print("\n=== 3 Reporte de Nulos Después de la Limpieza ===")
    print(
        reporte_nulos(df_clean)
    )  # Comprobamos que no existan nulos despues de la limpieza

    print("\n=== 4 Guardar dataset limpio en formato parquet ===")
    guardar(
        df_clean, "data/limpio.parquet"
    )  # Guardamos el dataset limpio en formato parquet
    print("Dataset limpio guardado exitosamente en data/limpio.parquet...")

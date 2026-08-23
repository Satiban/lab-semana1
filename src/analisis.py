import numpy as np
import pandas as pd

#Devuelve solo las filas donde df[columna] > umbral
def filtrar(df, columna, umbral): #def filtrar
    mascara = df[columna] > umbral #me da true o false dependiendo si cumple la condicion
    return df[mascara]

#Compara el comportamiento entre categorias
def resumen_por_grupo(df, col_grupo, cols_num):
    return df.groupby(col_grupo)[cols_num].agg(['mean', 'std', 'count'])

#Normaliza un np.narray 2D por columna usando broadcasting
def zscore(matriz):
    media = matriz.mean(axis=0)
    desviacion = matriz.std(axis=0)
    return (matriz - media) / desviacion

# Los k registros con mayor valor en esa columna
def top_k(df, columna, k):
    posiciones = np.argsort(df[columna].to_numpy())[::-1][:k] #ordena de mayor a menor utilizando las posiciones
    return df.iloc[posiciones] #devuelve las filas de df en esas posiciones

# Ajusta y=a*x+b y devuelve (a,b)
def recta_minimos_cuadrados(x, y):
    x = np.asarray(x)
    y = np.asarray(y)
    A = np.column_stack([x, np.ones(len(x))]) #Arma una matriz con x y otra columna de 1's de la misma longitud que x
    a, b = np.linalg.lstsq(A, y, rcond=None)[0] #Calcula la mejor pendiente (a) y el mejor intercepto (b)
    return a, b
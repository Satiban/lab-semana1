import numpy as np
import pandas as pd
import pytest

from src.analisis import filtrar, resumen_por_grupo, zscore, top_k, recta_minimos_cuadrados

@pytest.fixture #datos de prueba reutilizables
def df_mini():
    return pd.DataFrame({
        "grupo": ["a", "a", "b", "b"],
        "valor": [10.0, 20.0, 30.0, 40.0],
    })

#Test filtro
def test_filtrar_deja_solo_los_mayores(df_mini):
    resultado = filtrar(df_mini, "valor", 20)
    assert len(resultado) == 2 #verifica que el resultado tenga 2 filas
    assert resultado["valor"].min() > 20 #verifica que el menor valor siga siendo mayor a 20

#Test resumen por grupo
def test_resumen_por_grupo_calcula_la_media(df_mini):
    r = resumen_por_grupo(df_mini, "grupo", ["valor"])
    assert r.loc["a", ("valor", "mean")] == pytest.approx(15.0) #verifica que la media sea 15

#Test z-score
def test_zscore_tiene_media_cero(df_mini):
    z = zscore(df_mini[["valor"]].to_numpy())
    assert z.mean() == pytest.approx(0.0, abs=1e-9) #verifica que despues de normalizar el promedio sea aprox 0

#T
def test_top_k_devuelve_los_mas_altos(df_mini):
    r = top_k(df_mini, "valor", 2)
    assert set(r["valor"]) == {30.0, 40.0} #verifica que el conjunto sea ese

#Test recta de minimos cuadrados
def test_recta_minimos_cuadrados_con_puntos_alineados():
    x = np.array([0, 1, 2, 3])
    y = 2 * x + 1
    a, b = recta_minimos_cuadrados(x, y) #muestra el resultado en dos variables
    assert a == pytest.approx(2.0) #verifica que la pendiente sea 2
    assert b == pytest.approx(1.0) #verifica que la intersección sea 1


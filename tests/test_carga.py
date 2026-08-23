import numpy as np
import pandas as pd

from src.carga import limpiar


def test_limpiar_elimina_duplicados():
    df_prueba = pd.DataFrame(
        {
            "PassengerId": [1, 1],
            "Age": [22.0, 22.0],
            "Embarked": ["S", "S"],
        }
    )
    df_res = limpiar(df_prueba)
    assert len(df_res) == 1


def test_limpiar_sin_nulos_en_edad():
    df_prueba = pd.DataFrame(
        {
            "PassengerId": [1, 2, 3],
            "Age": [20.0, np.nan, 40.0],
            "Embarked": ["s", "c", "s"],
        }
    )
    df_res = limpiar(df_prueba)
    assert df_res["Age"].isna().sum() == 0


def test_limpiar_elimina_columna_cabin():
    df_prueba = pd.DataFrame(
        {
            "PassengerId": [1, 2],
            "Age": [22.0, 30.0],
            "Cabin": ["C123", np.nan],
            "Embarked": ["s", "c"],
        }
    )
    df_res = limpiar(df_prueba)
    assert "Cabin" not in df_res.columns
    assert "cabin" not in df_res.columns

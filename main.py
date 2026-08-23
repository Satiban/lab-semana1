import matplotlib.pyplot as plt
import numpy as np
from src.analisis import recta_minimos_cuadrados, resumen_por_grupo, top_k
from src.carga import cargar, limpiar, reporte_nulos


def main():
    url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"

    # 1 Reporte de nulos del dataset crudo
    print("=== 1. Reporte de nulos (Dataset Crudo) ===")
    df_raw = cargar(url)
    print(reporte_nulos(df_raw))

    # Limpieza de datos
    df_clean = limpiar(df_raw)

    # 2 Resumen por grupo (Supervivencia y Edad por Sexo)
    print("\n=== 2. Resumen por Grupo (Sex: Survived y Age) ===")
    resumen = resumen_por_grupo(df_clean, "Sex", ["Survived", "Age"])
    print(resumen)

    # 3. Top 5 tarifas más caras
    print("\n=== 3. Top 5 Tarifas más caras ===")
    top_tarifas = top_k(df_clean, "Fare", 5)
    print(top_tarifas[["PassengerId", "Name", "Fare", "Survived"]])

    # 4. Recta de mínimos cuadrados (Age vs Fare)
    x = df_clean["Age"].to_numpy()
    y = df_clean["Fare"].to_numpy()
    a, b = recta_minimos_cuadrados(x, y)
    print(f"\n=== 4. Mínimos Cuadrados (Age vs Fare) ===")
    print(f"Pendiente (a): {a:.4f}, Intercepto (b): {b:.4f}")

    # 5. Guardar gráfico
    plt.figure(figsize=(8, 5))
    plt.scatter(x, y, alpha=0.4, label="Pasajeros", color="steelblue")
    x_vals = np.linspace(x.min(), x.max(), 100)
    plt.plot(
        x_vals,
        a * x_vals + b,
        color="firebrick",
        linewidth=2,
        label=f"Ajuste: y = {a:.2f}x + {b:.2f}",
    )
    plt.title("Titanic: Relación Edad vs Tarifa")
    plt.xlabel("Edad")
    plt.ylabel("Tarifa (Fare)")
    plt.legend()
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.savefig("figura.png")
    plt.close()
    print("\nFigura guardada exitosamente como 'figura.png'.")


if __name__ == "__main__":
    main()
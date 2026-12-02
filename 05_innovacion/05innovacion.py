import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('05innovacion difusion_innovacion-table.csv', skiprows=6)

# Algunas corridas terminan antes de 200 ticks al alcanzar el 100% de adopción.
df_final = df.sort_values(["[run number]", "ticks"]).groupby("[run number]").tail(1).copy()
df_final["adopcion_completa"] = df_final["porcentaje_adopcion"] >= 100
resultado = df_final.groupby(["umbral-influencia", "probabilidad-publicidad"]).agg(
    replicas=("[run number]", "count"),
    adopcion_media=("porcentaje_adopcion", "mean"),
    adopcion_desviacion=("porcentaje_adopcion", "std"),
    ticks_finales_media=("ticks", "mean"),
    completas=("adopcion_completa", "sum")
)
print("=== ADOPCIÓN FINAL POR CONFIGURACIÓN ===")
print(resultado.round(2).to_string())
print("\nLos ticks finales no indican adopción completa en las corridas que llegan al límite.")

# Curvas de adopción: una gráfica por nivel de publicidad.
for publicidad in [0.0, 0.01, 0.05]:
    plt.figure(figsize=(6, 4))
    for umbral in [0.2, 0.5, 0.8]:
        datos = df[(df["probabilidad-publicidad"] == publicidad)
                   & (df["umbral-influencia"] == umbral)]

        # Conservamos el 100% de las corridas terminadas para que sigan formando
        # parte del promedio hasta el tick 200. Adoptar es irreversible aquí.
        tabla = datos.pivot(index="ticks", columns="[run number]", values="porcentaje_adopcion")
        tabla = tabla.reindex(range(201)).ffill()
        curva_media = tabla.mean(axis=1)
        plt.plot(curva_media.index, curva_media, label=f"Umbral = {umbral}")

    plt.xlabel("Ticks")
    plt.ylabel("Adopción promedio (%)")
    plt.title(f"Difusión de innovación: publicidad = {publicidad}")
    plt.ylim(0, 105)
    plt.legend()
    plt.tight_layout()
    plt.show()

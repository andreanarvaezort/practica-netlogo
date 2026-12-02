import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('06pesca pesca_sostenible-table.csv', skiprows=6)

# Estado final de cada corrida al tick 300.
df_final = df[df["ticks"] == 300].copy()
resultado = df_final.groupby("cantidad-pesca").agg(
    replicas=("[run number]", "count"),
    biomasa_media=("biomasa_total", "mean"),
    biomasa_desviacion=("biomasa_total", "std"),
    riqueza_media=("riqueza_promedio", "mean"),
    riqueza_desviacion=("riqueza_promedio", "std"),
    captura_media=("captura_acumulada", "mean"),
    zonas_agotadas_media=("zonas_agotadas", "mean")
)
print("=== RESULTADOS FINALES POR CANTIDAD DE PESCA ===")
print(resultado.round(2).to_string())

# Evolución promedio de las 30 réplicas por extracción.
curvas = df.groupby(["cantidad-pesca", "ticks"])[["biomasa_total", "riqueza_promedio"]].mean()

plt.figure(figsize=(6, 4))
for cantidad in [1, 5, 10, 20]:
    datos = curvas.loc[cantidad]
    plt.plot(datos.index, datos["biomasa_total"], label=f"Extracción = {cantidad}")
plt.xlabel("Ticks")
plt.ylabel("Biomasa total promedio")
plt.title("Evolución del recurso pesquero")
plt.legend()
plt.tight_layout()
plt.show()

plt.figure(figsize=(6, 4))
for cantidad in [1, 5, 10, 20]:
    datos = curvas.loc[cantidad]
    plt.plot(datos.index, datos["riqueza_promedio"], label=f"Extracción = {cantidad}")
plt.xlabel("Ticks")
plt.ylabel("Riqueza promedio por pescador")
plt.title("Extracción y riqueza de los pescadores")
plt.legend()
plt.tight_layout()
plt.show()

# Primer tick con agotamiento total, solo para las corridas que lo alcanzan.
primer_agotamiento = df[df["biomasa_total"] == 0].groupby("[run number]")["ticks"].min()
df_final["tick_agotamiento"] = df_final["[run number]"].map(primer_agotamiento)
colapso = df_final.groupby("cantidad-pesca").agg(
    corridas_agotadas=("tick_agotamiento", "count"),
    tick_agotamiento_medio=("tick_agotamiento", "mean"),
    tick_agotamiento_minimo=("tick_agotamiento", "min"),
    tick_agotamiento_maximo=("tick_agotamiento", "max")
)
print("\n=== AGOTAMIENTO TOTAL DEL RECURSO ===")
print(colapso.round(2).to_string())
print("NaN significa que ninguna corrida de ese nivel agotó completamente el recurso.")

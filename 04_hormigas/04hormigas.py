import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('04hormigasbarrido_hormigas-table.csv', skiprows=6)
df

# Tomamos el estado final de las 30 réplicas por evaporación.
df_final = df[df["ticks"] == 1000].copy()
resultado = df_final.groupby("tasa_evaporacion").agg(
    replicas=("[run number]", "count"),
    comida_media=("comida_recolectada", "mean"),
    comida_desviacion=("comida_recolectada", "std"),
    fuente_a_media=("porcentaje_fuente_a", "mean"),
    fuente_a_desviacion=("porcentaje_fuente_a", "std"),
    fuente_b_media=("porcentaje_fuente_b", "mean")
)
print("=== RESULTADOS FINALES POR EVAPORACIÓN ===")
print(resultado.round(2).to_string())

# Gráfica 1: recolección promedio y desviación estándar.
plt.figure(figsize=(6, 4))
plt.errorbar(resultado.index, resultado["comida_media"],
             yerr=resultado["comida_desviacion"], fmt="o-", capsize=4)
plt.xlabel("Tasa de evaporación")
plt.ylabel("Comida recolectada promedio")
plt.title("Evaporación y recolección de comida")
plt.tight_layout()
plt.show()

# Gráfica 2: porcentaje de viajes a cada fuente, promediado por corrida.
posiciones = range(len(resultado))
plt.figure(figsize=(6, 4))
plt.bar([x - 0.2 for x in posiciones], resultado["fuente_a_media"],
        width=0.4, label="Fuente A: cercana")
plt.bar([x + 0.2 for x in posiciones], resultado["fuente_b_media"],
        width=0.4, label="Fuente B: lejana")
plt.xticks(list(posiciones), resultado.index)
plt.xlabel("Tasa de evaporación")
plt.ylabel("Viajes promedio (%)")
plt.title("Explotación de las fuentes de comida")
plt.ylim(0, 100)
plt.legend()
plt.tight_layout()
plt.show()

# Configuración con mayor recolección promedio.
mejor_tasa = resultado["comida_media"].idxmax()
print("\n=== MAYOR RECOLECCIÓN PROMEDIO ===")
print("Tasa de evaporación:", mejor_tasa)
print(resultado.loc[[mejor_tasa]].round(2).to_string())

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('02traficobarrido_trafico-table.csv', skiprows=6)
df

df_final = df[df["ticks"] == 300].copy()

# Media y desviación estándar entre las 30 réplicas por combinación.
resultado = df_final.groupby(["p_frenado", "num_coches"]).agg(
    replicas=("[run number]", "count"),
    densidad=("densidad", "mean"),
    velocidad_media=("velocidad_promedio", "mean"),
    velocidad_desviacion=("velocidad_promedio", "std"),
    flujo_medio=("flujo_vehicular", "mean"),
    flujo_desviacion=("flujo_vehicular", "std")
)
print("=== RESULTADOS PROMEDIO EN EL TICK 300 ===")
print(resultado.round(4).to_string())
print("\nTotal de corridas:", df_final["[run number]"].nunique())
print("Máximo de colisiones registrado:", df_final["colisiones"].max())

# Separamos los dos escenarios para comparar sus curvas.
ideal = resultado.loc[0.0]
real = resultado.loc[0.3]

# Gráfica 1: densidad frente a velocidad, con desviación estándar.
plt.figure(figsize=(6, 4))
plt.errorbar(ideal["densidad"], ideal["velocidad_media"],
             yerr=ideal["velocidad_desviacion"], fmt="o-", capsize=4,
             label="p_frenado = 0.0")
plt.errorbar(real["densidad"], real["velocidad_media"],
             yerr=real["velocidad_desviacion"], fmt="o-", capsize=4,
             label="p_frenado = 0.3")
plt.xlabel("Densidad (coches / celda)")
plt.ylabel("Velocidad promedio (celdas / tick)")
plt.title("Densidad y velocidad del tráfico")
plt.legend()
plt.tight_layout()
plt.savefig("trafico_velocidad.png", dpi=150)
plt.show()

# Gráfica 2: diagrama fundamental, densidad frente a flujo.
plt.figure(figsize=(6, 4))
plt.plot(ideal["densidad"], ideal["flujo_medio"], "o-", label="p_frenado = 0.0")
plt.plot(real["densidad"], real["flujo_medio"], "o-", label="p_frenado = 0.3")
plt.xlabel("Densidad (coches / celda)")
plt.ylabel("Flujo promedio (coches / tick)")
plt.title("Diagrama fundamental del tráfico")
plt.legend()
plt.tight_layout()
plt.savefig("trafico_flujo.png", dpi=150)
plt.show()

# PREGUNTA 1. Capacidad crítica.
pico_ideal = ideal.loc[ideal["flujo_medio"].idxmax()]
pico_real = real.loc[real["flujo_medio"].idxmax()]
print("\n=== PREGUNTA 1: CAPACIDAD MÁXIMA OBSERVADA ===")
print(f"Sin frenado aleatorio: densidad {pico_ideal['densidad']:.2f}, flujo {pico_ideal['flujo_medio']:.3f}.")
print(f"Con frenado aleatorio: densidad {pico_real['densidad']:.2f}, flujo {pico_real['flujo_medio']:.3f}.")
print("Los valores corresponden a las densidades probadas en el barrido.")

# PREGUNTA 2. Impacto humano.
reduccion = (1 - pico_real["flujo_medio"] / pico_ideal["flujo_medio"]) * 100
print("\n=== PREGUNTA 2: EFECTO DEL FRENADO ALEATORIO ===")
print(f"Reducción del flujo máximo observado: {reduccion:.2f}%.")
print("El frenado aleatorio disminuye velocidad y flujo e introduce variabilidad.")
print("La desviación estándar ideal es cero en las métricas finales de este CSV;")
print("con frenado 0.3, las réplicas presentan resultados distintos.")

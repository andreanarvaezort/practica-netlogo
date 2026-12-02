import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('07boids barrido_boids-table.csv', skiprows=6)

# Estado final de las 30 réplicas por peso de alineación.
df_final = df[df["ticks"] == 500].copy()
df_final["sincronizada"] = df_final["polarizacion"] > 0.85
resultado = df_final.groupby("peso_alineacion").agg(
    replicas=("[run number]", "count"),
    polarizacion_media=("polarizacion", "mean"),
    polarizacion_desviacion=("polarizacion", "std"),
    vecinos_media=("vecinos_promedio", "mean"),
    vecinos_desviacion=("vecinos_promedio", "std"),
    corridas_sincronizadas=("sincronizada", "sum")
)
print("=== RESULTADOS FINALES POR PESO DE ALINEACIÓN ===")
print(resultado.round(4).to_string())

# Gráfica 1: transición entre desorden y movimiento sincronizado.
plt.figure(figsize=(6, 4))
plt.errorbar(resultado.index, resultado["polarizacion_media"],
             yerr=resultado["polarizacion_desviacion"], fmt="o-", capsize=4)
plt.axhline(0.85, linestyle="--", color="gray", label="Polarización = 0.85")
plt.xlabel("Peso de alineación")
plt.ylabel("Polarización promedio")
plt.title("Alineación y sincronización de la bandada")
plt.ylim(0, 1.1)
plt.legend()
plt.tight_layout()
plt.show()

# Gráfica 2: agrupamiento espacial con barras de desviación estándar.
plt.figure(figsize=(6, 4))
plt.errorbar(resultado.index, resultado["vecinos_media"],
             yerr=resultado["vecinos_desviacion"], fmt="o-", capsize=4)
plt.xlabel("Peso de alineación")
plt.ylabel("Vecinos promedio")
plt.title("Alineación y agrupamiento espacial")
plt.tight_layout()
plt.show()

# Primer valor probado cuya polarización MEDIA supera 0.85.
sincronizados = resultado[resultado["polarizacion_media"] > 0.85]
print("\n=== TRANSICIÓN OBSERVADA EN EL PROMEDIO ===")
if not sincronizados.empty:
    primer_peso = sincronizados.index.min()
    print("Primer peso evaluado con polarización media > 0.85:", primer_peso)
    print(resultado.loc[[primer_peso]].round(4).to_string())
else:
    print("Ningún peso evaluado supera 0.85 en promedio.")

print("\n=== ESCENARIO SIN ALINEACIÓN ===")
print(resultado.loc[[0.0]].round(4).to_string())
print("Polarización y vecinos no bastan para identificar remolinos; se necesita")
print("observar el movimiento o medir la rotación de los agentes.")

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('03ncendio barrido_incendio-table.csv', skiprows=6)
df

df_final = df.sort_values(["[run number]", "ticks"]).groupby("[run number]").tail(1).copy()

# Resumimos la superficie quemada y la frecuencia con que el fuego atravesó el bosque.
resultado = df_final.groupby(["cortafuegos?", "probabilidad_propagacion"]).agg(
    replicas=("[run number]", "count"),
    quemados_media=("quemados", "mean"),
    quemados_desviacion=("quemados", "std"),
    porcentaje_media=("porcentaje_quemado", "mean"),
    porcentaje_desviacion=("porcentaje_quemado", "std"),
    porcentaje_atraveso=("atraveso?", "mean"),
    ticks_media=("ticks", "mean")
)
resultado["porcentaje_atraveso"] = resultado["porcentaje_atraveso"] * 100
print("=== RESULTADOS FINALES DEL INCENDIO ===")
print(resultado.round(2).to_string())
sin_cortafuegos = resultado.loc[False]

plt.figure(figsize=(6, 4))
plt.errorbar(sin_cortafuegos.index, sin_cortafuegos["porcentaje_media"],
             yerr=sin_cortafuegos["porcentaje_desviacion"], fmt="o-", capsize=4)
plt.xlabel("Probabilidad de propagación (%)")
plt.ylabel("Superficie quemada promedio (%)")
plt.title("Propagación del incendio sin cortafuegos")
plt.xticks(sin_cortafuegos.index)
plt.ylim(0, 105)
plt.tight_layout()
plt.savefig("incendio_umbral.png", dpi=150)
plt.show()

# PREGUNTA 1. Umbral crítico.
print("\n=== PREGUNTA 1: UMBRAL DE PROPAGACIÓN ===")
print("La transición de cruce se observa alrededor del 50%-55%.")
for probabilidad in [50, 55, 60]:
    fila = sin_cortafuegos.loc[probabilidad]
    print(f"Propagación {probabilidad}%: {fila['porcentaje_media']:.2f}% quemado en promedio; "
          f"atraviesa en {fila['porcentaje_atraveso']:.2f}% de las corridas.")
casi_todo = sin_cortafuegos[sin_cortafuegos["porcentaje_media"] >= 90]
if not casi_todo.empty:
    print(f"Tomando al menos 90% quemado en promedio como 'casi todo', "
          f"el mínimo probado es {casi_todo.index.min()}% de propagación.")

# PREGUNTA 2. Cortafuegos.
print("\n=== PREGUNTA 2: EFECTO DE LOS CORTAFUEGOS ===")
print("Se añaden filas de patches no inflamables, excluidos de la propagación.")
print("Estas barreras interrumpen el avance por vecinos y pueden limitar el área quemada.")
print("El CSV no incluye corridas con cortafuegos: su efecto no está medido aquí.")

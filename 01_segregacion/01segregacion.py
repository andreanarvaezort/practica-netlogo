import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('01segregacion barrido_segregacion-table.csv', skiprows=6)
df

# Tomamos la última medición por corrida
df_final = df.sort_values(["[run number]", "ticks"]).groupby("[run number]").tail(1).copy()

# Media y desviación estándar entre las 30 réplicas de cada umbral.
resultado = df_final.groupby("umbral_similitud").agg(
    replicas=("[run number]", "count"),
    similitud_media=("similitud_real", "mean"),
    similitud_desviacion=("similitud_real", "std"),
    ticks_media=("ticks", "mean"),
    ticks_desviacion=("ticks", "std"),
    felices_media=("porcentaje_felices", "mean")
)
print("=== RESULTADOS FINALES POR UMBRAL ===")
print(resultado.round(2).to_string())

# Si no están todos felices, llegar al límite no significa haber convergido.
df_final["convergio"] = df_final["porcentaje_felices"] >= 100
convergencia = df_final.groupby("umbral_similitud")["convergio"].agg(["sum", "count"])
print("\n=== CORRIDAS QUE LOGRARON EL 100% DE FELICIDAD ===")
print(convergencia.rename(columns={"sum": "convergieron", "count": "total"}).to_string())


# Gráfica 1
plt.figure(figsize=(6, 4))
plt.errorbar(resultado.index, resultado["similitud_media"],
             yerr=resultado["similitud_desviacion"], fmt="o-", capsize=4,
             label="Similitud final media ± desviación estándar")
plt.plot(resultado.index, resultado.index, "--", color="gray", label="Referencia y = x")
plt.xlabel("Umbral de similitud (%)")
plt.ylabel("Similitud real final (%)")
plt.title("Preferencia individual y segregación final")
plt.xticks(resultado.index)
plt.ylim(0, 105)
plt.legend(fontsize=8)
plt.tight_layout()
plt.savefig("segregacion_similitud.png", dpi=150)
plt.show()


# Gráfica 2: con umbral 80 se registra el límite de 500, no una convergencia.
plt.figure(figsize=(6, 4))
plt.plot(resultado.index, resultado["ticks_media"], "o-", label="Ticks finales promedio")
plt.axhline(500, linestyle="--", color="gray", label="Límite de 500 ticks")
sin_convergencia = convergencia[convergencia["sum"] == 0].index
plt.scatter(sin_convergencia, resultado.loc[sin_convergencia, "ticks_media"],
            color="red", label="Ninguna réplica converge", zorder=3)
plt.xlabel("Umbral de similitud (%)")
plt.ylabel("Ticks promedio hasta converger o alcanzar el límite")
plt.title("Tiempo de convergencia y límite de simulación")
plt.xticks(resultado.index)
plt.legend(fontsize=8)
plt.tight_layout()
plt.savefig("segregacion_ticks.png", dpi=150)
plt.show()

print("\n=== PREGUNTA 1: UMBRAL DEL 30% ===")
print(f"Similitud real media: {resultado.loc[30, 'similitud_media']:.2f}%.")
print("El umbral es un mínimo individual; las mudanzas y sus efectos sobre otros")
print("vecinos generan agrupaciones y una similitud colectiva mucho mayor.")

print("\n=== PREGUNTA 2: COLAPSO DE LA CONVERGENCIA ===")
print("Con umbral 80%, ninguna de las 30 corridas converge antes del límite.")
print(f"Felicidad final media en 80%: {resultado.loc[80, 'felices_media']:.2f}%.")
print(f"Con umbral 70%, el tiempo medio de convergencia es {resultado.loc[70, 'ticks_media']:.2f} ticks.")
print("La caída de similitud al 80% corresponde a un estado aún insatisfecho,")
print("no a una integración estable de la población.")

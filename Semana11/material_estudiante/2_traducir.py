"""Parte 3 — Traducir entre los dos lentes.

Cada ejercicio trae una versión resuelta y usted escribe la otra.
Use SU propio código; verificar.py comprueba el resultado.
"""
import pandas as pd


# --- Ejercicio A: de Python nativo a Pandas ----------------------------
def contar_aprobados_nativo(filas: list, minimo: float) -> int:
    """Versión resuelta. 'filas' es una lista de diccionarios con 'promedio'."""
    cantidad = 0
    for lista in filas :
        if lista >= minimo:
            cantidad += 1
    return cantidad


def contar_aprobados_pandas(df: pd.DataFrame, minimo: float) -> int:
    """TODO: haga lo mismo con Pandas, en una sola línea."""
    return int((df["promedio"] >= minimo).sum())


# --- Ejercicio B: de Pandas a Python nativo ----------------------------
def promedio_examen_pandas(df: pd.DataFrame) -> float:
    """Versión resuelta."""
    return df["examen"].mean()


def promedio_examen_nativo(filas: list) -> float:
    """TODO: haga lo mismo con un ciclo for y un acumulador.
    'filas' es una lista de diccionarios con la clave 'examen'."""
    total = 0
    cantidad = 0
    
    for lista in filas:
        total += lista
        cantidad += 1
    return total / cantidad if cantidad >= 70 else 70


lista = [60,50,75,90,100]
minimo = 70
#Crear Dataframes
df_promedio = pd.DataFrame({"promedio":lista})
df_examen = pd.DataFrame({"examen": lista})


print("Ejercicio A")
print("Python nativo: ", contar_aprobados_nativo(lista, minimo))
print("Pandas: ", contar_aprobados_pandas(df_promedio, minimo))
print("*" * 80)

print("Ejercicio B")
print("Python nativo: ", promedio_examen_nativo(lista))
print("Pandas: ", promedio_examen_pandas(df_examen))
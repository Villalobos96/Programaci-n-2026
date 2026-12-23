import pandas as pd
from pathlib import Path

# Vamos a obtener la ubicación de mi carpeta
carpeta_proyecto = Path(__file__).parent

# Se va a proceder a crear la ruta 

ruta = carpeta_proyecto / "datos" / "exclusion_2024.xlsx"

def cargar_datos():
    
    df = pd.read_excel(ruta, sheet_name="C10", header=None)
    
    return df

def cargar_porcentajes():
    # Se va leer la hoja C11 de nuestra base de datos
    df = pd.read_excel(ruta, sheet_name="C11", header=None)
    
    return df




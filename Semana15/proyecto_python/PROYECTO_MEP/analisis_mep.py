#=====================================================
#PROYECTO: EXCLUSION ESTUDIANTIL DE PUNTARENAS
#FUENTE: Ministerio de Educación Pública
#=====================================================

import pandas as pd
from pathlib import Path

#1. Identificar la carpeta de trabajo 
carpeta_proyecto = Path(__file__).parent

#2. Construir la ruta del archivo csv
ruta = carpeta_proyecto / "datos" / "exclusion_2024.xlsx"

#3. Comprobar si el archivo existe
print("Ruta del archivo: ", ruta )
print("Existe el archivo: ", ruta.exists())

#4. Leer el archivo
df =pd.read_excel(ruta)

#5. Mostrar las primeras cinco filas 
print("\nPrimeras cinco filas: ")
print(df.head())

#6. Mostar el tamaño de la base de datos
print("\nTamaño de la base: ")
print(df.shape)

#7. Mostrar los nombres de las columnas
print("\nNombres de las columnas: ")

#8. Mostrar informacion general
print("\nInformación general: ")
print(df.info())

# Revisamos los nombres de las hojas del archivo
excel = pd.ExcelFile(ruta)
print("\nNombres de las hojas del archivo: ")
print(excel.sheet_names)

#Leemos la hoja INDICE sin establecer encabezados
df_indice = pd.read_excel(
    ruta,
    sheet_name="INDICE",
    header=None
)

print("\nCONTENIDO DE LA HOJA INDICE: ")
print(df_indice.to_string(index=False, header=False))

#Paso para leer la hoja c10
df_c10 = pd.read_excel(
    ruta,
    sheet_name = "C10",
    header = None
)

print("\nTAMAÑO DE LA HOJA C10: ")
print(df_c10.shape)

print("\nCONTENIDO DE LA HOJA C10: ")
print(df_c10.head(25).to_string(index=False, header=False))

#Mostramos los nombres de las direcciones reginales
print("\nDIRECCIONES REGIONALES: ")
print(df_c10.iloc[:,0].dropna().to_string(index=False)) #iloc[] selecciona todas las filas de la primera columna, dropna() elimina las celdas vacias,to_string muestra rasultados completos

#Direcciones regionales que vamos a estudiar
direcciones_puntarenas = [
    "Puntarenas",
    "Coto",
    "Aguirre",
    "Grande de Térraba",
    "Peninsular"
]

#Seleccionamos las filas a estudiar
df_puntarenas = df_c10[
    df_c10.iloc[:,0].isin(direcciones_puntarenas) #.isin() Comprueba cuales nombres de la columna aparecen en nuestra lista
]

print("\nDATOS DE LAS DIRECCIONES REGIONALES: ")
print(df_puntarenas.to_string(index=False, header=False))

#Se va a proceder a asignar nombres a las columnas
nombres_columnas = [
    "Direccion_Regional",
    "Total",
    "Preescolar",
    "I_II_Ciclos",
    "Escuelas_Nocturnas",
    "Total_III_Ciclo_Diversificada",
    "Academica_Diurna",
    "Tecnica_Diurna",
    "Academica_Nocturna",
    "Tecnica_Nocturna",
    "Columna_11",
    "Columna_12"
]
#Asignamos los nombres a la tabla
df_puntarenas.columns = nombres_columnas

print("\nTABLA ORGANIZADA: ")
print(df_puntarenas.to_string(index=False))
df_puntarenas = df_puntarenas.dropna(axis=1 , how="all") #Dropna elimina datos vacion, axis= 1 indica que queremos trabajar con columnas, how="all" elimina unicamente las columnas donde todos los valores estan vacios 
print("\nTABLA SIN COLUMNAS VACIAS: ")
print(df_puntarenas.to_string(index=False))

#Nesecitamos leer la hoja 11
df_c11 = pd.read_excel(
    ruta,
    sheet_name="C11",
    header=None
)

#Se va a mostrar las primeras 25 filas 
print("\nCONTENIDO DE LAS FILAS: ")
print(df_c11.head(25).to_string(index=False, header=False))

# Seleccionamos las cinco direcciones regionales
df_c11_puntarenas = df_c11[
    df_c11.iloc[:, 0].isin(direcciones_puntarenas)
].copy()

# Conservamos las primeras 10 columnas
df_c11_puntarenas = df_c11_puntarenas.iloc[:, :10]

# Asignamos los nombres de las columnas
df_c11_puntarenas.columns = nombres_columnas[:10]

print("\nPORCENTAJES DE EXCLUSION POR DIRECCION REGIONAL:")
print(df_c11_puntarenas.to_string(index=False))

# Seleccionamos las columnas que queremos comparar
comparacion = df_puntarenas[
    ["Direccion_Regional", "Total"] #merge() permite unir dos tablas
].merge(
    df_c11_puntarenas[["Direccion_Regional", "Total"]],
    on="Direccion_Regional", # on="Direccion_Regional" indica que ambas tablas se relacionan mediante el nombre de la region
    suffixes=("_Cantidad", "_Porcentaje") # suffixes diferencia las columnas que tiene el mismo nombre
)

print("\nCOMPARACION DE CANTIDADES Y PORCENTAJES:")
print(comparacion.to_string(index=False))

# Ordenamos las regiones de mayor a menor porcentaje, sort_values() ordena los registros de una tabla, by="total_procentaje" indica la columna que utilizaremos para ordenar, ascendig=False significa que el orden es ascendente, del valor mas alto al bajo
comparacion = comparacion.sort_values(
    by="Total_Porcentaje",
    ascending=False
)

print("\nREGIONES ORDENADAS POR PORCENTAJE:")
print(comparacion.to_string(index=False))

#Calcular el porcentaje promedio 

promedio = comparacion["Total_Porcentaje"].mean()

# Identificar el porcentaje más alto
mayor = comparacion["Total_Porcentaje"].max()

# Identificar el porcentaje más bajo
menor = comparacion["Total_Porcentaje"].min()

print("RESUMEN ESTADISTICO")
print("-" * 60)

print("Porcentaje promedio:", round(promedio, 2), "%")
print("Porcentaje más alto:", round(mayor, 2), "%")
print("Porcentaje más bajo:", round(menor, 2), "%")

print("-"* 60)

# Seleccionar las columnas de los niveles educativos
niveles = df_puntarenas[
    [
        "Preescolar",
        "I_II_Ciclos",
        "Academica_Diurna",
        "Tecnica_Diurna",
        "Academica_Nocturna",
        "Tecnica_Nocturna"
    ]
]

# Sumar las cantidades de cada nivel educativo
total_niveles = niveles.sum()

# Ordenar de mayor a menor
total_niveles = total_niveles.sort_values(
    ascending=False
)

print("EXCLUSION POR NIVEL EDUCATIVO:")
print(total_niveles)








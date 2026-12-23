import pandas as pd
from datos import cargar_datos
from datos import cargar_porcentajes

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

#Se va a cargar la información del archivo de excel


def seleccionar_regiones(df):

    direcciones = ["Puntarenas", "Coto","Aguirre","Grande de Térraba","Peninsular"]
    
    df_regiones = df[df.iloc[:,0].isin(direcciones)].copy()
    return df_regiones 



def preparar_regiones(df):
    #Se selecionaran las cinco direcciones que necesitamos
    df_regiones = seleccionar_regiones(df)
    
    #Se va a proceder a asignar columnas nombres
    df_regiones.columns = nombres_columnas
    
    #Se eliminara las columnas vacias
    df_regiones = df_regiones.dropna(axis=1, how="all") #Dropna elimina datos vacion, axis= 1 indica que queremos trabajar con columnas, how="all" elimina unicamente las columnas donde todos los valores estan vacios
    
    return df_regiones

def preparar_porcentajes(df):
    #Se seleccionaran las cinco direcciones regionales
    df_regiones = seleccionar_regiones(df)
    
    #Se conservaran las diez columnas
    df_regiones = df_regiones.iloc[:, :10].copy() #Se seleccionaron diez columnas y creamos una copia independiente
    
    #Se asigna nombre a las columnas
    df_regiones.columns = nombres_columnas[:10]
    
    return df_regiones





#print("\nPORCENTAJES DE EXCLUSION POR REGION")
#print(resultado_porcentajes.to_string(index=False))

def calcular_exclusion_por_region(df):
    
    #Se preparara los datos de las regiones
    df_regiones = preparar_regiones(df)
    
    #Se selecionara la dirección regional y los totales
    resultado = df_regiones[["Direccion_Regional", "Total"]].copy()
    
    #Se ordenara de mayor a menor 
    resultado = resultado.sort_values(by="Total", ascending=False)
    
    return resultado


def unir_datos_regionales(df_c10, df_c11):
    #Preparar los datos de ambas hojas
    datos_cantidad = preparar_regiones(df_c10)
    datos_porcentajes = preparar_porcentajes(df_c11)
    
    #Se seleccionaran las columnas necesarias
    cantidad = datos_cantidad[["Direccion_Regional", "Total"]].copy()
    
    porcentajes = datos_porcentajes[["Direccion_Regional", "Total"]].copy()
    
    #Se va a proceder a cambiar el nombre de la columna total porcentajes 
    porcentajes = porcentajes.rename(columns={"Total": "Porcentaje"})
    
    resultado = pd.merge(cantidad,porcentajes,on="Direccion_Regional") # El merge permite unir dos tablas 
    
    return resultado

def ordenar_por_porcentajes(df):
    # Ordenar las regiones de mayor a menor
    resultado = df.sort_values(by="Porcentaje", ascending=False)
    return resultado


def obtener_extremos(df):

    # Obtener la región con mayor porcentaje
    mayor = df.loc[df["Porcentaje"].idxmax()]

    # Obtener la región con menor porcentaje
    menor = df.loc[df["Porcentaje"].idxmin()]

    return mayor, menor

def obtener_extremos_cantidad(df):

    # Obtener la región con mayor cantidad
    mayor = df.loc[df["Total"].idxmax()]

    # Obtener la región con menor cantidad
    menor = df.loc[df["Total"].idxmin()]

    return mayor, menor

def calcular_promedio(df):
    promedio = df["Porcentaje"].mean()
    return promedio



if __name__=="__main__":

    # Cargar los datos de ambas hojas
    df_c10 = cargar_datos()
    df_c11 = cargar_porcentajes()

    # Unir las cantidades y los porcentajes
    resultado = unir_datos_regionales(df_c10, df_c11)

    #Obtener el promedio de los porcentajes
    promedio = calcular_promedio(resultado)


    # Obtener los extremos del porcentaje
    mayor, menor = obtener_extremos(resultado)

    # Obtener los extremos de cantidad
    mayor_cantidad, menor_cantidad = obtener_extremos_cantidad(resultado)

    # Ordenar los porcentajes
    resultado_ordenado = ordenar_por_porcentajes(resultado)

    # Mostrar los resultados
    print("\nCANTIDAD Y PORCENTAJE DE EXCLUSION POR REGION")
    print(resultado.to_string(index=False))

    print("\nREGIONES ORDENADAS POR PORCENTAJE DE EXCLUSION")
    print(resultado_ordenado.to_string(index=False))

    print("\nANALISIS DE LOS EXTREMOS")

    print(
        f"Mayor porcentaje: {mayor['Direccion_Regional']} "
        f"con {mayor['Porcentaje']:.2f}%"
    )

    print(
        f"Menor porcentaje: {menor['Direccion_Regional']} "
        f"con {menor['Porcentaje']:.2f}%"
    )

    print("\nANALISIS DE LAS CANTIDADES")

    print(
        f"Mayor cantidad: {mayor_cantidad['Direccion_Regional']} "
        f"con {mayor_cantidad['Total']} estudiantes"
    )

    print(
        f"Menor cantidad: {menor_cantidad['Direccion_Regional']} "
        f"con {menor_cantidad['Total']} estudiantes"
    )

    print(f"\nPromedio de exclusión: {promedio:.2f}%")
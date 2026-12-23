"""Objetivo general.

Analizar la cantidad y el porcentaje de exclusión intra-anual estudiantil durante el curso lectivo 2024
en las direcciones regionales de educación de la provincia de Puntarenas, mediante el uso de Python y Pandas
para identificar diferencias y tendencias en los resultados obtenidos.

Mi proyecto contempla los distintos niveles de enseñanza de la educación tradicional

*** 1.Muestra cantidad de exclusión por región
***2.Regiones ordenadas por porcentaje de exclusión
*** 3.Muestra un resumen del analisis de exclusión
*** 4. finaliza
*** 5. Muestra un grafico


"""


from datos import cargar_datos
from datos import cargar_porcentajes
from analisis import calcular_exclusion_por_region
from analisis import unir_datos_regionales
from analisis import ordenar_por_porcentajes
from analisis import obtener_extremos
from analisis import obtener_extremos_cantidad
from analisis import calcular_promedio
from graficar import graficar_porcentajes

print("="*60)
print("ANALISIS DE EXCLUSIÓN ESTUDIANTIL")
print("="* 60)


while True:
    try:
        
        nombre = input("Ingrese un nombre: ").strip()
        if not nombre:
            raise ValueError("El nombre no puede estar vacío.")
        if not nombre.replace(" ","").isalpha(): # .isalpha() comprueba que el texto contenga letras
            raise ValueError("Debe ingresar un nombre utilizando solamente letras.")
        
        print("Bienvenido al analisis: ", nombre)
        break
    except ValueError as error:
        print("Error: ", error)
        print("Intente de nuevo.")
        
# cargar los datos del MEP
df_c10 = cargar_datos()
df_c11 = cargar_porcentajes()
print()
print("MENÚ PRINCIPAL")
print("1. Consultar datos de la exclusión: ")
print("2. Consultar regiones ordenadas: ")
print("3. Consultar resumen del análisis: ")
print("4. Mostrar gráfico de exclusión")
print("5. Mostrar las cinco regionales de Puntarenas:")
print("6. Salir")

while True:
    try:
        
        opcion = int(input("Seleccione una opción (1-6): "))

        if opcion < 1 or opcion >6:
            print("Error: Debe seleccionar una opción entre 1 y 5.")
            continue
    except ValueError:
        print("Error: Debe ingresar un número entero.")
        continue
    print("Usted seleccionó la opcion: ", opcion)
    
    
    if opcion == 1:
        print("\nCANTIDAD DE EXCLUSIÓN POR REGIÓN.")
        
        resultado = calcular_exclusion_por_region(df_c10)
        print(resultado.to_string(index=False))
        
    elif opcion == 2:
        print("\nREGIONES ORDENADAS POR PORCENTAJE DE EXCLUSIÓN.")
        
        
        resultado = unir_datos_regionales(df_c10,df_c11)
        resultado_ordenado = ordenar_por_porcentajes(resultado)
        print(resultado_ordenado.to_string(index=False))
        
    elif opcion == 3:
        print("\nRESUMEN DEL ANALISIS DE EXCLUSIÓN.")
        
        
        resultado = unir_datos_regionales(df_c10,df_c11)
        mayor,menor = obtener_extremos(resultado)
        mayor_cantidad,menor_cantidad = obtener_extremos_cantidad(resultado)
        promedio = calcular_promedio(resultado)
        print("\nANALISIS DE LOS EXTREMOS POR PORCENTAJE")
        print(f"Mayor porcentaje: {mayor['Direccion_Regional']} ",f"con {mayor['Porcentaje']:.2f}%")
        print(
        f"Menor porcentaje: {menor['Direccion_Regional']} ",f"con {menor['Porcentaje']:.2f}%")

        print("\nANALISIS DE LAS CANTIDADES")

        print(f"Mayor cantidad: {mayor_cantidad['Direccion_Regional']} ",f"con {mayor_cantidad['Total']} estudiantes")

        print(f"Menor cantidad: {menor_cantidad['Direccion_Regional']} ",f"con {menor_cantidad['Total']} estudiantes")

        print(f"\nPromedio de exclusion: {promedio:.2f}%")

    
    elif opcion == 4:
        print("\nGRÁFICO DE PORCENTAJE DE EXCLUSIÓN")
        
        resultado = unir_datos_regionales(df_c10,df_c11)
        resultado_ordenado = ordenar_por_porcentajes(resultado)
        graficar_porcentajes(resultado_ordenado)
    
    
    elif opcion == 5:
            print("\nDIRECCIONES REGIONALES SELECCIONADAS")
            print("="* 60)
            
            direcciones = direcciones = ["Puntarenas", "Coto","Aguirre","Grande de Térraba","Peninsular"]
            
            for region in direcciones:
                print(region)
    
    
    elif opcion == 6:
        
        print("Gracias por utilizar el programa.")
        break 
    
    
    else:
        print("Opción no válida")
    

    
            
            



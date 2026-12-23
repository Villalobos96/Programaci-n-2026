import matplotlib.pyplot as plt

def graficar_porcentajes(df):
    
    regiones = df["Direccion_Regional"]
    porcentajes = df["Porcentaje"]
    
    plt.bar(regiones,porcentajes)
    
    plt.title("Porcentajes de excluión por región")
    plt.xlabel("Dirección Regional")
    plt.ylabel("Porcentaje de Exclusión")
    
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    plt.show()
    
    
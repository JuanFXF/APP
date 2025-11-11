import pandas as pd  # Biblioteca principal para manipulación de datos en DataFrames
#import sqlite3  # Para conectar y trabajar con bases de datos SQLite
#import matplotlib.pyplot as plt  # Para generar visualizaciones gráficas

global archivoCSV
def Inicializar():
    global variable
    global ruta_csv
    global rutaBD
    global ruta_excel
    global conn

    ruta_csv = "db/Clientes.csv"

def cargarVarible():
    global variable
    df = pd.DataFrame(variable)
    return df

def CrearArchivoCSV():
    global archivoCSV
    df = pd.read_csv = "ruta_csv"
    return df

def verDF(titulo, df):
    print(f"--- [{titulo}] ------------")
    print(df)
    print("\n")

if __name__ == '__main__':
    Inicializar()
    d_variable = cargarVarible()
    verDF("VARIABLE", d_variable)

    d_csv = cargarCSV()
    verDF("CSV", d_csv)
 #   verResultado("CSV",df_CSV)

 #    DesconectarBD()
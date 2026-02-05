import pandas as pd
import pyodbc

print("Pandas y pyodbc listos para ETL")

# Rutas de archivos
ruta_productos = "data/productos.csv"
ruta_clientes = "data/clientes.csv"
ruta_encuestas = "data/encuestas.csv"
ruta_comentarios = "data/comentarios_sociales.csv"
ruta_resenas = "data/resenas_web.csv"
ruta_fuentes = "data/fuentes.csv"


# Lectura de CSV
productos_df = pd.read_csv(ruta_productos)
clientes_df = pd.read_csv(ruta_clientes)
encuestas_df = pd.read_csv(ruta_encuestas)
comentarios_df = pd.read_csv(ruta_comentarios)
resenas_df = pd.read_csv(ruta_resenas)
fuentes_df = pd.read_csv(ruta_fuentes)


# Verificación básica
print("Productos:", productos_df.shape)
print("Clientes:", clientes_df.shape)
print("Encuestas:", encuestas_df.shape)
print("Comentarios sociales:", comentarios_df.shape)
print("Reseñas web:", resenas_df.shape)
print("Fuentes:", fuentes_df.shape)

# Limpieza básica
productos_df = productos_df.drop_duplicates()
clientes_df = clientes_df.drop_duplicates()
encuestas_df = encuestas_df.drop_duplicates()
comentarios_df = comentarios_df.drop_duplicates()
resenas_df = resenas_df.drop_duplicates()
fuentes_df = fuentes_df.drop_duplicates()

# Normalización de texto
productos_df.columns = productos_df.columns.str.lower()
clientes_df.columns = clientes_df.columns.str.lower()
encuestas_df.columns = encuestas_df.columns.str.lower()
comentarios_df.columns = comentarios_df.columns.str.lower()
resenas_df.columns = resenas_df.columns.str.lower()
fuentes_df.columns = fuentes_df.columns.str.lower()

print("Transformación aplicada correctamente")

try:
    conexion = pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=WFH-GPERDOMO\\SQLEXPRESS;"
        "DATABASE=sistema_piso_analisis_piso_opiniones;"
        "Trusted_Connection=yes;"
    )
    cursor = conexion.cursor()
    print("Conectado a SQL Server correctamente")

except Exception as e:
    print("No se pudo conectar a la base de datos")
    print("Motivo:", e)



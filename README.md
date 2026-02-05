# Proyecto ETL de Opiniones

## Descripción
Este proyecto consiste en un proceso ETL (Extract, Transform, Load) desarrollado en Python.
El objetivo es extraer datos desde archivos CSV, transformarlos y cargarlos en una base de datos SQL Server
para su posterior análisis.

El proyecto fue realizado con fines académicos.

---

## Tecnologías utilizadas
- Python 3
- Pandas
- PyODBC
- SQL Server Express
- Visual Studio Code

---

## Estructura del proyecto

etl_opiniones/
│
├── data/
│   ├── productos.csv
│   ├── clientes.csv
│   ├── encuestas.csv
│   ├── comentarios_sociales.csv
│   ├── resenas_web.csv
│   └── fuentes.csv
│
├── etl.py
├── requirements.txt
└── README.md

---

## Requisitos
- Python instalado
- SQL Server Express
- ODBC Driver 17 for SQL Server
- Librerías de Python:
  - pandas
  - pyodbc

---

## Ejecución del proyecto

1. Clonar o descargar el repositorio.
2. Crear la base de datos en SQL Server.
3. Verificar la cadena de conexión en `etl.py`.
4. Ejecutar el script ETL desde la consola:

```bash
python etl.py

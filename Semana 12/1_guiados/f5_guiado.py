"""FILTRO 5 · GUIADO — Columna nueva, elegir columnas y ordenar

PASOS
  1. Importe pandas y cargue el CSV en datos.
  2. Cree la columna "Saldo": nacimientos menos defunciones.
  3. saldo_bajo: con loc, filas con Saldo menor que 30000 y solo las columnas "Año" y "Saldo".
  4. ordenados: datos ordenados por "Saldo" de menor a mayor.
  5. Muestre saldo_bajo y las primeras 5 filas de ordenados.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py g5
"""

# Escriba TODO su código debajo de esta línea
import pandas as pd
import numpy as np

from pathlib import Path


def cargadatos(archivo = "nacimientos_defunciones.csv"):
  RUTA = Path(__file__).parent / archivo
  df = pd.read_csv(RUTA)
  
  return df

#Filtro simple de filas con pandas
datos = cargadatos()
datos["Saldo"] = datos["Nacimientos"] - datos["Defunciones"]
print(datos.head())

#Filtro de filas con loc {loc: sirve para filtrar filas y columnas}
filtro = datos["Saldo"] < 30000
columnas = ["Año", 'Saldo']
saldo_bajo = datos.loc[filtro, columnas]
ordenados = datos.sort_values("Saldo", ascending=True)

print("Nacimientos menores a 30000: \n", saldo_bajo)
print("Nacimientos de datos ordenados por Saldo mas bajo: \n", ordenados.head())


ordenados = datos.sort_values("Saldo", ascending=False)
print("Nacimientos de datos ordenados por Saldo mas alto: \n", ordenados.head(5))

filtro = datos["Saldo"].idxmin()
anio_min = datos.loc[filtro] # type: ignore

print(f"El año con menor saldo es: {anio_min['Año']} con un saldo de {anio_min['Saldo']:,.0f}")

datos['Cambio_anual'] = datos['Saldo'].diff()

#Definir condiciones para la columna nueva
codiciones = [
  datos['Cambio_anual'] > 0,
  datos['Cambio_anual'] < 0,
  datos['Cambio_anual'] == 0
]

#definir las etiquetas para cada condición
etiquetas = [
  "Crecimiento positivo",
  "Decrecimiento",
  "Crecimiento nulo"
]
datos['Indicador'] = np.select(codiciones, etiquetas, default="Sin datos")
print(datos.head())
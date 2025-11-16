"""
Script para generar dataset sintético de ventas de videojuegos
Este dataset simula datos realistas del mercado de videojuegos
"""

import pandas as pd
import numpy as np
from datetime import datetime
import random

# Configurar semilla para reproducibilidad
np.random.seed(42)
random.seed(42)

# Definir listas de datos realistas
nombres_base = [
    "Legends", "Warriors", "Quest", "Chronicles", "Adventure", "Battle",
    "Heroes", "Masters", "Kingdom", "Fantasy", "Racing", "Sports",
    "Ultimate", "Super", "Mega", "Dark", "Light", "Shadow", "Dragon",
    "Final", "Grand", "Epic", "Monster", "Ninja", "Samurai", "Arena"
]

sufijos = [
    "X", "2024", "Remastered", "Deluxe", "Origins", "Returns",
    "Revolution", "Evolution", "Premium", "Gold", "Ultimate Edition",
    "V", "III", "2", "3", "4"
]

plataformas = ["PS5", "PS4", "Xbox Series X", "Xbox One", "Nintendo Switch",
               "PC", "Mobile"]

generos = ["Acción", "Aventura", "RPG", "Deportes", "Estrategia",
           "Shooter", "Simulación", "Puzzle", "Plataformas", "Terror"]

publishers = ["Electronic Arts", "Ubisoft", "Activision", "Nintendo",
              "Sony Interactive", "Microsoft", "Take-Two", "Square Enix",
              "Bandai Namco", "Capcom", "SEGA", "Indie Studios"]

# Generar dataset
n_juegos = 500

datos = {
    'Nombre': [],
    'Plataforma': [],
    'Genero': [],
    'Año_Lanzamiento': [],
    'Publisher': [],
    'Ventas_NA': [],      # Norteamérica (millones)
    'Ventas_EU': [],      # Europa (millones)
    'Ventas_JP': [],      # Japón (millones)
    'Ventas_Otros': [],   # Resto del mundo (millones)
    'Ventas_Globales': [],
    'Calificacion_Usuarios': [],  # 0-100
    'Precio_USD': []
}

for i in range(n_juegos):
    # Generar nombre único
    nombre = f"{random.choice(nombres_base)} {random.choice(sufijos)}"
    datos['Nombre'].append(nombre)

    # Plataforma
    plataforma = random.choice(plataformas)
    datos['Plataforma'].append(plataforma)

    # Género
    genero = random.choice(generos)
    datos['Genero'].append(genero)

    # Año (últimos 10 años)
    año = random.randint(2014, 2024)
    datos['Año_Lanzamiento'].append(año)

    # Publisher
    publisher = random.choice(publishers)
    datos['Publisher'].append(publisher)

    # Generar ventas con distribución realista
    # Los juegos más nuevos y de ciertas plataformas venden más
    factor_año = 1 + (año - 2014) * 0.05
    factor_plataforma = {
        'PS5': 1.3, 'PS4': 1.2, 'Xbox Series X': 1.1,
        'Xbox One': 1.0, 'Nintendo Switch': 1.4,
        'PC': 0.9, 'Mobile': 0.6
    }

    # Ventas base modificadas por factores
    base = np.random.gamma(2, 2) * factor_año * factor_plataforma[plataforma]

    ventas_na = round(base * np.random.uniform(0.35, 0.45), 2)
    ventas_eu = round(base * np.random.uniform(0.25, 0.35), 2)
    ventas_jp = round(base * np.random.uniform(0.15, 0.25), 2)
    ventas_otros = round(base * np.random.uniform(0.10, 0.20), 2)

    datos['Ventas_NA'].append(ventas_na)
    datos['Ventas_EU'].append(ventas_eu)
    datos['Ventas_JP'].append(ventas_jp)
    datos['Ventas_Otros'].append(ventas_otros)
    datos['Ventas_Globales'].append(round(ventas_na + ventas_eu + ventas_jp + ventas_otros, 2))

    # Calificación de usuarios (distribución normal centrada en 70)
    calificacion = int(np.clip(np.random.normal(70, 15), 0, 100))
    datos['Calificacion_Usuarios'].append(calificacion)

    # Precio según plataforma y año
    precio_base = 59.99 if plataforma != 'Mobile' else 9.99
    precio = round(precio_base * np.random.uniform(0.5, 1.2), 2)
    datos['Precio_USD'].append(precio)

# Crear DataFrame
df = pd.DataFrame(datos)

# Agregar algunas columnas calculadas
df['Ratio_Calidad_Precio'] = round(df['Calificacion_Usuarios'] / df['Precio_USD'], 2)
df['Ventas_por_Año'] = round(df['Ventas_Globales'] / (2025 - df['Año_Lanzamiento']).clip(lower=1), 2)

# Guardar dataset
df.to_csv('data/videojuegos_ventas.csv', index=False, encoding='utf-8')

print("=" * 60)
print("✅ DATASET GENERADO EXITOSAMENTE")
print("=" * 60)
print(f"\n📊 Total de juegos: {len(df)}")
print(f"📅 Período: {df['Año_Lanzamiento'].min()} - {df['Año_Lanzamiento'].max()}")
print(f"💰 Ventas globales totales: ${df['Ventas_Globales'].sum():.2f} millones")
print(f"\n🎮 Primeros registros:\n")
print(df.head(10).to_string(index=False))
print(f"\n📈 Estadísticas descriptivas:")
print(df.describe())

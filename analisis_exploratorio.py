"""
ANÁLISIS EXPLORATORIO DE DATOS (EDA) - Mercado de Videojuegos
==============================================================

Este script realiza un análisis completo del mercado de videojuegos,
respondiendo preguntas clave de negocio y generando insights.
"""

import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

print("=" * 80)
print("📊 ANÁLISIS EXPLORATORIO DEL MERCADO DE VIDEOJUEGOS")
print("=" * 80)

# ============================================================================
# 1. CARGA Y EXPLORACIÓN INICIAL DE DATOS
# ============================================================================
print("\n🔹 PASO 1: Carga y Exploración Inicial\n")

df = pd.read_csv('data/videojuegos_ventas.csv')

print(f"✓ Dataset cargado exitosamente")
print(f"✓ Dimensiones: {df.shape[0]} filas x {df.shape[1]} columnas")
print(f"\n📋 Columnas disponibles:")
for i, col in enumerate(df.columns, 1):
    print(f"   {i:2d}. {col}")

# ============================================================================
# 2. CALIDAD DE DATOS
# ============================================================================
print("\n" + "=" * 80)
print("🔹 PASO 2: Calidad de Datos\n")

print("Valores faltantes por columna:")
valores_faltantes = df.isnull().sum()
if valores_faltantes.sum() == 0:
    print("   ✓ No hay valores faltantes - ¡Dataset limpio!")
else:
    print(valores_faltantes[valores_faltantes > 0])

print(f"\nValores duplicados: {df.duplicated().sum()}")

# Tipos de datos
print("\n📊 Tipos de datos:")
print(df.dtypes)

# ============================================================================
# 3. ESTADÍSTICAS DESCRIPTIVAS
# ============================================================================
print("\n" + "=" * 80)
print("🔹 PASO 3: Estadísticas Descriptivas\n")

print("VENTAS GLOBALES:")
print(f"   • Total: ${df['Ventas_Globales'].sum():,.2f} millones")
print(f"   • Media: ${df['Ventas_Globales'].mean():.2f} millones por juego")
print(f"   • Mediana: ${df['Ventas_Globales'].median():.2f} millones")
print(f"   • Desv. Est.: ${df['Ventas_Globales'].std():.2f} millones")
print(f"   • Mínimo: ${df['Ventas_Globales'].min():.2f} millones")
print(f"   • Máximo: ${df['Ventas_Globales'].max():.2f} millones")

print("\nCALIFICACIONES:")
print(f"   • Promedio: {df['Calificacion_Usuarios'].mean():.1f}/100")
print(f"   • Mejor juego: {df['Calificacion_Usuarios'].max()}/100")
print(f"   • Peor juego: {df['Calificacion_Usuarios'].min()}/100")

# ============================================================================
# 4. ANÁLISIS POR PLATAFORMA
# ============================================================================
print("\n" + "=" * 80)
print("🔹 PASO 4: Análisis por Plataforma\n")

ventas_plataforma = df.groupby('Plataforma').agg({
    'Ventas_Globales': ['sum', 'mean', 'count'],
    'Calificacion_Usuarios': 'mean'
}).round(2)

ventas_plataforma.columns = ['Ventas_Totales', 'Ventas_Promedio', 'Num_Juegos', 'Calificacion_Media']
ventas_plataforma = ventas_plataforma.sort_values('Ventas_Totales', ascending=False)

print("🎮 RENDIMIENTO POR PLATAFORMA:")
print(ventas_plataforma.to_string())

print(f"\n💎 Plataforma líder: {ventas_plataforma.index[0]} con ${ventas_plataforma['Ventas_Totales'].iloc[0]:.2f}M")

# ============================================================================
# 5. ANÁLISIS POR GÉNERO
# ============================================================================
print("\n" + "=" * 80)
print("🔹 PASO 5: Análisis por Género\n")

ventas_genero = df.groupby('Genero').agg({
    'Ventas_Globales': ['sum', 'mean', 'count'],
    'Calificacion_Usuarios': 'mean',
    'Precio_USD': 'mean'
}).round(2)

ventas_genero.columns = ['Ventas_Totales', 'Ventas_Promedio', 'Num_Juegos', 'Calificacion_Media', 'Precio_Promedio']
ventas_genero = ventas_genero.sort_values('Ventas_Totales', ascending=False)

print("🎯 RENDIMIENTO POR GÉNERO:")
print(ventas_genero.to_string())

print(f"\n🏆 Género más rentable: {ventas_genero.index[0]} (${ventas_genero['Ventas_Totales'].iloc[0]:.2f}M)")

# ============================================================================
# 6. ANÁLISIS TEMPORAL
# ============================================================================
print("\n" + "=" * 80)
print("🔹 PASO 6: Análisis Temporal\n")

ventas_año = df.groupby('Año_Lanzamiento').agg({
    'Ventas_Globales': 'sum',
    'Nombre': 'count'
}).round(2)
ventas_año.columns = ['Ventas_Totales', 'Num_Lanzamientos']

print("📅 EVOLUCIÓN ANUAL:")
print(ventas_año.to_string())

# Calcular crecimiento
crecimiento = ((ventas_año['Ventas_Totales'].iloc[-1] / ventas_año['Ventas_Totales'].iloc[0]) - 1) * 100
print(f"\n📈 Crecimiento 2014-2024: {crecimiento:+.1f}%")

# ============================================================================
# 7. ANÁLISIS REGIONAL
# ============================================================================
print("\n" + "=" * 80)
print("🔹 PASO 7: Análisis Regional\n")

ventas_regionales = {
    'Norteamérica': df['Ventas_NA'].sum(),
    'Europa': df['Ventas_EU'].sum(),
    'Japón': df['Ventas_JP'].sum(),
    'Otros': df['Ventas_Otros'].sum()
}

total_regional = sum(ventas_regionales.values())

print("🌍 DISTRIBUCIÓN DE VENTAS POR REGIÓN:")
for region, ventas in sorted(ventas_regionales.items(), key=lambda x: x[1], reverse=True):
    porcentaje = (ventas / total_regional) * 100
    print(f"   • {region:15s}: ${ventas:8.2f}M ({porcentaje:5.1f}%)")

# ============================================================================
# 8. TOP PUBLISHERS
# ============================================================================
print("\n" + "=" * 80)
print("🔹 PASO 8: Top Publishers\n")

top_publishers = df.groupby('Publisher').agg({
    'Ventas_Globales': 'sum',
    'Nombre': 'count',
    'Calificacion_Usuarios': 'mean'
}).round(2)
top_publishers.columns = ['Ventas_Totales', 'Num_Juegos', 'Calificacion_Media']
top_publishers = top_publishers.sort_values('Ventas_Totales', ascending=False).head(10)

print("🏢 TOP 10 PUBLISHERS:")
print(top_publishers.to_string())

# ============================================================================
# 9. ANÁLISIS DE CORRELACIÓN
# ============================================================================
print("\n" + "=" * 80)
print("🔹 PASO 9: Análisis de Correlación\n")

# Seleccionar solo columnas numéricas relevantes
columnas_numericas = ['Ventas_Globales', 'Calificacion_Usuarios', 'Precio_USD',
                      'Ventas_NA', 'Ventas_EU', 'Ventas_JP']
correlacion = df[columnas_numericas].corr()['Ventas_Globales'].sort_values(ascending=False)

print("🔗 CORRELACIÓN CON VENTAS GLOBALES:")
for col, valor in correlacion.items():
    if col != 'Ventas_Globales':
        print(f"   • {col:30s}: {valor:+.3f}")

# ============================================================================
# 10. INSIGHTS CLAVE
# ============================================================================
print("\n" + "=" * 80)
print("💡 INSIGHTS CLAVE DEL ANÁLISIS")
print("=" * 80)

# Top 5 juegos más vendidos
top5_juegos = df.nlargest(5, 'Ventas_Globales')[['Nombre', 'Plataforma', 'Genero', 'Ventas_Globales', 'Calificacion_Usuarios']]

print("\n1️⃣ TOP 5 JUEGOS MÁS VENDIDOS:")
for idx, row in top5_juegos.iterrows():
    print(f"   • {row['Nombre']:30s} | {row['Plataforma']:15s} | ${row['Ventas_Globales']:.2f}M | ⭐{row['Calificacion_Usuarios']}")

# Mejor relación calidad-precio
mejor_ratio = df.nlargest(5, 'Ratio_Calidad_Precio')[['Nombre', 'Precio_USD', 'Calificacion_Usuarios', 'Ratio_Calidad_Precio']]
print("\n2️⃣ MEJOR RELACIÓN CALIDAD-PRECIO:")
for idx, row in mejor_ratio.iterrows():
    print(f"   • {row['Nombre']:30s} | ${row['Precio_USD']:5.2f} | ⭐{row['Calificacion_Usuarios']:2d} | Ratio: {row['Ratio_Calidad_Precio']:.2f}")

# Estadísticas por año reciente
juegos_2024 = df[df['Año_Lanzamiento'] == 2024]
print(f"\n3️⃣ JUEGOS LANZADOS EN 2024:")
print(f"   • Total de lanzamientos: {len(juegos_2024)}")
print(f"   • Ventas totales: ${juegos_2024['Ventas_Globales'].sum():.2f}M")
print(f"   • Calificación promedio: {juegos_2024['Calificacion_Usuarios'].mean():.1f}/100")

# Plataforma más diversa
diversidad = df.groupby('Plataforma')['Genero'].nunique().sort_values(ascending=False)
print(f"\n4️⃣ PLATAFORMA CON MAYOR DIVERSIDAD DE GÉNEROS:")
print(f"   • {diversidad.index[0]}: {diversidad.iloc[0]} géneros diferentes")

print("\n" + "=" * 80)
print("✅ ANÁLISIS COMPLETADO EXITOSAMENTE")
print("=" * 80)

# Guardar resumen
resumen = {
    'total_juegos': len(df),
    'ventas_totales': df['Ventas_Globales'].sum(),
    'calificacion_promedio': df['Calificacion_Usuarios'].mean(),
    'plataforma_lider': ventas_plataforma.index[0],
    'genero_lider': ventas_genero.index[0],
    'mejor_juego': df.loc[df['Ventas_Globales'].idxmax(), 'Nombre']
}

import json
with open('data/resumen_analisis.json', 'w', encoding='utf-8') as f:
    json.dump(resumen, f, indent=4, ensure_ascii=False)

print("\n💾 Resumen guardado en: data/resumen_analisis.json")

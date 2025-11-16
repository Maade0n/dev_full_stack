"""
CREACIÓN DE VISUALIZACIONES PROFESIONALES
==========================================

Este script genera gráficos estáticos e interactivos para el análisis
del mercado de videojuegos usando matplotlib, seaborn y plotly.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import warnings
warnings.filterwarnings('ignore')

# Configuración de estilo
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

print("=" * 80)
print("📊 GENERANDO VISUALIZACIONES PROFESIONALES")
print("=" * 80)

# Cargar datos
df = pd.read_csv('data/videojuegos_ventas.csv')

# ============================================================================
# 1. GRÁFICO: Ventas por Plataforma (Matplotlib + Seaborn)
# ============================================================================
print("\n🎨 Generando gráfico 1: Ventas por Plataforma...")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# Barras verticales
ventas_plataforma = df.groupby('Plataforma')['Ventas_Globales'].sum().sort_values(ascending=False)
colors = sns.color_palette("rocket", len(ventas_plataforma))
ventas_plataforma.plot(kind='bar', ax=ax1, color=colors, edgecolor='black', linewidth=1.2)
ax1.set_title('💰 Ventas Totales por Plataforma', fontsize=16, fontweight='bold', pad=20)
ax1.set_xlabel('Plataforma', fontsize=12, fontweight='bold')
ax1.set_ylabel('Ventas (Millones USD)', fontsize=12, fontweight='bold')
ax1.tick_params(axis='x', rotation=45)
ax1.grid(axis='y', alpha=0.3, linestyle='--')

# Agregar valores encima de las barras
for i, v in enumerate(ventas_plataforma):
    ax1.text(i, v + 10, f'${v:.1f}M', ha='center', va='bottom', fontweight='bold', fontsize=10)

# Gráfico de pastel
ax2.pie(ventas_plataforma, labels=ventas_plataforma.index, autopct='%1.1f%%',
        startangle=90, colors=colors, explode=[0.05]*len(ventas_plataforma),
        shadow=True, textprops={'fontsize': 10, 'fontweight': 'bold'})
ax2.set_title('📊 Distribución de Mercado por Plataforma', fontsize=16, fontweight='bold', pad=20)

plt.tight_layout()
plt.savefig('visualizaciones/01_ventas_plataforma.png', dpi=300, bbox_inches='tight')
print("   ✓ Guardado: visualizaciones/01_ventas_plataforma.png")
plt.close()

# ============================================================================
# 2. GRÁFICO: Evolución Temporal de Ventas
# ============================================================================
print("🎨 Generando gráfico 2: Evolución Temporal...")

fig, ax = plt.subplots(figsize=(14, 7))

# Datos por año
ventas_año = df.groupby('Año_Lanzamiento')['Ventas_Globales'].sum()
lanzamientos_año = df.groupby('Año_Lanzamiento').size()

# Crear segundo eje Y
ax2 = ax.twinx()

# Línea de ventas
line1 = ax.plot(ventas_año.index, ventas_año.values, marker='o', linewidth=3,
                markersize=8, label='Ventas Globales', color='#2E86AB', markeredgecolor='white',
                markeredgewidth=2)

# Barras de lanzamientos
bars = ax2.bar(lanzamientos_año.index, lanzamientos_año.values, alpha=0.3,
               color='#A23B72', label='Número de Lanzamientos', edgecolor='black', linewidth=1)

# Configuración
ax.set_xlabel('Año de Lanzamiento', fontsize=13, fontweight='bold')
ax.set_ylabel('Ventas Globales (Millones USD)', fontsize=13, fontweight='bold', color='#2E86AB')
ax2.set_ylabel('Número de Lanzamientos', fontsize=13, fontweight='bold', color='#A23B72')
ax.set_title('📈 Evolución del Mercado de Videojuegos (2014-2024)', fontsize=16, fontweight='bold', pad=20)

ax.tick_params(axis='y', labelcolor='#2E86AB')
ax2.tick_params(axis='y', labelcolor='#A23B72')
ax.grid(True, alpha=0.3, linestyle='--')

# Leyenda combinada
lines1, labels1 = ax.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax.legend(lines1 + lines2, labels1 + labels2, loc='upper left', fontsize=11, framealpha=0.9)

plt.tight_layout()
plt.savefig('visualizaciones/02_evolucion_temporal.png', dpi=300, bbox_inches='tight')
print("   ✓ Guardado: visualizaciones/02_evolucion_temporal.png")
plt.close()

# ============================================================================
# 3. GRÁFICO: Heatmap de Ventas por Género y Plataforma
# ============================================================================
print("🎨 Generando gráfico 3: Heatmap Género vs Plataforma...")

pivot_data = df.pivot_table(values='Ventas_Globales', index='Genero',
                             columns='Plataforma', aggfunc='sum', fill_value=0)

fig, ax = plt.subplots(figsize=(12, 8))
sns.heatmap(pivot_data, annot=True, fmt='.1f', cmap='YlOrRd', linewidths=0.5,
            cbar_kws={'label': 'Ventas (Millones USD)'}, ax=ax, linecolor='white')
ax.set_title('🔥 Mapa de Calor: Ventas por Género y Plataforma', fontsize=16, fontweight='bold', pad=20)
ax.set_xlabel('Plataforma', fontsize=12, fontweight='bold')
ax.set_ylabel('Género', fontsize=12, fontweight='bold')
plt.xticks(rotation=45, ha='right')
plt.yticks(rotation=0)
plt.tight_layout()
plt.savefig('visualizaciones/03_heatmap_genero_plataforma.png', dpi=300, bbox_inches='tight')
print("   ✓ Guardado: visualizaciones/03_heatmap_genero_plataforma.png")
plt.close()

# ============================================================================
# 4. GRÁFICO: Distribución de Calificaciones vs Ventas
# ============================================================================
print("🎨 Generando gráfico 4: Scatter Plot Calificación vs Ventas...")

fig, ax = plt.subplots(figsize=(12, 8))

# Colores por género
generos = df['Genero'].unique()
color_map = dict(zip(generos, sns.color_palette("tab10", len(generos))))

for genero in generos:
    data = df[df['Genero'] == genero]
    ax.scatter(data['Calificacion_Usuarios'], data['Ventas_Globales'],
               label=genero, alpha=0.6, s=100, edgecolors='black', linewidth=0.5,
               color=color_map[genero])

ax.set_xlabel('Calificación de Usuarios (0-100)', fontsize=12, fontweight='bold')
ax.set_ylabel('Ventas Globales (Millones USD)', fontsize=12, fontweight='bold')
ax.set_title('⭐ Relación entre Calificación y Ventas por Género', fontsize=16, fontweight='bold', pad=20)
ax.legend(loc='upper right', fontsize=9, ncol=2, framealpha=0.9)
ax.grid(True, alpha=0.3, linestyle='--')
plt.tight_layout()
plt.savefig('visualizaciones/04_calificacion_vs_ventas.png', dpi=300, bbox_inches='tight')
print("   ✓ Guardado: visualizaciones/04_calificacion_vs_ventas.png")
plt.close()

# ============================================================================
# 5. GRÁFICO: Ventas Regionales (Barras Apiladas)
# ============================================================================
print("🎨 Generando gráfico 5: Ventas por Región...")

ventas_region_plat = df.groupby('Plataforma')[['Ventas_NA', 'Ventas_EU', 'Ventas_JP', 'Ventas_Otros']].sum()

fig, ax = plt.subplots(figsize=(14, 8))
ventas_region_plat.plot(kind='barh', stacked=True, ax=ax,
                        color=['#E63946', '#F1FAEE', '#A8DADC', '#457B9D'],
                        edgecolor='black', linewidth=1.2)
ax.set_xlabel('Ventas (Millones USD)', fontsize=12, fontweight='bold')
ax.set_ylabel('Plataforma', fontsize=12, fontweight='bold')
ax.set_title('🌍 Distribución de Ventas Regionales por Plataforma', fontsize=16, fontweight='bold', pad=20)
ax.legend(['Norteamérica', 'Europa', 'Japón', 'Otros'], loc='lower right', fontsize=11, framealpha=0.9)
ax.grid(axis='x', alpha=0.3, linestyle='--')
plt.tight_layout()
plt.savefig('visualizaciones/05_ventas_regionales.png', dpi=300, bbox_inches='tight')
print("   ✓ Guardado: visualizaciones/05_ventas_regionales.png")
plt.close()

# ============================================================================
# 6. GRÁFICO INTERACTIVO: Dashboard con Plotly
# ============================================================================
print("🎨 Generando gráfico 6: Dashboard Interactivo con Plotly...")

# Crear subplots
fig = make_subplots(
    rows=2, cols=2,
    subplot_titles=('Ventas por Plataforma', 'Evolución Temporal',
                    'Top 10 Publishers', 'Distribución de Calificaciones'),
    specs=[[{'type': 'bar'}, {'type': 'scatter'}],
           [{'type': 'bar'}, {'type': 'box'}]]
)

# Subplot 1: Ventas por Plataforma
ventas_plat = df.groupby('Plataforma')['Ventas_Globales'].sum().sort_values(ascending=False)
fig.add_trace(
    go.Bar(x=ventas_plat.index, y=ventas_plat.values, name='Ventas',
           marker_color='indianred', text=ventas_plat.values.round(2),
           textposition='outside'),
    row=1, col=1
)

# Subplot 2: Evolución Temporal
ventas_año = df.groupby('Año_Lanzamiento')['Ventas_Globales'].sum()
fig.add_trace(
    go.Scatter(x=ventas_año.index, y=ventas_año.values, mode='lines+markers',
               name='Ventas', line=dict(color='royalblue', width=3),
               marker=dict(size=10)),
    row=1, col=2
)

# Subplot 3: Top Publishers
top_pub = df.groupby('Publisher')['Ventas_Globales'].sum().nlargest(10).sort_values()
fig.add_trace(
    go.Bar(x=top_pub.values, y=top_pub.index, orientation='h',
           name='Publishers', marker_color='lightseagreen',
           text=top_pub.values.round(2), textposition='outside'),
    row=2, col=1
)

# Subplot 4: Box plot de calificaciones por plataforma
for plataforma in df['Plataforma'].unique():
    data = df[df['Plataforma'] == plataforma]['Calificacion_Usuarios']
    fig.add_trace(
        go.Box(y=data, name=plataforma, boxmean='sd'),
        row=2, col=2
    )

# Configuración general
fig.update_layout(
    title_text="🎮 Dashboard Interactivo - Análisis de Mercado de Videojuegos",
    title_font_size=20,
    showlegend=False,
    height=900,
    template='plotly_white'
)

fig.write_html('visualizaciones/06_dashboard_interactivo.html')
print("   ✓ Guardado: visualizaciones/06_dashboard_interactivo.html")

# ============================================================================
# 7. GRÁFICO INTERACTIVO: Sunburst de Ventas
# ============================================================================
print("🎨 Generando gráfico 7: Sunburst Interactivo...")

# Preparar datos para sunburst
df_sunburst = df.groupby(['Plataforma', 'Genero'])['Ventas_Globales'].sum().reset_index()

fig = px.sunburst(
    df_sunburst,
    path=['Plataforma', 'Genero'],
    values='Ventas_Globales',
    title='☀️ Distribución Jerárquica de Ventas: Plataforma → Género',
    color='Ventas_Globales',
    color_continuous_scale='RdYlGn',
    height=700
)

fig.update_layout(title_font_size=18)
fig.write_html('visualizaciones/07_sunburst_ventas.html')
print("   ✓ Guardado: visualizaciones/07_sunburst_ventas.html")

# ============================================================================
# 8. GRÁFICO INTERACTIVO: Scatter 3D
# ============================================================================
print("🎨 Generando gráfico 8: Scatter 3D Interactivo...")

fig = px.scatter_3d(
    df,
    x='Calificacion_Usuarios',
    y='Precio_USD',
    z='Ventas_Globales',
    color='Genero',
    size='Ventas_Globales',
    hover_data=['Nombre', 'Plataforma'],
    title='🎯 Análisis 3D: Calificación, Precio y Ventas',
    labels={
        'Calificacion_Usuarios': 'Calificación',
        'Precio_USD': 'Precio (USD)',
        'Ventas_Globales': 'Ventas (M)'
    },
    height=700
)

fig.update_layout(title_font_size=18)
fig.write_html('visualizaciones/08_scatter_3d.html')
print("   ✓ Guardado: visualizaciones/08_scatter_3d.html")

print("\n" + "=" * 80)
print("✅ TODAS LAS VISUALIZACIONES GENERADAS EXITOSAMENTE")
print("=" * 80)
print("\n📊 Visualizaciones creadas:")
print("   • 5 gráficos estáticos (PNG) con matplotlib/seaborn")
print("   • 3 gráficos interactivos (HTML) con plotly")
print("   • Total: 8 visualizaciones profesionales")
print("\n💡 Las visualizaciones interactivas se pueden abrir en cualquier navegador")

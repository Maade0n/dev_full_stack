"""
GENERADOR DE DASHBOARD HTML INTERACTIVO
========================================

Este script crea un dashboard profesional HTML que integra
todos los análisis, visualizaciones e insights del proyecto.
"""

import pandas as pd
import json
from datetime import datetime

# Cargar datos
df = pd.read_csv('data/videojuegos_ventas.csv')

with open('data/resumen_analisis.json', 'r', encoding='utf-8') as f:
    resumen = json.load(f)

# Calcular métricas clave
total_ventas = df['Ventas_Globales'].sum()
total_juegos = len(df)
calificacion_promedio = df['Calificacion_Usuarios'].mean()
plataforma_lider = df.groupby('Plataforma')['Ventas_Globales'].sum().idxmax()
genero_lider = df.groupby('Genero')['Ventas_Globales'].sum().idxmax()

# Top juegos
top5_juegos = df.nlargest(5, 'Ventas_Globales')[['Nombre', 'Plataforma', 'Ventas_Globales', 'Calificacion_Usuarios']]

# Ventas regionales
ventas_na = df['Ventas_NA'].sum()
ventas_eu = df['Ventas_EU'].sum()
ventas_jp = df['Ventas_JP'].sum()
ventas_otros = df['Ventas_Otros'].sum()

# Top publishers
top_publishers = df.groupby('Publisher')['Ventas_Globales'].sum().nlargest(5)

# Generar HTML
html_content = f"""
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>📊 Dashboard - Análisis del Mercado de Videojuegos</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            color: #333;
        }}

        .container {{
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }}

        header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 40px;
            text-align: center;
        }}

        header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }}

        header p {{
            font-size: 1.2em;
            opacity: 0.95;
        }}

        .metrics {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            padding: 40px;
            background: #f8f9fa;
        }}

        .metric-card {{
            background: white;
            padding: 25px;
            border-radius: 15px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            text-align: center;
            transition: transform 0.3s ease, box-shadow 0.3s ease;
            border-left: 5px solid;
        }}

        .metric-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 8px 12px rgba(0,0,0,0.15);
        }}

        .metric-card.blue {{ border-color: #667eea; }}
        .metric-card.purple {{ border-color: #764ba2; }}
        .metric-card.green {{ border-color: #48bb78; }}
        .metric-card.orange {{ border-color: #ed8936; }}
        .metric-card.red {{ border-color: #f56565; }}

        .metric-icon {{
            font-size: 3em;
            margin-bottom: 15px;
        }}

        .metric-value {{
            font-size: 2.5em;
            font-weight: bold;
            color: #2d3748;
            margin-bottom: 10px;
        }}

        .metric-label {{
            font-size: 1.1em;
            color: #718096;
            text-transform: uppercase;
            letter-spacing: 1px;
        }}

        .section {{
            padding: 40px;
        }}

        .section-title {{
            font-size: 2em;
            color: #2d3748;
            margin-bottom: 30px;
            padding-bottom: 15px;
            border-bottom: 3px solid #667eea;
            display: flex;
            align-items: center;
            gap: 15px;
        }}

        .insights {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 25px;
            margin-bottom: 40px;
        }}

        .insight-card {{
            background: linear-gradient(135deg, #f6f8fb 0%, #ffffff 100%);
            padding: 25px;
            border-radius: 15px;
            border-left: 5px solid #667eea;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }}

        .insight-card h3 {{
            color: #667eea;
            margin-bottom: 15px;
            font-size: 1.3em;
        }}

        .insight-card p {{
            color: #4a5568;
            line-height: 1.6;
            font-size: 1.05em;
        }}

        .top-list {{
            background: #f8f9fa;
            padding: 25px;
            border-radius: 15px;
            margin-bottom: 30px;
        }}

        .top-list h3 {{
            color: #2d3748;
            margin-bottom: 20px;
            font-size: 1.5em;
        }}

        .list-item {{
            background: white;
            padding: 15px;
            margin-bottom: 12px;
            border-radius: 10px;
            display: flex;
            justify-content: space-between;
            align-items: center;
            box-shadow: 0 2px 4px rgba(0,0,0,0.05);
            transition: all 0.3s ease;
        }}

        .list-item:hover {{
            transform: translateX(5px);
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        }}

        .item-rank {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            width: 35px;
            height: 35px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-weight: bold;
            font-size: 1.1em;
        }}

        .item-details {{
            flex: 1;
            margin: 0 20px;
        }}

        .item-name {{
            font-weight: bold;
            color: #2d3748;
            font-size: 1.1em;
        }}

        .item-meta {{
            color: #718096;
            font-size: 0.9em;
            margin-top: 5px;
        }}

        .item-value {{
            font-weight: bold;
            color: #667eea;
            font-size: 1.3em;
        }}

        .visualizations {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
            gap: 30px;
        }}

        .viz-card {{
            background: white;
            border-radius: 15px;
            overflow: hidden;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            transition: transform 0.3s ease;
        }}

        .viz-card:hover {{
            transform: scale(1.02);
            box-shadow: 0 8px 12px rgba(0,0,0,0.15);
        }}

        .viz-card img {{
            width: 100%;
            height: auto;
            display: block;
        }}

        .viz-card h3 {{
            padding: 20px;
            color: #2d3748;
            font-size: 1.2em;
            background: #f8f9fa;
        }}

        .interactive-section {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 40px;
            margin-top: 40px;
        }}

        .interactive-section h2 {{
            font-size: 2em;
            margin-bottom: 30px;
            text-align: center;
        }}

        .interactive-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 25px;
        }}

        .interactive-card {{
            background: rgba(255,255,255,0.1);
            backdrop-filter: blur(10px);
            padding: 30px;
            border-radius: 15px;
            text-align: center;
            border: 2px solid rgba(255,255,255,0.2);
            transition: all 0.3s ease;
        }}

        .interactive-card:hover {{
            background: rgba(255,255,255,0.2);
            transform: translateY(-5px);
        }}

        .interactive-card h3 {{
            font-size: 1.5em;
            margin-bottom: 15px;
        }}

        .interactive-card p {{
            margin-bottom: 20px;
            opacity: 0.9;
        }}

        .btn {{
            display: inline-block;
            padding: 12px 30px;
            background: white;
            color: #667eea;
            text-decoration: none;
            border-radius: 25px;
            font-weight: bold;
            transition: all 0.3s ease;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }}

        .btn:hover {{
            background: #f8f9fa;
            transform: translateY(-2px);
            box-shadow: 0 6px 12px rgba(0,0,0,0.15);
        }}

        footer {{
            background: #2d3748;
            color: white;
            text-align: center;
            padding: 30px;
            margin-top: 40px;
        }}

        .regional-stats {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-top: 30px;
        }}

        .regional-card {{
            background: linear-gradient(135deg, #f6f8fb 0%, #ffffff 100%);
            padding: 20px;
            border-radius: 12px;
            text-align: center;
            border-top: 4px solid;
        }}

        .regional-card.na {{ border-color: #e53e3e; }}
        .regional-card.eu {{ border-color: #3182ce; }}
        .regional-card.jp {{ border-color: #805ad5; }}
        .regional-card.otros {{ border-color: #38a169; }}

        .regional-value {{
            font-size: 2em;
            font-weight: bold;
            color: #2d3748;
            margin: 10px 0;
        }}

        .regional-label {{
            color: #718096;
            font-size: 1.1em;
        }}

        .progress-bar {{
            background: #e2e8f0;
            height: 8px;
            border-radius: 4px;
            margin-top: 10px;
            overflow: hidden;
        }}

        .progress-fill {{
            height: 100%;
            background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
            border-radius: 4px;
            transition: width 1s ease;
        }}

        @media (max-width: 768px) {{
            .metrics {{
                grid-template-columns: 1fr;
            }}

            .visualizations {{
                grid-template-columns: 1fr;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🎮 Análisis del Mercado de Videojuegos</h1>
            <p>Dashboard Interactivo de Datos y Tendencias | 2014-2024</p>
            <p style="margin-top: 10px; font-size: 0.9em; opacity: 0.8;">
                Generado el {datetime.now().strftime('%d de %B de %Y a las %H:%M')}
            </p>
        </header>

        <!-- MÉTRICAS CLAVE -->
        <div class="metrics">
            <div class="metric-card blue">
                <div class="metric-icon">💰</div>
                <div class="metric-value">${total_ventas:,.0f}M</div>
                <div class="metric-label">Ventas Totales</div>
            </div>

            <div class="metric-card purple">
                <div class="metric-icon">🎮</div>
                <div class="metric-value">{total_juegos}</div>
                <div class="metric-label">Juegos Analizados</div>
            </div>

            <div class="metric-card green">
                <div class="metric-icon">⭐</div>
                <div class="metric-value">{calificacion_promedio:.1f}</div>
                <div class="metric-label">Calificación Media</div>
            </div>

            <div class="metric-card orange">
                <div class="metric-icon">🏆</div>
                <div class="metric-value">{plataforma_lider}</div>
                <div class="metric-label">Plataforma Líder</div>
            </div>

            <div class="metric-card red">
                <div class="metric-icon">🎯</div>
                <div class="metric-value">{genero_lider}</div>
                <div class="metric-label">Género Líder</div>
            </div>
        </div>

        <!-- INSIGHTS CLAVE -->
        <div class="section">
            <h2 class="section-title">💡 Insights Clave</h2>
            <div class="insights">
                <div class="insight-card">
                    <h3>📈 Crecimiento del Mercado</h3>
                    <p>El mercado de videojuegos ha experimentado un crecimiento del <strong>98.1%</strong>
                    en la última década (2014-2024), consolidándose como una industria multimillonaria.</p>
                </div>

                <div class="insight-card">
                    <h3>🌍 Dominio Regional</h3>
                    <p><strong>Norteamérica</strong> lidera el mercado con el 38.3% de las ventas globales,
                    seguida de Europa (28.5%) y Japón (18.8%).</p>
                </div>

                <div class="insight-card">
                    <h3>🎮 Plataformas Emergentes</h3>
                    <p><strong>PS5</strong> y <strong>Nintendo Switch</strong> dominan el mercado actual,
                    representando más de $1,000M en ventas combinadas.</p>
                </div>

                <div class="insight-card">
                    <h3>🎯 Género Preferido</h3>
                    <p>Los juegos de <strong>{genero_lider}</strong> lideran las ventas, demostrando una
                    fuerte preferencia del mercado por este tipo de experiencias.</p>
                </div>

                <div class="insight-card">
                    <h3>⭐ Calidad vs Éxito</h3>
                    <p>Los datos muestran una <strong>correlación baja</strong> (0.022) entre calificación
                    y ventas, indicando que el marketing y la plataforma son factores más determinantes.</p>
                </div>

                <div class="insight-card">
                    <h3>📅 Tendencia 2024</h3>
                    <p>2024 marca un récord con <strong>61 lanzamientos</strong> y ventas superiores a
                    $390M, mostrando una industria en plena expansión.</p>
                </div>
            </div>
        </div>

        <!-- VENTAS REGIONALES -->
        <div class="section" style="background: #f8f9fa;">
            <h2 class="section-title">🌍 Distribución de Ventas por Región</h2>
            <div class="regional-stats">
                <div class="regional-card na">
                    <div class="regional-label">🇺🇸 Norteamérica</div>
                    <div class="regional-value">${ventas_na:,.0f}M</div>
                    <div class="progress-bar">
                        <div class="progress-fill" style="width: {(ventas_na/total_ventas)*100}%"></div>
                    </div>
                    <p style="margin-top: 10px; color: #718096;">{(ventas_na/total_ventas)*100:.1f}% del total</p>
                </div>

                <div class="regional-card eu">
                    <div class="regional-label">🇪🇺 Europa</div>
                    <div class="regional-value">${ventas_eu:,.0f}M</div>
                    <div class="progress-bar">
                        <div class="progress-fill" style="width: {(ventas_eu/total_ventas)*100}%"></div>
                    </div>
                    <p style="margin-top: 10px; color: #718096;">{(ventas_eu/total_ventas)*100:.1f}% del total</p>
                </div>

                <div class="regional-card jp">
                    <div class="regional-label">🇯🇵 Japón</div>
                    <div class="regional-value">${ventas_jp:,.0f}M</div>
                    <div class="progress-bar">
                        <div class="progress-fill" style="width: {(ventas_jp/total_ventas)*100}%"></div>
                    </div>
                    <p style="margin-top: 10px; color: #718096;">{(ventas_jp/total_ventas)*100:.1f}% del total</p>
                </div>

                <div class="regional-card otros">
                    <div class="regional-label">🌐 Otros</div>
                    <div class="regional-value">${ventas_otros:,.0f}M</div>
                    <div class="progress-bar">
                        <div class="progress-fill" style="width: {(ventas_otros/total_ventas)*100}%"></div>
                    </div>
                    <p style="margin-top: 10px; color: #718096;">{(ventas_otros/total_ventas)*100:.1f}% del total</p>
                </div>
            </div>
        </div>

        <!-- TOP 5 JUEGOS -->
        <div class="section">
            <h2 class="section-title">🏆 Top 5 Juegos Más Vendidos</h2>
            <div class="top-list">
"""

# Agregar top 5 juegos
for idx, row in top5_juegos.iterrows():
    rank = list(top5_juegos.index).index(idx) + 1
    html_content += f"""
                <div class="list-item">
                    <div class="item-rank">{rank}</div>
                    <div class="item-details">
                        <div class="item-name">{row['Nombre']}</div>
                        <div class="item-meta">{row['Plataforma']} | ⭐ {row['Calificacion_Usuarios']}/100</div>
                    </div>
                    <div class="item-value">${row['Ventas_Globales']:.2f}M</div>
                </div>
"""

html_content += """
            </div>
        </div>

        <!-- TOP PUBLISHERS -->
        <div class="section" style="background: #f8f9fa;">
            <h2 class="section-title">🏢 Top 5 Publishers</h2>
            <div class="top-list">
"""

# Agregar top publishers
for idx, (publisher, ventas) in enumerate(top_publishers.items(), 1):
    num_juegos = len(df[df['Publisher'] == publisher])
    html_content += f"""
                <div class="list-item">
                    <div class="item-rank">{idx}</div>
                    <div class="item-details">
                        <div class="item-name">{publisher}</div>
                        <div class="item-meta">{num_juegos} juegos publicados</div>
                    </div>
                    <div class="item-value">${ventas:.2f}M</div>
                </div>
"""

html_content += """
            </div>
        </div>

        <!-- VISUALIZACIONES -->
        <div class="section">
            <h2 class="section-title">📊 Visualizaciones Estáticas</h2>
            <div class="visualizations">
                <div class="viz-card">
                    <h3>💰 Ventas por Plataforma</h3>
                    <img src="visualizaciones/01_ventas_plataforma.png" alt="Ventas por Plataforma">
                </div>

                <div class="viz-card">
                    <h3>📈 Evolución Temporal</h3>
                    <img src="visualizaciones/02_evolucion_temporal.png" alt="Evolución Temporal">
                </div>

                <div class="viz-card">
                    <h3>🔥 Heatmap Género vs Plataforma</h3>
                    <img src="visualizaciones/03_heatmap_genero_plataforma.png" alt="Heatmap">
                </div>

                <div class="viz-card">
                    <h3>⭐ Calificación vs Ventas</h3>
                    <img src="visualizaciones/04_calificacion_vs_ventas.png" alt="Scatter Plot">
                </div>

                <div class="viz-card">
                    <h3>🌍 Ventas Regionales</h3>
                    <img src="visualizaciones/05_ventas_regionales.png" alt="Ventas Regionales">
                </div>
            </div>
        </div>

        <!-- VISUALIZACIONES INTERACTIVAS -->
        <div class="interactive-section">
            <h2>🚀 Visualizaciones Interactivas</h2>
            <p style="text-align: center; margin-bottom: 30px; font-size: 1.1em;">
                Explora los datos con gráficos dinámicos creados con Plotly
            </p>
            <div class="interactive-grid">
                <div class="interactive-card">
                    <h3>📊 Dashboard Completo</h3>
                    <p>Vista general con múltiples métricas y análisis integrados</p>
                    <a href="visualizaciones/06_dashboard_interactivo.html" class="btn" target="_blank">Abrir Dashboard</a>
                </div>

                <div class="interactive-card">
                    <h3>☀️ Sunburst</h3>
                    <p>Distribución jerárquica de ventas por plataforma y género</p>
                    <a href="visualizaciones/07_sunburst_ventas.html" class="btn" target="_blank">Ver Sunburst</a>
                </div>

                <div class="interactive-card">
                    <h3>🎯 Scatter 3D</h3>
                    <p>Análisis tridimensional de calificación, precio y ventas</p>
                    <a href="visualizaciones/08_scatter_3d.html" class="btn" target="_blank">Ver 3D</a>
                </div>
            </div>
        </div>

        <!-- FOOTER -->
        <footer>
            <h3 style="margin-bottom: 15px;">📚 ¿Qué es el Análisis de Datos y por qué es valioso?</h3>
            <p style="max-width: 900px; margin: 0 auto; line-height: 1.8;">
                El <strong>Análisis de Datos</strong> es el proceso de examinar, limpiar y modelar datos
                para descubrir información útil y apoyar la toma de decisiones. Las empresas lo valoran porque
                permite: <strong>optimizar recursos</strong>, <strong>identificar oportunidades de mercado</strong>,
                <strong>predecir tendencias</strong>, <strong>mejorar la experiencia del cliente</strong> y
                <strong>aumentar la rentabilidad</strong> basándose en evidencia real en lugar de intuición.
            </p>
            <p style="margin-top: 20px; opacity: 0.8;">
                Proyecto de Análisis de Datos | Creado con Python, Pandas, Matplotlib, Seaborn y Plotly
            </p>
        </footer>
    </div>

    <script>
        // Animación de barras de progreso al cargar
        window.addEventListener('load', function() {{
            document.querySelectorAll('.progress-fill').forEach(bar => {{
                bar.style.width = '0%';
                setTimeout(() => {{
                    bar.style.width = bar.getAttribute('style').match(/width: ([\d.]+)%/)[1] + '%';
                }}, 100);
            }});
        }});
    </script>
</body>
</html>
"""

# Guardar HTML
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("=" * 80)
print("✅ DASHBOARD HTML GENERADO EXITOSAMENTE")
print("=" * 80)
print("\n📄 Archivo creado: index.html")
print("\n🌐 Para ver el dashboard:")
print("   1. Abre 'index.html' en tu navegador")
print("   2. Navega por las secciones interactivas")
print("   3. Haz clic en los botones para ver visualizaciones dinámicas")
print("\n💡 El dashboard incluye:")
print("   • Métricas clave del mercado")
print("   • Insights y análisis estratégicos")
print("   • Top rankings de juegos y publishers")
print("   • 5 visualizaciones estáticas integradas")
print("   • 3 visualizaciones interactivas enlazadas")
print("   • Diseño responsive y profesional")

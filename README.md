# 🎮 Análisis del Mercado de Videojuegos

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Pandas](https://img.shields.io/badge/Pandas-2.0+-green.svg)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.7+-orange.svg)
![Plotly](https://img.shields.io/badge/Plotly-5.14+-red.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 📊 Descripción del Proyecto

Este proyecto es un **análisis completo del mercado de videojuegos** que incluye:

- 📁 Generación de dataset sintético con 500 juegos
- 🔍 Análisis Exploratorio de Datos (EDA) completo
- 📊 8 visualizaciones profesionales (5 estáticas + 3 interactivas)
- 🎯 Dashboard HTML interactivo con insights clave
- 💡 Insights accionables para toma de decisiones

Este proyecto es ideal para:
- 🎓 Aprender análisis de datos desde cero
- 💼 Crear un portafolio profesional de Data Science
- 📈 Entender cómo las empresas usan datos para decisiones estratégicas
- 🚀 Practicar con librerías populares de Python

---

## 🎯 ¿Qué es el Análisis de Datos y por qué es valioso?

El **Análisis de Datos** es el proceso de examinar, limpiar, transformar y modelar datos para descubrir información útil, llegar a conclusiones y apoyar la toma de decisiones empresariales.

### ¿Por qué las empresas lo valoran tanto?

1. **💰 Decisiones basadas en evidencia**: Reduce riesgos al usar datos reales en lugar de intuición
2. **📈 Identificación de oportunidades**: Descubre nichos de mercado no explorados
3. **🎯 Optimización de recursos**: Invierte presupuesto donde realmente genera retorno
4. **🔮 Predicción de tendencias**: Anticipa cambios del mercado antes que la competencia
5. **👥 Mejor experiencia del cliente**: Entiende qué quieren realmente los usuarios
6. **💡 Ventaja competitiva**: Las empresas data-driven superan a sus competidores

**Ejemplo real**: Netflix usa análisis de datos para:
- Recomendar contenido personalizado (80% del contenido visto viene de recomendaciones)
- Decidir qué series producir (House of Cards fue greenlit por análisis de datos)
- Optimizar precios y planes de suscripción
- **Resultado**: Ahorro de $1B anuales en retención de clientes

---

## 🚀 Características del Proyecto

### Dataset
- ✅ 500 videojuegos con datos sintéticos realistas
- ✅ 14 variables: nombre, plataforma, género, ventas regionales, calificaciones, precios
- ✅ Período: 2014-2024 (última década)
- ✅ Ventas totales: $2,839 millones simulados

### Análisis Exploratorio (EDA)
- ✅ Calidad de datos (valores faltantes, duplicados)
- ✅ Estadísticas descriptivas completas
- ✅ Análisis por plataforma, género, año y región
- ✅ Top rankings (juegos, publishers, calidad-precio)
- ✅ Correlaciones y patrones

### Visualizaciones

**Estáticas (Matplotlib + Seaborn):**
1. 📊 Ventas por plataforma (barras + pastel)
2. 📈 Evolución temporal del mercado
3. 🔥 Heatmap de género vs plataforma
4. ⭐ Scatter plot: calificación vs ventas
5. 🌍 Distribución de ventas regionales

**Interactivas (Plotly):**
6. 📊 Dashboard multi-panel con métricas integradas
7. ☀️ Sunburst jerárquico de ventas
8. 🎯 Scatter 3D: calificación, precio, ventas

### Dashboard HTML
- ✅ Diseño responsive y moderno
- ✅ Métricas clave destacadas
- ✅ Insights estratégicos
- ✅ Rankings de top juegos y publishers
- ✅ Visualizaciones integradas
- ✅ Enlaces a gráficos interactivos

---

## 📁 Estructura del Proyecto

```
analisis-videojuegos/
│
├── data/
│   ├── generar_dataset.py          # Script para generar datos
│   ├── videojuegos_ventas.csv      # Dataset principal
│   └── resumen_analisis.json       # Resumen de métricas
│
├── visualizaciones/
│   ├── 01_ventas_plataforma.png
│   ├── 02_evolucion_temporal.png
│   ├── 03_heatmap_genero_plataforma.png
│   ├── 04_calificacion_vs_ventas.png
│   ├── 05_ventas_regionales.png
│   ├── 06_dashboard_interactivo.html
│   ├── 07_sunburst_ventas.html
│   └── 08_scatter_3d.html
│
├── analisis_exploratorio.py        # Script de EDA completo
├── crear_visualizaciones.py        # Script de visualizaciones
├── generar_dashboard.py            # Script del dashboard HTML
├── index.html                      # Dashboard principal
├── requirements.txt                # Dependencias del proyecto
└── README.md                       # Este archivo
```

---

## 🛠️ Tecnologías Utilizadas

| Tecnología | Uso | Versión |
|------------|-----|---------|
| **Python** | Lenguaje principal | 3.8+ |
| **Pandas** | Manipulación de datos | 2.0+ |
| **NumPy** | Operaciones numéricas | 1.24+ |
| **Matplotlib** | Visualizaciones estáticas | 3.7+ |
| **Seaborn** | Visualizaciones estadísticas | 0.12+ |
| **Plotly** | Visualizaciones interactivas | 5.14+ |
| **HTML/CSS** | Dashboard web | - |

---

## 📦 Instalación y Uso

### Requisitos Previos
- Python 3.8 o superior instalado
- pip (gestor de paquetes de Python)

### Paso 1: Clonar el repositorio
```bash
git clone https://github.com/tu-usuario/analisis-videojuegos.git
cd analisis-videojuegos
```

### Paso 2: Instalar dependencias
```bash
pip install -r requirements.txt
```

### Paso 3: Generar el dataset
```bash
python data/generar_dataset.py
```

### Paso 4: Ejecutar análisis exploratorio
```bash
python analisis_exploratorio.py
```

### Paso 5: Crear visualizaciones
```bash
python crear_visualizaciones.py
```

### Paso 6: Generar dashboard
```bash
python generar_dashboard.py
```

### Paso 7: Abrir el dashboard
Abre el archivo `index.html` en tu navegador favorito.

---

## 📊 Resultados y Insights Clave

### Métricas Principales
- 💰 **Ventas totales**: $2,839 millones
- 🎮 **Juegos analizados**: 500
- ⭐ **Calificación promedio**: 70.2/100
- 🏆 **Plataforma líder**: PS5 ($510M)
- 🎯 **Género líder**: Puzzle ($343M)

### Insights Estratégicos

1. **📈 Crecimiento exponencial**: El mercado creció 98.1% en 10 años (2014-2024)
   - **Acción**: Invertir en desarrollo de juegos es una apuesta segura

2. **🌍 Norteamérica domina**: 38.3% de ventas globales
   - **Acción**: Priorizar marketing y localización para mercado estadounidense

3. **🎮 PS5 y Nintendo Switch lideran**: Ventas combinadas >$1,000M
   - **Acción**: Desarrollar exclusivos o priorizar estas plataformas

4. **⭐ Calidad ≠ Ventas**: Correlación de solo 0.022
   - **Acción**: El marketing y la plataforma importan más que la calidad del juego

5. **📅 2024 es récord**: 61 lanzamientos y $390M en ventas
   - **Acción**: El mercado está en expansión, momento ideal para entrar

6. **🎯 Puzzle es sorpresa**: Género más rentable con $343M
   - **Acción**: Considerar desarrollar juegos casuales/puzzle de bajo costo

### Descubrimientos Interesantes
- 🔍 Mobile tiene más diversidad de géneros (10 diferentes)
- 💎 Mejor relación calidad-precio: juegos deportivos
- 🏢 SEGA lidera publishers con $324M en ventas
- 🎲 Precio promedio: $45.50 USD

---

## 🎓 Aprendizajes del Proyecto

### Conceptos de Data Science
1. **EDA (Exploratory Data Analysis)**: Proceso de explorar datos antes de modelar
2. **Limpieza de datos**: Manejar valores faltantes y duplicados
3. **Agregaciones**: Agrupar datos por categorías para análisis
4. **Correlaciones**: Entender relaciones entre variables
5. **Visualización de datos**: Comunicar insights efectivamente

### Skills Técnicas Desarrolladas
- ✅ Manipulación de DataFrames con Pandas
- ✅ Generación de datos sintéticos
- ✅ Creación de visualizaciones estáticas e interactivas
- ✅ Desarrollo de dashboards HTML
- ✅ Análisis estadístico descriptivo
- ✅ Storytelling con datos

### Aplicaciones en el Mundo Real
Este tipo de análisis se usa en:
- 🎮 **Gaming**: Decidir qué juegos desarrollar (EA, Ubisoft)
- 🛒 **E-commerce**: Optimizar catálogo de productos (Amazon)
- 📱 **Apps**: Priorizar features (Facebook, Instagram)
- 💰 **Finanzas**: Análisis de inversiones (Goldman Sachs)
- 🏥 **Salud**: Optimizar tratamientos (hospitales)

---

## 🔄 Próximos Pasos y Mejoras

### Nivel Básico
- [ ] Agregar más años de datos históricos
- [ ] Incluir más plataformas (PS VR, Google Stadia)
- [ ] Análisis de estacionalidad (ventas por mes)

### Nivel Intermedio
- [ ] Machine Learning: predecir ventas de nuevos juegos
- [ ] Clustering: segmentar juegos similares
- [ ] Análisis de sentimiento de reviews

### Nivel Avanzado
- [ ] Scraping de datos reales de Steam/IGN
- [ ] API REST para consultar datos
- [ ] Dashboard en tiempo real con Streamlit/Dash
- [ ] Deployment en la nube (AWS/Azure)

---

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Si quieres mejorar el proyecto:

1. Fork el repositorio
2. Crea una rama para tu feature (`git checkout -b feature/nueva-feature`)
3. Commit tus cambios (`git commit -m 'Agregar nueva feature'`)
4. Push a la rama (`git push origin feature/nueva-feature`)
5. Abre un Pull Request

---

## 📚 Recursos de Aprendizaje

### Para Principiantes
- 📖 [Python Data Science Handbook](https://jakevdp.github.io/PythonDataScienceHandbook/)
- 🎥 [Kaggle Learn - Pandas](https://www.kaggle.com/learn/pandas)
- 📊 [Data Visualization with Python](https://www.coursera.org/learn/python-for-data-visualization)

### Para Nivel Intermedio
- 🧮 [Statistical Thinking in Python](https://www.datacamp.com/courses/statistical-thinking-in-python-part-1)
- 📈 [Storytelling with Data](https://www.storytellingwithdata.com/)
- 🤖 [Intro to Machine Learning](https://www.kaggle.com/learn/intro-to-machine-learning)

### Documentación Oficial
- [Pandas](https://pandas.pydata.org/docs/)
- [Matplotlib](https://matplotlib.org/stable/contents.html)
- [Seaborn](https://seaborn.pydata.org/)
- [Plotly](https://plotly.com/python/)

---

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver archivo `LICENSE` para más detalles.

---

## 👨‍💻 Autor

Creado con ❤️ para aprender y enseñar análisis de datos.

**¿Preguntas o sugerencias?**
- 📧 Email: tu-email@ejemplo.com
- 🐙 GitHub: [@tu-usuario](https://github.com/tu-usuario)
- 💼 LinkedIn: [Tu Nombre](https://linkedin.com/in/tu-perfil)

---

## ⭐ Agradecimientos

- Datos sintéticos inspirados en datasets reales de Kaggle
- Comunidad de Python y Data Science
- Todas las librerías open source utilizadas

---

<div align="center">

**Si este proyecto te ayudó, ¡dale una ⭐ en GitHub!**

[Reportar Bug](https://github.com/tu-usuario/analisis-videojuegos/issues) · [Solicitar Feature](https://github.com/tu-usuario/analisis-videojuegos/issues)

</div>

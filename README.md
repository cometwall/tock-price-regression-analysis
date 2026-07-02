# Stock Price Regression Analysis

Análisis de regresión lineal aplicado a datos históricos de precios de acciones con visualización de velas japonesas (candlestick chart) y predicción de la próxima semana.

## Tecnologías Utilizadas

- **Python 3.x**
- **pandas**: Manipulación y análisis de datos
- **numpy**: Cálculos numéricos y regresión lineal
- **mplfinance**: Visualización especializada en gráficos financieros
- **matplotlib**: Gráficos complementarios

## Estructura del Proyecto

```
.
├── Diagrama.py           # Script principal con el análisis
├── Data.csv              # Datos históricos de precios
├── README.md             # Este archivo
└── .gitignore            # Archivos excluidos del repositorio
```

## Instalación

1. Clona este repositorio:
```bash
git clone https://github.com/tu-usuario/stock-price-regression-analysis.git
cd stock-price-regression-analysis
```

2. Instala las dependencias:
```bash
pip install pandas numpy mplfinance matplotlib openpyxl
```

## Uso

Ejecuta el script principal:
```bash
python Diagrama.py
```

El programa:
1. Carga los datos desde `Data.csv`
2. Calcula las regresiones lineales para cada serie de precios
3. Genera predicciones para la próxima semana
4. Crea un gráfico interactivo con las velas y líneas de regresión
5. Exporta los resultados a `Data_con_prediccion.xlsx`

## Características

- **Cálculo manual de regresión lineal**: Implementación de las fórmulas β₀ y β₁ desde cero
- **Múltiples líneas de regresión**: Una para cada componente del precio (Open, High, Low, Close)
- **Ecuaciones en la leyenda**: Cada línea muestra su ecuación de regresión correspondiente
- **Predicción temporal**: Estimación basada en tendencias históricas

## Formato de Datos

El archivo `Data.csv` debe contener las siguientes columnas:
- `Fecha`: Fecha en formato ISO 8601
- `Open`: Precio de apertura
- `High`: Precio máximo
- `Low`: Precio mínimo
- `Close`: Precio de cierre

## 👤 Autor

Desarrollado como proyecto académico de Minería de Datos, Jose Martin Escobar Robles.

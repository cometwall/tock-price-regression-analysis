import pandas as pd
import mplfinance as mpf
import numpy as np
import matplotlib.pyplot as plt

# Cargar los datos desde el archivo CSV
archivo_csv = 'Data.csv'  # Reemplaza con la ruta correcta
df = pd.read_csv(archivo_csv)

# Eliminar espacios en blanco en los nombres de las columnas
df.columns = df.columns.str.strip()

# Renombrar las columnas para que mplfinance las reconozca
df.rename(columns={'Close': 'close', 'High': 'high', 'Low': 'low', 'Open': 'open'}, inplace=True)

# Convertir la columna 'Fecha' a un índice de tipo datetime
df['Fecha'] = pd.to_datetime(df['Fecha'])
df.set_index('Fecha', inplace=True)

# Imprimir los primeros registros para verificar
print(df.head())

# Función para calcular los coeficientes de la regresión lineal
def calcular_regresion(x, y):
    n = len(x)
    suma_xy = np.sum(x * y)
    suma_x = np.sum(x)
    suma_y = np.sum(y)
    suma_x2 = np.sum(x**2)
    
    # Calcular β1 (pendiente)
    beta_1 = (n * suma_xy - suma_x * suma_y) / (n * suma_x2 - suma_x**2)
    
    # Calcular β0 (intersección)
    beta_0 = (suma_y - beta_1 * suma_x) / n
    
    return beta_0, beta_1

# Generar el índice (x) como el número de la fila
x = np.arange(len(df))

# Calcular la regresión para cada columna
beta_0_open, beta_1_open = calcular_regresion(x, df['open'])
beta_0_high, beta_1_high = calcular_regresion(x, df['high'])
beta_0_low, beta_1_low = calcular_regresion(x, df['low'])
beta_0_close, beta_1_close = calcular_regresion(x, df['close'])

# Crear las líneas de regresión para cada columna
df['reg_open'] = beta_0_open + beta_1_open * x
df['reg_high'] = beta_0_high + beta_1_high * x
df['reg_low'] = beta_0_low + beta_1_low * x
df['reg_close'] = beta_0_close + beta_1_close * x

# Calcular la predicción de la siguiente semana
siguiente_semana = len(df)
pred_open = beta_0_open + beta_1_open * siguiente_semana
pred_high = beta_0_high + beta_1_high * siguiente_semana
pred_low = beta_0_low + beta_1_low * siguiente_semana
pred_close = beta_0_close + beta_1_close * siguiente_semana

# Crear un DataFrame para la predicción
prediccion_df = pd.DataFrame({
    'open': [pred_open],
    'high': [pred_high],
    'low': [pred_low],
    'close': [pred_close]
}, index=[df.index[-1] + pd.Timedelta(weeks=1)])

# Agregar la predicción al DataFrame original
df_con_prediccion = pd.concat([df, prediccion_df])

# Eliminar la zona horaria del índice de fecha
df.index = df.index.tz_localize(None)
df_con_prediccion.index = df_con_prediccion.index.tz_localize(None)

# Verificar si las columnas de regresión están presentes y eliminarlas
if 'reg_open' in df_con_prediccion.columns:
    df_con_prediccion = df_con_prediccion.drop(columns=['reg_open', 'reg_high', 'reg_low', 'reg_close'])
    
# Guardar el DataFrame con la predicción en un archivo Excel
df_con_prediccion.to_excel('Data_con_prediccion.xlsx', sheet_name='Predicciones')

# Configuración para agregar líneas adicionales en mplfinance con ecuaciones en la leyenda
add_plots = [
    mpf.make_addplot(df['reg_open'], color='blue', linestyle='--',
                     label=f'Regresión Open: y = {beta_0_open:.2f} + {beta_1_open:.2f}x'),
    mpf.make_addplot(df['reg_high'], color='green', linestyle='--',
                     label=f'Regresión High: y = {beta_0_high:.2f} + {beta_1_high:.2f}x'),
    mpf.make_addplot(df['reg_low'], color='red', linestyle='--',
                     label=f'Regresión Low: y = {beta_0_low:.2f} + {beta_1_low:.2f}x'),
    mpf.make_addplot(df['reg_close'], color='purple', linestyle='--',
                     label=f'Regresión Close: y = {beta_0_close:.2f} + {beta_1_close:.2f}x'),
]

# Graficar el diagrama de velas con las líneas de regresión
fig, ax = mpf.plot(df, type='candle', style='charles', title='Diagrama de Velas con Líneas de Regresión',
                   ylabel='Precio', addplot=add_plots, figsize=(12, 8), datetime_format='%Y-%m-%d',
                   returnfig=True)

# Configurar todas las fechas como etiquetas del eje x
ax[0].set_xticks(np.arange(len(df.index)))  # Posiciones de las etiquetas
ax[0].set_xticklabels(df.index.strftime('%Y-%m-%d'), rotation=45)  # Etiquetas de fechas formateadas
plt.tight_layout()

# Mostrar leyenda
plt.legend(loc="upper left")
plt.show()
import pandas as pd
import matplotlib.pyplot as plt
import os

def analizar_clima():
    # Usar rutas relativas para garantizar reproducibilidad
    ruta_datos = os.path.join('datos', 'monthly.csv')
    ruta_resultados = os.path.join('resultados', 'evolucion_temperatura.png')
    
    # 1. Importar el archivo CSV
    df = pd.read_csv(ruta_datos)
    
    # Filtrar solo una de las fuentes de datos (GISTEMP) para limpiar el análisis
    df_gistemp = df[df['Source'] == 'GISTEMP'].copy()
    
    # 2. Calcular los indicadores requeridos por la cátedra
    temp_promedio = df_gistemp['Mean'].mean()
    temp_maxima = df_gistemp['Mean'].max()
    temp_minima = df_gistemp['Mean'].min()
    
    print("--- RESULTADOS DEL ANÁLISIS CLIMÁTICO ---")
    print(f"Temperatura Promedio Histórica Anomalía: {temp_promedio:.4f}")
    print(f"Anomalía Máxima Registrada: {temp_maxima}")
    print(f"Anomalía Mínima Registrada: {temp_minima}\n")
    
    # 3. Generar el gráfico estadístico solicitado
    plt.figure(figsize=(10, 5))
    # Ordenamos cronológicamente de forma inversa para graficar del pasado al presente
    df_gistemp['Date'] = pd.to_datetime(df_gistemp['Date'])
    df_gistemp = df_gistemp.sort_values('Date')
    
    plt.plot(df_gistemp['Date'], df_gistemp['Mean'], color='teal', label='Anomalía Mensual')
    plt.title('Evolución de las Anomalías de Temperatura Global (GISTEMP)')
    plt.xlabel('Año')
    plt.ylabel('Anomalía de Temperatura')
    plt.grid(True)
    plt.legend()
    
    # 4. Guardar el gráfico en la carpeta /resultados
    plt.savefig(ruta_resultados)
    print(f"Gráfico guardado exitosamente en: {ruta_resultados}")

if __name__ == "__main__":
    analizar_clima()

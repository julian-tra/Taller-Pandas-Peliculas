import pandas as pd
import matplotlib.pyplot as plt

# 1. Leer el archivo peliculas.csv
df = pd.read_csv('peliculas.csv')

# 2. Extraer y transformar datos
# Crear un nuevo DataFrame únicamente con título, género y calificación
df_nuevo = df[['titulo', 'genero', 'calificacion']].copy()

# Crear la columna 'clasica': Sí si fue estrenada antes de 1995, No en caso contrario
df_nuevo['clasica'] = df['anio'].apply(lambda anio: 'Sí' if anio < 1995 else 'No')

# Función para determinar la apreciación según la calificación
def obtener_apreciacion(calificacion):
    if calificacion > 8.5:
        return 'Excelente'
    elif calificacion >= 7.0:
        return 'Buena'
    elif calificacion >= 5.0:
        return 'Regular'
    elif calificacion >= 3.0:
        return 'Mala'
    else:
        return 'Pésima'

# Crear la columna 'Apreciacion'
df_nuevo['Apreciacion'] = df_nuevo['calificacion'].apply(obtener_apreciacion)

# Exportar el resultado a un nuevo archivo .csv
df_nuevo.to_csv('peliculas_procesadas.csv', index=False)

# 3. Analizar datos y generar gráficas de barras
# Gráfica 1: Promedio de calificación por género
promedio_genero = df_nuevo.groupby('genero')['calificacion'].mean().sort_values(ascending=False)

plt.figure(figsize=(10, 6))
promedio_genero.plot(kind='bar', color='skyblue', edgecolor='black')
plt.title('Promedio de Calificación por Género')
plt.xlabel('Género')
plt.ylabel('Promedio de Calificación')
plt.xticks(rotation=45, ha='right')
plt.ylim(0, 10)
plt.tight_layout()
plt.savefig('generosCalificaciones.png')
plt.close()

# Gráfica 2: Cantidad de películas por género
cantidad_genero = df_nuevo['genero'].value_counts()

plt.figure(figsize=(10, 6))
cantidad_genero.plot(kind='bar', color='salmon', edgecolor='black')
plt.title('Cantidad de Películas por Género')
plt.xlabel('Género')
plt.ylabel('Cantidad de Películas')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('generosCantidad.png')
plt.close()

print("Proceso finalizado con éxito. Archivos generados.")
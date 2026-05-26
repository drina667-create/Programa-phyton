# Ronil Alfredo Gomez Palmera
# Grupo:213022_125
# Ingenieria Electronica
# Autoría propia
# Problema 4 - Videoteca Digital
# Matriz:
# [Título, Año de Lanzamiento, Calificación, Género]

videoteca = [
    ["Inception", 2010, 9, "Ciencia Ficción"],
    ["Titanic", 1997, 8, "Drama"],
    ["Avengers: Endgame", 2019, 9, "Acción"],
    ["Interstellar", 2014, 10, "Ciencia Ficción"],
    ["Joker", 2019, 8, "Drama"],
    ["The Batman", 2022, 9, "Acción"],
    ["Encanto", 2021, 7, "Animación"]
]

# Función para contar títulos
def contar_titulos_populares(matriz, calificacion_minima, anio_limite):

    contador = 0

    # Recorrer la matriz
    for titulo in matriz:

        nombre = titulo[0]
        anio = titulo[1]
        calificacion = titulo[2]

        # Validar condiciones
        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1

    return contador


# Parámetros de búsqueda
umbral_calificacion = 8
anio_referencia = 2015

# Llamado de la función
resultado = contar_titulos_populares(
    videoteca,
    umbral_calificacion,
    anio_referencia
)

# Mostrar resultado
print("Cantidad de títulos que cumplen los criterios:", resultado)
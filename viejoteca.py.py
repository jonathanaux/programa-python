
# Matriz de títulos de la videoteca
videoteca = [
    ["Avatar", 2009, 9, "Ciencia ficción"],
    ["Titanic", 1997, 8, "Romance"],
    ["Oppenheimer", 2023, 9, "Drama"],
    ["Intensamente 2", 2024, 10, "Animación"],
    ["Joker", 2019, 8, "Drama"],
    ["Toy Story", 1995, 7, "Animación"],
    ["Dune 2", 2024, 9, "Ciencia ficción"],
    ["Barbie", 2023, 8, "Comedia"]
]


def contar_titulos(matriz, umbral, anio_limite):
    contador = 0

    for titulo in matriz:
        calificacion = titulo[2]
        anio = titulo[1]

        if calificacion >= umbral and anio >= anio_limite:
            contador += 1

    return contador



umbral = 8
anio_limite = 2020

# Llamada a la función
total = contar_titulos(videoteca, umbral, anio_limite)


print("Total de títulos que cumplen los criterios:", total)

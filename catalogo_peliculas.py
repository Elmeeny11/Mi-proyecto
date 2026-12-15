"""Catálogo de películas con una lista de diccionarios."""


def pelicula(titulo, director, anio, genero, duracion):
    """Crea el registro de una película."""
    return {"titulo": titulo, "director": director, "año": anio,
            "genero": genero, "duracion": duracion}


PELICULAS = [
    pelicula("Toy Story", "John Lasseter", 1995, "Animación", 81),
    pelicula("El laberinto del fauno", "Guillermo del Toro", 2006,
             "Fantasía", 118),
    pelicula("El origen", "Christopher Nolan", 2010, "Ciencia ficción", 148),
    pelicula("Interestelar", "Christopher Nolan", 2014,
             "Ciencia ficción", 169),
    pelicula("Coco", "Lee Unkrich", 2017, "Animación", 105),
    pelicula("Roma", "Alfonso Cuarón", 2018, "Drama", 135),
]


def sin_acentos(texto):
    """Pasa a minúsculas y quita acentos para comparar."""
    return texto.strip().lower().translate(str.maketrans("áéíóú", "aeiou"))


def filtrar_por_genero(peliculas, genero):
    return [p for p in peliculas
            if sin_acentos(p["genero"]) == sin_acentos(genero)]


def filtrar_por_anio(peliculas, anio):
    return [p for p in peliculas if p["año"] > anio]


def ordenar_por_duracion(peliculas, descendente=False):
    return sorted(peliculas, key=lambda p: p["duracion"], reverse=descendente)


def duracion_promedio(peliculas):
    return sum(p["duracion"] for p in peliculas) / len(peliculas)


def mostrar(peliculas):
    """Muestra una lista de películas."""
    if not peliculas:
        print("No hay películas que coincidan.")
    for p in peliculas:
        print(f"{p['titulo']} ({p['año']}) | {p['director']} | "
              f"{p['genero']} | {p['duracion']} min")


def main():
    mostrar(PELICULAS)
    while True:
        print("\n1. Filtrar por género  2. Filtrar por año  "
              "3. Duración ascendente\n4. Duración descendente  "
              "5. Duración promedio  6. Salir")
        match input("Opción: ").strip():
            case "1":
                mostrar(filtrar_por_genero(PELICULAS, input("Género: ")))
            case "2":
                try:
                    anio = int(input("Películas después del año: "))
                    mostrar(filtrar_por_anio(PELICULAS, anio))
                except ValueError:
                    print("Error: escribe un año con números.")
            case "3":
                mostrar(ordenar_por_duracion(PELICULAS))
            case "4":
                mostrar(ordenar_por_duracion(PELICULAS, descendente=True))
            case "5":
                promedio = duracion_promedio(PELICULAS)
                print(f"Duración promedio: {promedio:.2f} minutos")
            case "6":
                print("Hasta luego.")
                break
            case _:
                print("Error: opción no válida.")


if __name__ == "__main__":
    main()

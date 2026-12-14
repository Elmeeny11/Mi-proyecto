"""Muestra información sobre artistas y películas."""


def main():
    tema = input("Escribe un artista o película: ").strip().lower()

    match tema:
        case "shakira":
            print("Cantante y compositora de Colombia.")
            print("Discos destacados: Pies descalzos y Laundry Service.")
        case "juan gabriel":
            print("Cantautor de México, conocido como el Divo de Juárez.")
            print("Canciones destacadas: Querida y Amor eterno.")
        case "inception":
            print("Director: Christopher Nolan. Año: 2010.")
            print("Un ladrón entra en los sueños para implantar una idea.")
        case "coco":
            print("Director: Lee Unkrich. Año: 2017.")
            print("Un niño viaja al mundo de los muertos en busca de su familia.")
        case "interstellar":
            print("Director: Christopher Nolan. Año: 2014.")
            print("Un grupo de astronautas busca un nuevo hogar para la humanidad.")
        case _:
            print("No tengo información sobre ese tema.")


if __name__ == "__main__":
    try:
        main()
    except ValueError:
        print("Error: escribe solo números.")

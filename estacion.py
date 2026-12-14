"""Determina la estación del año a partir del número de mes."""


def main():
    mes = int(input("Número de mes (1 a 12): "))

    match mes:
        case 3 | 4 | 5:
            print("La estación es Primavera.")
        case 6 | 7 | 8:
            print("La estación es Verano.")
        case 9 | 10 | 11:
            print("La estación es Otoño.")
        case 12 | 1 | 2:
            print("La estación es Invierno.")
        case _:
            print("Mes no válido.")


if __name__ == "__main__":
    try:
        main()
    except ValueError:
        print("Error: escribe solo números.")

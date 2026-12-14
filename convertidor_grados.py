"""Convierte grados Celsius a Fahrenheit o Kelvin."""

CERO_ABSOLUTO = -273.15


def main():
    celsius = float(input("Temperatura en grados Celsius: "))

    if celsius < CERO_ABSOLUTO:
        print("La temperatura no puede ser menor al cero absoluto.")
        return

    print("1. Fahrenheit")
    print("2. Kelvin")
    opcion = input("Elige una opción: ")

    match opcion:
        case "1":
            fahrenheit = celsius * 9 / 5 + 32
            print(f"{celsius:.2f} °C equivalen a {fahrenheit:.2f} °F")
        case "2":
            kelvin = celsius - CERO_ABSOLUTO
            print(f"{celsius:.2f} °C equivalen a {kelvin:.2f} K")
        case _:
            print("Opción no válida.")


if __name__ == "__main__":
    try:
        main()
    except ValueError:
        print("Error: escribe solo números.")

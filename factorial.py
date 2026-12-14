"""Calcula el factorial de un número."""

MAXIMO = 1000

def pedir_entero(mensaje):
    """Pide un número entero hasta que sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Error: escribe un número entero.")


def main():
    numero = pedir_entero("Número: ")
    while numero < 0 or numero > MAXIMO:
        print(f"Error: escribe un número entre 0 y {MAXIMO}.")
        numero = pedir_entero("Número: ")

    factorial = 1
    for i in range(1, numero + 1):
        factorial *= i

    print(f"El factorial de {numero} es {factorial}")


if __name__ == "__main__":
    main()

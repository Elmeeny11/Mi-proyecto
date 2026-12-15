"""Suma los elementos de una lista."""

CANTIDAD = 5


def pedir_entero(mensaje):
    """Pide un número entero hasta que sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Error: escribe un número entero.")


def main():
    numeros = []
    for i in range(CANTIDAD):
        numeros.append(pedir_entero(f"Número {i + 1}: "))

    suma = 0
    for numero in numeros:
        suma += numero

    print(f"Lista: {numeros}")
    print(f"La suma total es {suma}")


if __name__ == "__main__":
    main()

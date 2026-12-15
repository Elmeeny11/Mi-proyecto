"""Invierte el orden de los elementos de una lista."""

CANTIDAD = 6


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

    invertida = []
    for i in range(len(numeros) - 1, -1, -1):
        invertida.append(numeros[i])

    print(f"Lista original: {numeros}")
    print(f"Lista invertida: {invertida}")


if __name__ == "__main__":
    main()

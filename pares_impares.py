"""Cuenta los números pares e impares de una lista."""

CANTIDAD = 10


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

    pares = 0
    impares = 0
    for numero in numeros:
        if numero % 2 == 0:
            pares += 1
        else:
            impares += 1

    print(f"Lista: {numeros}")
    print(f"Pares: {pares}")
    print(f"Impares: {impares}")


if __name__ == "__main__":
    main()

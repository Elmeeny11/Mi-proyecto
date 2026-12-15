"""Encuentra el número mayor y el menor de una lista."""

CANTIDAD = 8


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

    mayor = numeros[0]
    menor = numeros[0]
    for numero in numeros:
        if numero > mayor:
            mayor = numero
        if numero < menor:
            menor = numero

    print(f"Lista: {numeros}")
    print(f"Número mayor: {mayor}")
    print(f"Número menor: {menor}")


if __name__ == "__main__":
    main()

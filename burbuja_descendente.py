"""Ordenamiento burbuja en forma descendente."""

def pedir_entero(mensaje):
    """Pide un número entero hasta que sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Error: escribe un número entero.")


def leer_lista():
    """Pide la cantidad de elementos y después cada número."""
    cantidad = pedir_entero("¿Cuántos elementos?: ")
    while cantidad <= 0:
        print("Error: la cantidad debe ser mayor que 0.")
        cantidad = pedir_entero("¿Cuántos elementos?: ")

    numeros = []
    for i in range(cantidad):
        numeros.append(pedir_entero(f"Número {i + 1}: "))
    return numeros


def burbuja_descendente(numeros):
    """Ordena comparando vecinos e intercambiándolos si hace falta."""
    n = len(numeros)
    for pasada in range(n - 1):
        hubo_cambio = False
        for i in range(n - 1 - pasada):
            if numeros[i] < numeros[i + 1]:
                numeros[i], numeros[i + 1] = numeros[i + 1], numeros[i]
                hubo_cambio = True
        if not hubo_cambio:  # La lista ya está ordenada
            break


def main():
    numeros = leer_lista()
    print(f"Lista original: {numeros}")
    burbuja_descendente(numeros)
    print(f"Lista ordenada (descendente): {numeros}")


if __name__ == "__main__":
    main()

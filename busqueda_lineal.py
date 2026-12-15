"""Busca un número revisando la lista uno por uno."""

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


def busqueda_lineal(numeros, buscado):
    """Devuelve el índice del número o -1 si no está."""
    for i in range(len(numeros)):
        if numeros[i] == buscado:
            return i
    return -1


def main():
    numeros = leer_lista()
    buscado = pedir_entero("Número a buscar: ")
    indice = busqueda_lineal(numeros, buscado)

    print(f"Lista: {numeros}")
    if indice == -1:
        print(f"El número {buscado} no está en la lista.")
    else:
        print(f"El número {buscado} está en la posición {indice + 1}.")


if __name__ == "__main__":
    main()

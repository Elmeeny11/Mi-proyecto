"""Busca un número partiendo a la mitad una lista ordenada."""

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


def busqueda_binaria(numeros, buscado):
    """Devuelve el índice del número o -1 si no está."""
    inicio = 0
    fin = len(numeros) - 1
    while inicio <= fin:
        medio = (inicio + fin) // 2
        if numeros[medio] == buscado:
            return medio
        if numeros[medio] < buscado:
            inicio = medio + 1
        else:
            fin = medio - 1
    return -1


def main():
    numeros = leer_lista()
    numeros.sort()  # La búsqueda binaria necesita la lista ordenada
    print(f"Lista ordenada: {numeros}")

    buscado = pedir_entero("Número a buscar: ")
    indice = busqueda_binaria(numeros, buscado)

    if indice == -1:
        print(f"El número {buscado} no está en la lista.")
    else:
        print(f"El número {buscado} está en la posición {indice + 1} "
              "de la lista ordenada.")


if __name__ == "__main__":
    main()

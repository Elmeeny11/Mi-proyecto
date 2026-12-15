"""Compara las búsquedas lineal y binaria en 1000 números."""

import random

CANTIDAD = 1000
MAXIMO = 10000

def pedir_entero(mensaje):
    """Pide un número entero hasta que sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Error: escribe un número entero.")


# ¿Por qué la búsqueda binaria es más eficiente?
# La búsqueda lineal revisa los números uno por uno, así que en el peor
# caso hace 1000 comparaciones. La binaria aprovecha que la lista está
# ordenada: mira el número de en medio y descarta la mitad de la lista en
# cada paso. Por eso, con 1000 números, necesita como máximo 10.
def busqueda_lineal(numeros, buscado):
    """Devuelve el índice (o -1) y las comparaciones hechas."""
    comparaciones = 0
    for i in range(len(numeros)):
        comparaciones += 1
        if numeros[i] == buscado:
            return i, comparaciones
    return -1, comparaciones


def busqueda_binaria(numeros, buscado):
    """Devuelve el índice (o -1) y las comparaciones hechas."""
    comparaciones = 0
    inicio = 0
    fin = len(numeros) - 1
    while inicio <= fin:
        medio = (inicio + fin) // 2
        comparaciones += 1  # Se revisa un elemento de la lista
        if numeros[medio] == buscado:
            return medio, comparaciones
        if numeros[medio] < buscado:
            inicio = medio + 1
        else:
            fin = medio - 1
    return -1, comparaciones


def mostrar_resultado(nombre, indice, comparaciones):
    """Muestra la posición encontrada y las comparaciones."""
    if indice == -1:
        print(f"{nombre}: no encontrado, {comparaciones} comparaciones")
    else:
        print(f"{nombre}: posición {indice + 1}, "
              f"{comparaciones} comparaciones")


def main():
    # sample() elige números sin repetir
    numeros = sorted(random.sample(range(1, MAXIMO + 1), CANTIDAD))
    print(f"Se generaron {CANTIDAD} números entre 1 y {MAXIMO}.")
    print(f"Algunos que están en la lista: {numeros[0]}, "
          f"{numeros[499]}, {numeros[-1]}")

    buscado = pedir_entero("Número a buscar: ")
    mostrar_resultado("Lineal", *busqueda_lineal(numeros, buscado))
    mostrar_resultado("Binaria", *busqueda_binaria(numeros, buscado))


if __name__ == "__main__":
    main()

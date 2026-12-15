"""Calcula la transpuesta de una matriz de 3x3."""

N = 3


def pedir_entero(mensaje):
    """Pide un número entero hasta que sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Error: escribe un número entero.")


def leer_matriz(nombre):
    """Lee una matriz de N x N y la guarda como lista de listas."""
    print(f"Matriz {nombre}:")
    matriz = []
    for i in range(N):
        fila = []
        for j in range(N):
            fila.append(pedir_entero(f"  Fila {i + 1}, columna {j + 1}: "))
        matriz.append(fila)
    return matriz


def mostrar_matriz(titulo, matriz):
    """Muestra una matriz fila por fila."""
    print(f"{titulo}:")
    for fila in matriz:
        print(fila)


def main():
    matriz = leer_matriz("A")

    transpuesta = []
    for j in range(N):
        fila = []
        for i in range(N):
            fila.append(matriz[i][j])
        transpuesta.append(fila)

    mostrar_matriz("Matriz original", matriz)
    mostrar_matriz("Matriz transpuesta", transpuesta)


if __name__ == "__main__":
    main()

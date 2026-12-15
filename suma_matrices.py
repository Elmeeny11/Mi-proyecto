"""Suma dos matrices de 2x2."""

N = 2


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
    a = leer_matriz("A")
    b = leer_matriz("B")

    resultado = []
    for i in range(N):
        fila = []
        for j in range(N):
            fila.append(a[i][j] + b[i][j])
        resultado.append(fila)

    mostrar_matriz("Matriz A", a)
    mostrar_matriz("Matriz B", b)
    mostrar_matriz("Suma A + B", resultado)


if __name__ == "__main__":
    main()

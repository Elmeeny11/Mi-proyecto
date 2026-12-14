"""Cuenta números positivos, negativos y ceros."""

import math

def pedir_entero(mensaje):
    """Pide un número entero hasta que sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Error: escribe un número entero.")


def pedir_numero(mensaje):
    """Pide un número (puede tener decimales) hasta que sea válido."""
    while True:
        try:
            numero = float(input(mensaje))
            if math.isfinite(numero):
                return numero
        except ValueError:
            pass
        print("Error: escribe un número válido.")


def main():
    cantidad = pedir_entero("¿Cuántos números vas a ingresar?: ")
    while cantidad < 0:
        print("Error: la cantidad no puede ser negativa.")
        cantidad = pedir_entero("¿Cuántos números vas a ingresar?: ")

    mayores = 0
    menores = 0
    ceros = 0
    for i in range(1, cantidad + 1):
        numero = pedir_numero(f"Número {i}: ")
        if numero > 0:
            mayores += 1
        elif numero < 0:
            menores += 1
        else:
            ceros += 1

    print(f"Mayores que 0: {mayores}")
    print(f"Menores que 0: {menores}")
    print(f"Iguales a 0: {ceros}")


if __name__ == "__main__":
    main()

"""Calcula la media de los números positivos."""

import math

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
    suma = 0
    contador = 0
    print("Ingresa números positivos. Un número negativo termina.")
    numero = pedir_numero("Número: ")

    while numero >= 0:
        if numero == 0:
            print("El 0 no es positivo, no se cuenta.")
        else:
            suma += numero
            contador += 1
        numero = pedir_numero("Número: ")

    if contador == 0:
        print("No ingresaste números positivos.")
    else:
        print(f"La media es {suma / contador:.2f}")


if __name__ == "__main__":
    main()

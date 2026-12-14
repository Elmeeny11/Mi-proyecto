"""Juego para adivinar un número del 1 al 100."""

import random

MINIMO = 1
MAXIMO = 100

def pedir_entero(mensaje):
    """Pide un número entero hasta que sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Error: escribe un número entero.")


def main():
    secreto = random.randint(MINIMO, MAXIMO)
    intentos = 0
    supuesto = None

    while supuesto != secreto:
        supuesto = pedir_entero(f"Adivina el número ({MINIMO}-{MAXIMO}): ")
        if supuesto < MINIMO or supuesto > MAXIMO:
            print("Fuera de rango.")
            continue
        intentos += 1
        if supuesto > secreto:
            print("Demasiado alto.")
        elif supuesto < secreto:
            print("Demasiado bajo.")

    print(f"¡Correcto! Era {secreto}. Intentos: {intentos}")


if __name__ == "__main__":
    main()

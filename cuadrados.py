"""Muestra los cuadrados (do-while simulado)."""

MAXIMO = 1000

def pedir_entero(mensaje):
    """Pide un número entero hasta que sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Error: escribe un número entero.")


def main():
    numero = pedir_entero("Número entero positivo: ")
    while numero <= 0 or numero > MAXIMO:
        print(f"Error: escribe un número entre 1 y {MAXIMO}.")
        numero = pedir_entero("Número entero positivo: ")

    contador = 1
    while True:
        print(f"{contador}^2 = {contador ** 2}")
        contador += 1
        if contador > numero:
            break


if __name__ == "__main__":
    main()

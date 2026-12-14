"""Genera una secuencia aritmética (do-while simulado)."""

LIMITE = 1000

def pedir_entero(mensaje):
    """Pide un número entero hasta que sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Error: escribe un número entero.")


def main():
    primero = pedir_entero("Primer número: ")

    diferencia = pedir_entero("Diferencia: ")
    while diferencia <= 0:
        print("Error: la diferencia debe ser mayor que 0.")
        diferencia = pedir_entero("Diferencia: ")

    maximo = pedir_entero("Número máximo: ")
    while maximo < primero or (maximo - primero) // diferencia >= LIMITE:
        print(f"Error: el máximo debe ser al menos {primero} "
              f"y generar hasta {LIMITE} términos.")
        maximo = pedir_entero("Número máximo: ")

    actual = primero
    while True:
        print(f"{actual}")
        actual += diferencia
        if actual > maximo:
            break


if __name__ == "__main__":
    main()

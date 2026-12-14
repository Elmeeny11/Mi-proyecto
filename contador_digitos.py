"""Cuenta los dígitos de un número entero."""

def pedir_entero(mensaje):
    """Pide un número entero hasta que sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Error: escribe un número entero.")


def main():
    numero = pedir_entero("Escribe un número entero: ")
    restante = abs(numero)  # El signo menos no es un dígito
    digitos = 1             # Todo número tiene al menos un dígito

    while restante >= 10:
        restante //= 10
        digitos += 1

    print(f"El número {numero} tiene {digitos} dígitos")


if __name__ == "__main__":
    main()

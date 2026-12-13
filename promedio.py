"""Calcula el promedio de tres números ingresados por el usuario."""

CANTIDAD_NUMEROS = 3


def main():
    numero1 = float(input("Primer número: "))
    numero2 = float(input("Segundo número: "))
    numero3 = float(input("Tercer número: "))

    promedio = (numero1 + numero2 + numero3) / CANTIDAD_NUMEROS

    print(f"El promedio es: {promedio:.2f}")


if __name__ == "__main__":
    main()

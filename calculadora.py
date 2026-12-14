"""Calculadora básica con menú."""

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
    while True:
        print("\n1. Suma  2. Resta  3. Multiplicación  4. División  5. Salir")
        opcion = input("Elige una opción: ").strip()

        if opcion == "5":
            break
        if opcion not in ("1", "2", "3", "4"):
            print("Error: opción no válida.")
            continue

        a = pedir_numero("Primer número: ")
        b = pedir_numero("Segundo número: ")

        match opcion:
            case "1":
                print(f"Resultado: {a + b:.2f}")
            case "2":
                print(f"Resultado: {a - b:.2f}")
            case "3":
                print(f"Resultado: {a * b + 0:.2f}")
            case "4":
                if b == 0:
                    print("Error: no se puede dividir entre cero.")
                else:
                    print(f"Resultado: {a / b + 0:.2f}")

        respuesta = input("¿Deseas continuar? (s/n): ").strip().lower()
        while respuesta not in ("s", "n"):
            respuesta = input("Escribe s o n: ").strip().lower()
        if respuesta == "n":
            break

    print("Hasta luego.")


if __name__ == "__main__":
    main()

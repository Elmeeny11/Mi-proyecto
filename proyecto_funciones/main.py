"""Programa principal que usa los módulos matematicas y validaciones."""

import math

import matematicas
import validaciones


def pedir_numero(mensaje, tipo, minimo, maximo):
    """Pide un número (int o float) dentro de un rango."""
    while True:
        try:
            numero = tipo(input(mensaje))
            if minimo <= numero <= maximo and math.isfinite(numero):
                return numero
        except ValueError:
            pass
        print(f"Error: escribe un número entre {minimo} y {maximo}.")


def si_no(valor):
    """Convierte un booleano en "Sí" o "No"."""
    return "Sí" if valor else "No"


def main():
    """Muestra el menú hasta que el usuario elija salir."""
    while True:
        print("\n1. Círculo  2. ¿Es primo?  3. Factorial  4. ¿Puede votar?")
        print("5. ¿Es palíndromo?  6. ¿Email válido?  7. Salir")
        match input("Opción: ").strip():
            case "1":
                radio = pedir_numero("Radio: ", float, 0, 1_000_000)
                print(f"Área: {matematicas.area_circulo(radio):.2f}")
                perimetro = matematicas.perimetro_circulo(radio)
                print(f"Perímetro: {perimetro:.2f}")
            case "2":
                n = pedir_numero("Número entero: ", int, -10**9, 10**9)
                print(f"¿Es primo? {si_no(matematicas.es_primo(n))}")
            case "3":
                n = pedir_numero("Número entero: ", int, 0, 1000)
                print(f"Factorial: {matematicas.factorial(n)}")
            case "4":
                edad = pedir_numero("Edad: ", int, 0, 120)
                print(f"¿Puede votar? {si_no(validaciones.puede_votar(edad))}")
            case "5":
                texto = input("Texto: ")
                resultado = validaciones.es_palindromo(texto)
                print(f"¿Es palíndromo? {si_no(resultado)}")
            case "6":
                email = input("Email: ").strip()
                resultado = validaciones.es_email_valido(email)
                print(f"¿Email válido? {si_no(resultado)}")
            case "7":
                print("Hasta luego.")
                break
            case _:
                print("Error: opción no válida.")


if __name__ == "__main__":
    main()

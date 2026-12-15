"""Programa principal que usa las funciones del módulo utilidades."""

import utilidades

PALABRA_SALIR = "salir"


class Salir(Exception):
    """Se lanza cuando el usuario escribe la palabra para salir."""


def pedir(mensaje, obligatorio=True):
    """Pide un dato. Termina el programa si se escribe "salir"."""
    while True:
        dato = input(mensaje)
        if dato.strip().casefold() == PALABRA_SALIR:
            raise Salir
        if dato.strip() or not obligatorio:
            return dato
        print("Error: este dato no puede quedar vacío.")


def pedir_fecha():
    """Pide una fecha válida y calcula las otras dos fechas."""
    while True:
        fecha = pedir("Fecha (YYYY-MM-DD): ").strip()
        try:
            return (utilidades.fecha_semana_despues(fecha),
                    utilidades.fecha_mes_antes(fecha))
        except (ValueError, OverflowError):
            print("Error: fecha no válida. Ejemplo: 2026-12-14")


def si_no(valor):
    """Convierte un booleano en "Sí" o "No"."""
    return "Sí" if valor else "No"


def main():
    """Repite el proceso hasta que el usuario escriba "salir"."""
    print('Escribe "salir" en cualquier momento para terminar.')
    try:
        while True:
            print("\n--- FECHAS ---")
            semana, mes = pedir_fecha()
            print(f"Una semana después: {semana}")
            print(f"Un mes antes:       {mes}")

            print("\n--- CADENAS ---")
            cad1 = pedir("Primera cadena: ", obligatorio=False)
            cad2 = pedir("Segunda cadena: ", obligatorio=False)
            longitud, iguales, sin_may = utilidades.comparar_cadenas(cad1, cad2)
            print(f"Misma longitud:               {si_no(longitud)}")
            print(f"Son iguales:                  {si_no(iguales)}")
            print(f"Iguales ignorando mayúsculas: {si_no(sin_may)}")

            print("\n--- CONTAR PALABRA ---")
            texto = pedir("Texto: ")
            palabra = pedir("Palabra a contar: ")
            veces = utilidades.contar_palabra(texto, palabra)
            print(f"'{palabra.strip()}' aparece {veces} vez/veces.")

            print("\n--- NOMBRE ---")
            nombre = pedir("Nombre completo: ")
            print(f"En mayúsculas: {utilidades.nombre_mayusculas(nombre)}")
    except Salir:
        print("Programa terminado.")


if __name__ == "__main__":
    main()

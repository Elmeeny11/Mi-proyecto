"""Guarda los datos de un estudiante en un diccionario."""


def pedir_texto(mensaje):
    """Pide un texto que no esté vacío."""
    texto = input(mensaje).strip()
    while texto == "":
        print("Error: este dato no puede quedar vacío.")
        texto = input(mensaje).strip()
    return texto


def pedir_numero(mensaje, tipo, minimo, maximo):
    """Pide un número (int o float) dentro de un rango."""
    while True:
        try:
            numero = tipo(input(mensaje))
            if minimo <= numero <= maximo:
                return numero
        except ValueError:
            pass
        print(f"Error: escribe un número entre {minimo} y {maximo}.")


def main():
    estudiante = {
        "nombre": pedir_texto("Nombre: "),
        "edad": pedir_numero("Edad: ", int, 1, 120),
        "carrera": pedir_texto("Carrera: "),
        "promedio": pedir_numero("Promedio (0-100): ", float, 0, 100),
    }

    print("\n===== FICHA DEL ESTUDIANTE =====")
    print(f"Nombre:   {estudiante['nombre']}")
    print(f"Edad:     {estudiante['edad']} años")
    print(f"Carrera:  {estudiante['carrera']}")
    print(f"Promedio: {estudiante['promedio']:.2f}")
    print("================================")


if __name__ == "__main__":
    main()

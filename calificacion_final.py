"""Calcula la calificación final: parciales 40 %, proyecto 30 % y examen 30 %."""

PESO_PARCIALES = 0.40
PESO_PROYECTO = 0.30
PESO_EXAMEN = 0.30


def main():
    parciales = float(input("Calificación de parciales: "))
    proyecto = float(input("Calificación del proyecto: "))
    examen = float(input("Calificación del examen final: "))

    if 0 <= parciales <= 100 and 0 <= proyecto <= 100 and 0 <= examen <= 100:
        final = (parciales * PESO_PARCIALES + proyecto * PESO_PROYECTO
                 + examen * PESO_EXAMEN)
        print(f"La calificación final es: {final:.2f}")
    else:
        print("Error: las calificaciones deben estar entre 0 y 100.")


if __name__ == "__main__":
    try:
        main()
    except ValueError:
        print("Error: escribe solo números.")

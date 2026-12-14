"""Convierte una calificación numérica en una letra."""


def main():
    nota = float(input("Calificación (0 a 100): "))

    if nota < 0 or nota > 100:
        print("Calificación no válida.")
        return

    if nota >= 90:
        letra = "A"
    elif nota >= 80:
        letra = "B"
    elif nota >= 70:
        letra = "C"
    elif nota >= 60:
        letra = "D"
    else:
        letra = "F"

    print(f"La letra correspondiente es: {letra}")


if __name__ == "__main__":
    try:
        main()
    except ValueError:
        print("Error: escribe solo números.")

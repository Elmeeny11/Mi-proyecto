"""Determina si una persona puede votar según su edad."""

EDAD_MINIMA = 18
EDAD_MAXIMA = 120


def main():
    edad = int(input("Escribe tu edad: "))

    if edad < 0 or edad > EDAD_MAXIMA:
        print("Edad no válida.")
    elif edad >= EDAD_MINIMA:
        print(f"Con {edad} años puedes votar.")
    else:
        print(f"Con {edad} años todavía no puedes votar.")


if __name__ == "__main__":
    try:
        main()
    except ValueError:
        print("Error: escribe solo números.")

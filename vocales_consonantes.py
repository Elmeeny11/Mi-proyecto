"""Indica si cada letra es vocal o consonante."""

VOCALES = "aeiouáéíóúü"

def main():
    print("Escribe letras. Para terminar, escribe un espacio y presiona Enter.")
    letra = input("Letra: ")

    while letra != " ":
        if len(letra) != 1 or not letra.isalpha():
            print("Error: escribe una sola letra.")
        elif letra.lower() in VOCALES:
            print(f"'{letra}' es vocal")
        else:
            print(f"'{letra}' es consonante")
        letra = input("Letra: ")

    print("Programa terminado.")


if __name__ == "__main__":
    main()

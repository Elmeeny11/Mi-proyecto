"""Cuenta las letras 'a' de una palabra."""

def main():
    palabra = input("Escribe una palabra: ").strip()
    while palabra == "":
        print("Error: no escribiste nada.")
        palabra = input("Escribe una palabra: ").strip()

    contador = 0
    for letra in palabra:
        if letra.lower() in ("a", "á"):
            contador += 1

    print(f"La letra 'a' aparece {contador} veces en '{palabra}'")


if __name__ == "__main__":
    main()

"""Calcula el área de un rectángulo a partir de su base y su altura."""


def main():
    base = float(input("Base del rectángulo: "))
    altura = float(input("Altura del rectángulo: "))

    area = base * altura

    print(f"El área del rectángulo es: {area:.2f}")


if __name__ == "__main__":
    main()
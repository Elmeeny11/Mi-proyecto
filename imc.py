"""Calcula el Índice de Masa Corporal (IMC) de una persona."""


def main():
    peso = float(input("Peso en kilogramos: "))
    altura = float(input("Altura en metros (ejemplo 1.75): "))

    imc = peso / (altura * altura)

    print(f"Tu IMC es: {imc:.2f}")


if __name__ == "__main__":
    main()

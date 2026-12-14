"""Calcula el precio final de un producto según su descuento."""


def main():
    precio = float(input("Precio original: "))

    if precio < 0:
        print("El precio no puede ser negativo.")
        return

    if precio <= 100:
        descuento = 0
    elif precio <= 200:
        descuento = 0.10
    elif precio <= 500:
        descuento = 0.20
    else:
        descuento = 0.25

    precio_final = precio * (1 - descuento)

    print(f"Descuento aplicado: {descuento:.0%}")
    print(f"Precio final: ${precio_final:,.2f}")


if __name__ == "__main__":
    try:
        main()
    except ValueError:
        print("Error: escribe solo números.")

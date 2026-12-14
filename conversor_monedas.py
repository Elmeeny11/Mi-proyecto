"""Convierte pesos mexicanos a otras monedas."""

# Unidades de cada moneda por 1 peso mexicano (referencia: 14/12/2026 UTC)
TASA_USD = 0.05033
TASA_EUR = 0.04666
TASA_THB = 1.7153
TASA_JPY = 8.1249
TASA_KRW = 66.485
TASA_AUD = 0.07727
TASA_PEN = 0.1754
TASA_CAD = 0.07238
TASA_VES = 47.291
TASA_ARS = 82.224


def main():
    pesos = float(input("Cantidad en pesos mexicanos: "))

    if pesos < 0:
        print("La cantidad no puede ser negativa.")
        return

    print("1. Dólar (USD)          6. Dólar australiano (AUD)")
    print("2. Euro (EUR)           7. Sol (PEN)")
    print("3. Baht (THB)           8. Dólar canadiense (CAD)")
    print("4. Yen (JPY)            9. Bolívar (VES)")
    print("5. Won (KRW)            10. Peso argentino (ARS)")
    opcion = int(input("Elige una opción (1 a 10): "))

    match opcion:
        case 1:
            tasa, moneda = TASA_USD, "USD"
        case 2:
            tasa, moneda = TASA_EUR, "EUR"
        case 3:
            tasa, moneda = TASA_THB, "THB"
        case 4:
            tasa, moneda = TASA_JPY, "JPY"
        case 5:
            tasa, moneda = TASA_KRW, "KRW"
        case 6:
            tasa, moneda = TASA_AUD, "AUD"
        case 7:
            tasa, moneda = TASA_PEN, "PEN"
        case 8:
            tasa, moneda = TASA_CAD, "CAD"
        case 9:
            tasa, moneda = TASA_VES, "VES"
        case 10:
            tasa, moneda = TASA_ARS, "ARS"
        case _:
            print("Opción no válida.")
            return

    print(f"${pesos:,.2f} MXN equivalen a {pesos * tasa:,.2f} {moneda}")


if __name__ == "__main__":
    try:
        main()
    except ValueError:
        print("Error: escribe solo números.")

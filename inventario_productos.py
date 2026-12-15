"""Analiza un inventario guardado en un diccionario de diccionarios."""

STOCK_BAJO = 5

INVENTARIO = {
    "P001": {"nombre": "Teclado", "precio": 250.00, "stock": 10},
    "P002": {"nombre": "Mouse", "precio": 150.00, "stock": 3},
    "P003": {"nombre": "Monitor", "precio": 2800.00, "stock": 5},
    "P004": {"nombre": "Memoria USB", "precio": 120.00, "stock": 25},
    "P005": {"nombre": "Audífonos", "precio": 399.00, "stock": 2},
}


def valor_total(inventario):
    """Suma precio por stock de todos los productos."""
    total = 0
    for producto in inventario.values():
        total += producto["precio"] * producto["stock"]
    return total


def main():
    print("===== INVENTARIO =====")
    for codigo, producto in INVENTARIO.items():
        print(f"{codigo} | {producto['nombre']:<12} | "
              f"${producto['precio']:>9,.2f} | stock: {producto['stock']}")

    caro = max(INVENTARIO.values(), key=lambda p: p["precio"])
    barato = min(INVENTARIO.values(), key=lambda p: p["precio"])

    print(f"\nValor total: ${valor_total(INVENTARIO):,.2f}")
    print(f"Más caro: {caro['nombre']} (${caro['precio']:,.2f})")
    print(f"Más barato: {barato['nombre']} (${barato['precio']:,.2f})")

    print(f"\nStock bajo (menos de {STOCK_BAJO} unidades):")
    for codigo, producto in INVENTARIO.items():
        if producto["stock"] < STOCK_BAJO:
            print(f"- {codigo} {producto['nombre']}: {producto['stock']}")


if __name__ == "__main__":
    main()

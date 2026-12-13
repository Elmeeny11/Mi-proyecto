"""Calcula el salario neto de un empleado con impuestos y deducciones."""

PORCENTAJE_TOTAL = 100


def main():
    salario_bruto = float(input("Salario bruto mensual: "))
    porcentaje_impuestos = float(input("Porcentaje de impuestos: "))
    deducciones = float(input("Deducciones adicionales: "))

    impuesto = salario_bruto * (porcentaje_impuestos / PORCENTAJE_TOTAL)
    salario_neto = salario_bruto - impuesto - deducciones

    print(f"Impuesto: ${impuesto:,.2f}")
    print(f"Salario neto: ${salario_neto:,.2f}")


if __name__ == "__main__":
    main()

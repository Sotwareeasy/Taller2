def calcular_descuento(monto):
    if monto > 100000:
        porcentaje = 15
    elif monto > 50000:
        porcentaje = 10
    elif monto > 20000:
        porcentaje = 5
    else:
        porcentaje = 0
    
    descuento = monto * (porcentaje / 100)
    total = monto - descuento
    return porcentaje, descuento, total


def main():
    print("=" * 42)
    print("     CALCULADORA DE DESCUENTO EN COMPRAS")
    print("=" * 42)
    print("  > $100,000  →  15% de descuento")
    print("  > $50,000   →  10% de descuento")
    print("  > $20,000   →   5% de descuento")
    print("  < $20,000   →  Sin descuento")
    print("=" * 42)

    while True:
        try:
            monto = float(input("\nIngresa el monto de la compra: $"))
            if monto < 0:
                print("El monto no puede ser negativo. Intenta de nuevo.")
            else:
                break
        except ValueError:
            print("Valor inválido. Ingresa un número válido.")

    porcentaje, descuento, total = calcular_descuento(monto)

    print("\n" + "=" * 42)
    print("              DESGLOSE FINAL")
    print("=" * 42)
    print(f"  Monto original  : ${monto:>12,.2f}")

    if porcentaje > 0:
        print(f"  Descuento ({porcentaje:>2}%) : ${descuento:>12,.2f}")
    else:
        print(f"  Descuento       : Sin descuento")

    print(f"  Ahorro          : ${descuento:>12,.2f}")
    print("-" * 42)
    print(f"  TOTAL A PAGAR   : ${total:>12,.2f}")
    print("=" * 42)


if __name__ == "__main__":
    main()
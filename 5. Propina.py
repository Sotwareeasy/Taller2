import os
os.system("cls")
def calcular_propina():
        print("=" * 40)
        print("   CALCULADORA DE PROPINA - RESTAURANTE")
        print("=" * 40)

    # Solicitar monto total de la cuenta
while True:
        try:
            cuenta = float(input("\nIngresa el monto total de la cuenta: $"))
            if cuenta <= 0:
                print("El monto debe ser mayor a cero. Intenta de nuevo.")
            else:
                break
        except ValueError:
            print("Valor inválido. Ingresa un número válido.")

    # Solicitar porcentaje de propina
opciones = {"1": 10, "2": 15, "3": 20}
print("\nSelecciona el porcentaje de propina:")
print("  1) 10%")
print("  2) 15%")
print("  3) 20%")

while True:
        opcion = input("\nElige una opción (1/2/3): ").strip()
        if opcion in opciones:
            porcentaje = opciones[opcion]
            break
        else:
            print("Opción inválida. Elige 1, 2 o 3.")
    # Cálculos
propina = cuenta * (porcentaje / 100)
total = cuenta + propina
    # Mostrar desglose completo
print("\n" + "=" * 40)
print("            DESGLOSE FINAL")
print("=" * 40)
print(f"  Subtotal de la cuenta : ${cuenta:>10.2f}")
print(f"  Propina ({porcentaje:>2}%)          : ${propina:>10.2f}")
print("-" * 40)
print(f"  TOTAL A PAGAR         : ${total:>10.2f}")
print("=" * 40)
print("\n¡Gracias por usar la calculadora de propina!")

if __name__ == "__main__":
    calcular_propina()
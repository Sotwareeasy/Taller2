import os
os.system("cls")
def clasificar_edad(edad):
    if edad < 0:
        return None
    elif edad <= 12:
        return "Niño"
    elif edad <= 17:
        return "Adolescente"
    elif edad <= 64:
        return "Adulto"
    else:
        return "Adulto mayor"


def main():
    print("=" * 38)
    print("   CLASIFICADOR DE ETAPA DE VIDA")
    print("=" * 38)

    while True:
        try:
            edad = int(input("\nIngresa la edad de la persona: "))
            if edad < 0:
                print("La edad no puede ser negativa. Intenta de nuevo.")
            else:
                break
        except ValueError:
            print("Valor inválido. Ingresa un número entero.")

    categoria = clasificar_edad(edad)

    rangos = {
        "Niño":         "0  - 12 años",
        "Adolescente":  "13 - 17 años",
        "Adulto":       "18 - 64 años",
        "Adulto mayor": "65 años en adelante",
    }

    print("\n" + "=" * 38)
    print("           RESULTADO")
    print("=" * 38)
    print(f"  Edad ingresada : {edad} años")
    print(f"  Categoría      : {categoria}")
    print(f"  Rango          : {rangos[categoria]}")
    print("=" * 38)


if __name__ == "__main__":
    main()
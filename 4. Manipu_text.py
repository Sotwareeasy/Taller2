import os
os.system("cls")
frase=str(input('Ingrese la frase a mostrar  '))
print( f"La frase en mayuscula es: \n{frase.upper()}")
print( f"La frase en minuscula es: \n{frase.lower()} ")
print(f"la cantidad de palabras digitadas son: \n{len(frase.split())}")
print(f"La primera palabra es: \n{frase.split()[0]}")
print(f"La ultima palabra es: \n{frase.split()[-1]}")


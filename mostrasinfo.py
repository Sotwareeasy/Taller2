#informacion personal
# crear un programa que solicite y muestre informacion personal formateada  
nombre = input("¿ Cúal es su nombre completo")
edad= input("¿Cúantos años tiene?")
ciudad= input("¿En qué ciudad vives?")
profesion=input("¿ Cual es tu profesion?")

print("\n" + "="*50)# Esta linea de codigo da un salto de linea y ppne 50 iguales
print("INFORMACION PERSONAL")
print("="*50)
print(f"NOMBRE:    {nombre}")
print(f"Edad:       {edad} años ")
print(f"Ciudad:      {ciudad}")
print(f"Profesion:   {profesion}")
print(f"="*50)

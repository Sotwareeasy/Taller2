peso=float(input('Indiqueme el peso en kilogramos: '))
altura=float(input('Indique la altura:  '))
imc=(peso/(altura**2))
print(f'el imc de la persona es {imc:.2f}')# el :.2f indica que imprime el valor con dos decimales
if imc<18.5:
    print('peso bajo')
elif imc>=18.5 and imc<25:
    print('peso normal')
elif imc>=25 and imc<30:
    print('sobrepeso')
else:
    print('obesidad')
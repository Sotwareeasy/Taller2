print("Bienvenido al programa para convertir minutos a horas y minutos  ")
import os #comando para limpiar la terminal
os.system('cls') #comando para limpiar la terminal
minutos=float(input("escriba los minutos a convertir:  "))
horas=minutos//60
minutos_restant=minutos%60
print(f'Los minutos ingresados son {horas}h: y {minutos_restant} min')
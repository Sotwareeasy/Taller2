nombre_producto=str(input("ingrese el nombre del producto: "))
precio_unitario= int(input("ingrese el numero de valor unitario del producto: "))
cantidad_compra= int(input("Ingrese la cantidad de la compra: "))

subtotal= (precio_unitario * cantidad_compra)
iva= subtotal*0.19
total = subtotal+iva

print(f"subtotal: {subtotal:.2f}")
print(f"iva: {iva:.2f}")
print(f"total: {total:.2f}")
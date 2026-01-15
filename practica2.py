'''
    Practica2.py
    Crear un programa que tenga un menu con las siguientes opciones:
    1. Suma
    2. Resta
    3. Multiplicación
    4. División
    5. Salir
    Cada opción debe ser una función diferente

'''
respuesta = 0

print("Operaciones con dos variables")
print("1.- Suma")
print("2.- Resta")
print("3.- Multiplicación")
print("4.- División")
print("5.- Salilr")

opcion=int(input("Ingresa tu opción "))
if opcion == 1:
    a=int(input("Ingresa el primer número: "))
    b=int(input("Ingresa el segundo número: "))
    respuesta=a+b
    print("El resultado de la suma de {} y {} es {}".format(a, b, respuesta))
elif opcion == 2:
    a=int(input("Ingresa el primer número: "))
    b=int(input("Ingresa el segundo número: "))
    respuesta=a-b
    print("El resultado de la resta de {} y {} es {}".format(a, b, respuesta))
elif opcion == 3:
    a=int(input("Ingresa el primer número: "))
    b=int(input("Ingresa el segundo número: "))
    respuesta=a*b
    print("El resultado de la multiplicación de {} y {} es {}".format(a, b, respuesta))
elif opcion == 4:
    a=int(input("Ingresa el primer número: "))
    b=int(input("Ingresa el segundo número: "))
    respuesta=a/b
    print("El resultado de la división de {} y {} es {}".format(a, b, respuesta))
elif opcion == 5:
    print("saliendo")
else:
    print("error")

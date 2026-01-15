'''
Pedir al usuario que ingrese 20 números repetidos y sin repetir
los almacene en una lista y luego muestre la lista ordenada de menor a mayor,
también nos diga cuantos son repetidos y cuantas veces se repitieron
separarlos entre pares e impares
'''
lista = []
repetidos=[]
norepetidos[]
pares=[]
impares=[]

for i in range(1,21):
    num=int(input("Ingresa un número: "))
    lista.append(num)

lista.sort()
for n in lista:
    if lista.count(n) > 1:
        if n not in repetidos:
            repetidos.append(n)
    else:
        no_repetidos.append(n)

for n in lista:
    if n % 2 == 0:
        pares.append(n)
    else:
        impares.append(n)

print("Lista ordenada de menor a mayor:")
print(lista)

print("Números repetidos:")
for r in repetidos:
    print("El número", r, "se repite", lista.count(r), "veces")

print("Cantidad de números repetidos:", len(repetidos))

print("Números que no se repiten:")
print(no_repetidos)

print("Números pares:")
print(pares)

print("Números impares:")
print(impares)

print(lista)

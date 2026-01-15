'''
Practica 3
Imprimir la tabla de multiplicar del x utilizando un ciclo for
'''

x=int(input("Dame un número: "))
for i in range(1, 11):
    resultado = i * x
    print("{} x {} = {}".format(x, i, resultado))
''' Operación de Multiplicación de a x b utilizando sumas
    a = 3
    b = 4
    Salida: 3+3+3+3=12
'''

a = 3
b = 4
x = 0
respuesta = 0
salida = ""

while x < b:
    x += 1
    respuesta = respuesta + a
    salida = salida + str(a)
    if x < b:
        salida = salida + "+"

salida = salida + "=" + str(respuesta)
print(salida)


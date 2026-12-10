# Creo una lista con los números del 1 al 10
numeros = [1,2,3,4,5,6,7,8,9,10]
# Creo una lista con los cuadrados de los números del 1 al 10
cuadrados = [x**2 for x in numeros]
# Creo una lista con los números pares del 1 al 10
pares = [x for x in numeros if x % 2 == 0]
# Creo una lista con los números mayores de 5
mayores_5 = [x for x in numeros if x > 5]
# Creo una lista con los números impares
impares = [x for x in numeros if x % 2 != 0]
# Muestro las listas creadas
print("Números:", numeros)
print("Cuadrados:", cuadrados)
print("Pares:", pares)
print("Mayores de 5:", mayores_5)
print("Impares:", impares)
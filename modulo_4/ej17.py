#Creo una lista de temperaturas
temperaturas = [10, 15, 20, 25, 30, 35]

# Creo una función que recorra la lista de temperaturas y convierta cada temperatura de Celsius a Fahrenheit
def convertir(celsius):
    return (celsius * 9/5) + 32

#Uso la funcion map() para aplicar convertir() a todos
lista2 = map(convertir, temperaturas)

# Convierto el resultado de map() a una lista
farenheit2 = list(lista2)

# Muestro la lista de temperaturas en Celsius y Fahrenheit
print("Temperaturas en Celsius:", *temperaturas)
print("Temperaturas en Fahrenheit:", *farenheit2)
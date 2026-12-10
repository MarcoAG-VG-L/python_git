#Creo una tupla con las temperaturas de los últimos 10 días
temperaturas = (23,-1,24,-2,15,-3,23,-4,19,-5,21,-6,22,-7,25,-8)


temperaturas_altas = []
temperaturas_maximas = []
temperaturas_minimas = []
temperaturas_altas = [t for t in temperaturas if t > 20]


# Añado a una lista las temperaturas que sean mayores a 20 grados
index = 0
for temperatura in temperaturas:
    if index % 2 == 0:
        temperaturas_maximas.append(temperatura)
    else:
        temperaturas_minimas.append(temperatura)
    index+=1

# Calculo la temperatura media de los días con temperatura superior a 20 grados
temperatura_media_maximas = sum(temperatura for temperatura in temperaturas_maximas) / len(temperaturas_maximas)
temperatura_media_minimas = sum(temperatura for temperatura in temperaturas_minimas) / len(temperaturas_minimas)

#Ordeno la lista de temperaturas mayores a 20 grados
temperaturas_ordenadas = sorted(temperaturas_altas)

# Muestro las temperaturas originales, la temperatura media y las temperaturas mayores a 20 grados ordenadas
print("-"*80)
print(f"Las temperaturas originales son: {temperaturas}")
print("-"*80)
print(f"Las temperaturas mayores a 20 grados ordenadas son: {temperaturas_ordenadas}")
print("-"*80)
print(f"La temperatura media de los días con temperatura superior a 20 grados es: {temperatura_media_maximas}")
print("-"*80)
print(f"La temperatura media de los días con temperatura inferior a 20 grados es: {temperatura_media_minimas}")
print("-"*80)
# Creo el diccionario 
compras_trimestre = {"Enero": 1000, "Febrero":3000, "Marzo":5000}
suma = 0

# Recorro el diccionario y sumo las compras
for cantidad in compras_trimestre.values():
    suma += cantidad

#Calculo la media
media_compras = suma/len(compras_trimestre)

# Muestro el resultado por pantalla
print(f"La media de compras es: {media_compras}")

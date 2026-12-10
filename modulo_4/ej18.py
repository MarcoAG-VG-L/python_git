#Permito asignar etiquetas a los articulos, para evitar duplicados utilizamos conjuntos set
etiquetas1 = {"Python", "HTML", "CSS", "JavaScript"}
etiquetas2 = {"Python", "PHP", "JavaScript", "SQL"}

#Muestro las etiquetas sin repetir utilizando conjuntos
etiquetas_sin_repetir = etiquetas1.union(etiquetas2)
print(*etiquetas_sin_repetir)

#Muestro las etiquetas del primer conjunto pero no en el segundo conjunto, utilizando la diferencia de conjuntos
etiquetas_diferencia = etiquetas1.difference(etiquetas2)
print(*etiquetas_diferencia)

#Añado una nueva etiqueta DJango al primer conjunto utilizando el método add()
etiquetas1.add("Django")
print(*etiquetas1)

#Elimino la etiqueta CSS del primer conjunto utilizando el método remove()
etiquetas1.remove("CSS")

#Muestro el contenido de ambos conjuntos
print("Conjunto 1:", *etiquetas1)
print("Conjunto 2:", *etiquetas2)

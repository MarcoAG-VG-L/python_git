# Creo la lista de calificaciones
calificaciones = [1,4,3,2,5]

# Muestro las calificaciones
for nota in calificaciones:
    print(nota)

# Calculo la suma y la media de las calificaciones
suma = sum(calificaciones)
media = suma / len(calificaciones)

# Muestro la media, la nota mas alta y la nota mas baja
print(f"La media es: {media}")
print(f"La nota mas alta es: {max(calificaciones)}")
print(f"La nota mas baja es: {min(calificaciones)}")

# Añado una nueva nota
nueva_nota = int(input("Ingrese una nueva nota: "))
calificaciones.append(nueva_nota)

# Ordeno la ista de calificaciones y la muestro
calificaciones_ordenadas = sorted(calificaciones)
print(f"Las calificaciones ordenadas son: {calificaciones_ordenadas}")
# Creo una lista de nombres
usuarios = ["John", "Rosa", "Annabelle", "Miles", "Carlos", "John"]
print("\nLista de usuarios:", *usuarios)

# Compruebo cuántas veces aparece el nombre "John" en la lista
veces_john = usuarios.count("John")
print("\nJohn aparece", veces_john, "veces")

# Obtengo la posicion de Miles en la lista
posicion_miles = usuarios.index("Miles")
print("\nPosición de Miles ", posicion_miles)

# Compruebo si Carlos esta en la lista
if "Carlos" in usuarios:
    print("\nCarlos está en la lista")
else:
    print("\nCarlos no está en la lista")

# Invierto la lista de usuarios
usuarios.reverse()

# Muestro la lista de usuarios invertida
print("\nLista invertida:", *usuarios)
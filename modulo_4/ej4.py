# Solicito al usuario su nombre y edad
nombre = str(input("Introduce tu nombre: "))
edad = str(input("Introduce tu edad: "))

# Creo el diccionario de usuarios
usuarios = [{"nombre":"Antonio","edad":"24"},{"nombre":"Alba","edad":"48"},{"nombre":"Alonso","edad":"19"}]

# Añado el usuario al diccionario
nuevo_usuario={}
nuevo_usuario["nombre"] = nombre
nuevo_usuario["edad"] = edad

usuarios.append(nuevo_usuario)

print(usuarios)

# Creo el archivo usuarios.txt y introduzco a los usuarios
archivo = open("usuarios.txt", "w", encoding="utf-8")

for usuario in usuarios:
    archivo.write(f"{usuario["nombre"]} - {usuario["edad"]} años\n")


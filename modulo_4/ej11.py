# Creo un diccionario con los datos de tres usuarios
usuarios = {
    "Usuario_1": {
        "Nombre": "Marco",
        "Correo": "marco@example.com",
        "Edad": 22
    },
    "Usuario_2": {
        "Nombre": "Alba",
        "Correo": "alba@example.com",
        "Edad": 30
    },
    "Usuario_3": {
        "Nombre": "Alonso",
        "Correo": "alonso@example.com",
        "Edad": 19
    }
}

#Recorro el diccionario y guardo la información de cada usuario en el fichero usuarios.txt
with open("modulo_4/usuarios.txt", "w") as archivo:
    print("\nInformación de usuarios guardada en el archivo usuarios.txt\n")
    for usuario, datos in usuarios.items():
        archivo.write(f"Usuario: {usuario} | Nombre: {datos['Nombre']} | Correo: {datos['Correo']} | Edad: {datos['Edad']}")
        archivo.write("\n")

# Muestro la informacion almacenada
with open("modulo_4/usuarios.txt", "r") as archivo:
    print(archivo.read())
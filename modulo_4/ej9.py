# Creo un diccionario de estudiantes
estudiantes = {
    "alumno1": {
        "nombre": "Marco",
        "apellido": "González",
        "edad": 22,
        "nota final": 10
    },
    "alumno2": {
        "nombre": "Alba",
        "apellido": "Lopez",
        "edad": 30,
        "nota final": 9
    },
    "alumno3": {
        "nombre": "Alonso",
        "apellido": "Contreras",
        "edad": 19,
        "nota final": 8
    },
    "alumno4": {
        "nombre": "Antonio",
        "apellido": "Hernandez",
        "edad": 20,
        "nota final": 7
    },
}
# Muestro el diccionario de estudiantes
for alumno, datos in estudiantes.items():
    print("-"*30)
    print(f"Alumno: {alumno}")
    print(f"Nombre: {datos['nombre']}")
    print(f"Apellido: {datos['apellido']}")
    print(f"Edad: {datos['edad']}")
    print(f"Nota final: {datos['nota final']}")

# Agrego un nuevo alumno al diccionario
alumno_nuevo = input("Ingrese el nombre del nuevo alumno: ")
apellido_nuevo = input("Ingrese el apellido del nuevo alumno: ")
edad_nueva = int(input("Ingrese la edad del nuevo alumno: "))
nota_final_nueva = int(input("Ingrese la nota final del nuevo alumno: "))
estudiantes[alumno_nuevo] = {
    "nombre": alumno_nuevo,
    "apellido": apellido_nuevo,
    "edad": edad_nueva,
    "nota final": nota_final_nueva
}

# Modifico la nota final de un alumno existente
alumno_nota_modificada = input("Ingrese el nombre del alumno cuya nota desea modificar: ")
nota_modificada = int(input("Ingrese la nueva nota final del alumno: "))
for clave, datos in estudiantes.items():
    if datos["nombre"] == alumno_nota_modificada:
        estudiantes[clave]["nota final"] = nota_modificada

#Elimino un alumno del diccionario
estudiante_eliminado = input("Ingrese el nombre del alumno que desea eliminar: ")
for clave, datos in estudiantes.items():
    if datos["nombre"] == estudiante_eliminado:
        del estudiantes[clave]
        break

# Muestro el diccionario actualizado
print("Diccionario actualizado")
for alumno, datos in estudiantes.items():
    print("-"*30)
    print(f"Alumno: {alumno}")
    print(f"Nombre: {datos['nombre']}")
    print(f"Apellido: {datos['apellido']}")
    print(f"Edad: {datos['edad']}")
    print(f"Nota final: {datos['nota final']}")
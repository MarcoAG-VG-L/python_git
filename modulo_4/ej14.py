# Agregar un elemento a la cola
def queue(cola:list, elemento:int):
    cola.append(elemento)

# Elimina y devuelve el primer elemento de la cola
def dequeue(cola:list):
    if len(cola) > 0:
        return cola.pop(0)
    else:
        return None

#Mostrar la cola
def mostrar_cola(cola:list):
    print(*cola, sep=", ")

#Crea la lista muestra el contenido
cola: list = []
# Añade tres elementos con queue
queue(cola, 1)
queue(cola, 2)
queue(cola, 3)
mostrar_cola(cola)
# Extrae un elemento con dequeue y muestra el contenido de la cola
elemento = dequeue(cola)
print(f"Elemento extraído: {elemento}")
mostrar_cola(cola)
# Añade dos elementos más con queue y muestra el contenido de la cola
queue(cola, 4)
queue(cola, 5)
mostrar_cola(cola)
# Extrae todos los elementos de la cola y muestra el contenido de la cola hasta dejarla vacía
while len(cola) > 0:
    elemento = dequeue(cola)
    print(f"Elemento extraído: {elemento}\n")

# Muestra un mensaje indicando que la cola está vacía
if len(cola) == 0:
    print("La cola está vacía.")
mostrar_cola(cola)

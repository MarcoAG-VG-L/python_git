# Creo una pila
pila = []

# Añado 3 números
def push(x):
    pila.append(x)

push(1)
push(2)
push(3)

# Elimino el último
def pop():
    pila.pop()

pop()

# Muestro los elementos pila
for i in pila:
    print(i)
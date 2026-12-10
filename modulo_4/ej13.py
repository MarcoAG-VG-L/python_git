def apilar(pila:list, elemento:int):
    pila.append(elemento)

def desapilar(pila:list):
    return pila.pop()

def mostrar_pila(pila:list):
    print(f"Pila actual: {pila}")

def main():
    pila: list = []
    apilar(pila, 1)
    ultimo_elemento = desapilar(pila)
    if ultimo_elemento is not None:
        print(f"Último elemento de la pila: {ultimo_elemento}")
    mostrar_pila(pila)

    pila: list = []
    apilar(pila, 1)
    apilar(pila, 2)
    apilar(pila, 3)
    mostrar_pila(pila)

    ultimo_elemento = desapilar(pila)
    print(f"Último elemento de la pila: {ultimo_elemento}")

    apilar(pila, 4)
    apilar(pila, 5)

    while pila:
        ultimo_elemento = desapilar(pila)
        print(f"Último elemento de la pila: {ultimo_elemento}")

if __name__ == "__main__":
    main()
# Creo la lista
l_nums = [1, 2, 3, 4, 5]
print(l_nums)

# Pido al usuario un número para eliminar de la lista
try:
    num_del = int(input("Introduzca un número para eliminar de la lista: "))
    l_nums.remove(num_del)
    print(l_nums)
except ValueError:
    print("El número no está en la lista")
    print(l_nums)

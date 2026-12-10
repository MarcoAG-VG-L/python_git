# Lista de números
l_nums = [1, 2, 3, 4, 5]

# Eliminar el segundo número y volver a añadirlo al final
num_quitado = l_nums.pop(1)
l_nums.append(num_quitado)

# Mostrar el número eliminado y la lista
print("Lista:", l_nums)
print("Número eliminado:", num_quitado)

# Mostrar el 3º entre 5º número
print("3º al 5º:", l_nums[2:4])

# Insertar el número 10 a la penúltima posición
l_nums.insert(-1, 10)
print("Lista:", l_nums)

# Eliminar todos los elementos de la lista
l_nums.clear()
print("Lista:", l_nums)

# Eliminar la lista
del(l_nums)

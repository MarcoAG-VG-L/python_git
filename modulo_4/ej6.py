# Creo una lista de números
l_nums = [4, 7, 1, 9, 2]
print("La lista original es:", *l_nums, sep=" ")

# Muestro la lista ordenada
l_nums.sort()
print("La lista ordenada es:", *l_nums, sep=" ")

# Muestro el maximo y mínimo de la lista
max_num = max(l_nums)
print("El número máximo es:", max_num)
min_num = min(l_nums)
print("El número mínimo es:", min_num)
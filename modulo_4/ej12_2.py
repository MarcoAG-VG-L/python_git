#Abro el fecha.csv y leo su contenido
with open("modulo_4/fechas.csv", "r", encoding="utf-8") as archivo:
    contenido = archivo.read()
    print("Contenido del archivo fechas.csv:\n")
    print(contenido)

#Separo las palabras con split()
palabras = contenido.split(",")

#Almaceno las palabras en una lista y muestro el número total de palabras
lista_palabras = list(palabras)
print(f"\nNúmero total de palabras: {len(lista_palabras)}")

#Muesto las palabras ordenadas alfabéticamente
palabras_ordenadas = sorted(lista_palabras)
print("\nPalabras ordenadas alfabéticamente:")
for palabra in palabras_ordenadas:
    print(palabra)

#Muestro las palabras que tengas mas de 5 letras
palabras_mas_5_letras = [palabra for palabra in palabras_ordenadas if len(palabra) > 5]
print("\nPalabras con más de 5 letras:")
for palabra in palabras_mas_5_letras:
    print(palabra)
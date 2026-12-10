# Importo json
import json

# Abro el archivo user.json y lo leo
with open("user.json", "r") as f:
    usuario = json.load(f)

# Muestro el contenido del archivo
for clave in usuario:
    print(clave, usuario[clave])

# Agrego la ciudad al diccionario
usuario["ciudad"] = "Madrid"

# Creo un nuevo archivo user.json y escribo el diccionario actualizado
with open("user.json", "w") as f:
    json.dump(usuario, f, indent=2)
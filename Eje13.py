#Eje13_DEMBR

import pyfiglet

titulo = pyfiglet.figlet_format("Dulce Bustamante")
print(titulo)

while True:
    frase = input("Introduce algo: ")
    if frase == "salir":
        break
    print(frase)
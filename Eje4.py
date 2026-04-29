#Eje4_DEMBR

import pyfiglet

titulo = pyfiglet.figlet_format("Dulce Bustamante")
print(titulo)

n = int(input("Introduce un número entero positivo: "))
for i in range(n, -1, -1):
    print(i, end=', ')
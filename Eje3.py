#Eje3_DEMBR

import pyfiglet

titulo = pyfiglet.figlet_format("Dulce Bustamante")
print(titulo)

n = int(input("Introduce un número entero positivo: "))
for i in range(1, n+1, 2):
    print(i, end=', ')
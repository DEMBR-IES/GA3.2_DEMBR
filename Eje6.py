#Eje6_DEMBR

import pyfiglet

titulo = pyfiglet.figlet_format("Dulce Bustamante")
print(titulo)

n = int(input("Introduce la altura del triángulo (entero positivo): "))
for i in range(n):
   print("*"*(i+1))
#Eje10_DEMBR

import pyfiglet

titulo = pyfiglet.figlet_format("DulceBustamante")
print(titulo)

n = int(input("Introduce un número entero positivo mayor que 2: "))
for i in range(2, n):
    if n % i == 0:
        break
if (i + 1)  == n:
    print(str(n) + ' es primo')
else:
    print(str(n) + ' no es primo')
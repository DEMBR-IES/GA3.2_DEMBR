#Eje7_DEMBR

import pyfiglet

titulo = pyfiglet.figlet_format("Dulce Bustamante")
print(titulo)

for i in range(1, 11):
    for j in range(1, 11):
        print(i*j, end='\t')
    print('')
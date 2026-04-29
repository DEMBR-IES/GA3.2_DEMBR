#Eje2_DEMBR

import pyfiglet

titulo = pyfiglet.figlet_format("Dulce Bustamante")
print(titulo)

age = int(input("¿Cuántos años tienes? "))
for i in range(age):
    print('Has cumplido ' + str(i+1) + ' años')
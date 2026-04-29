#Eje9_DEMBR

import pyfiglet

titulo = pyfiglet.figlet_format("Dulce Bustamante")
print(titulo)

key = 'contraseña'
password =''
while password != key:
    password = input("Introduce la contraseña: ")
print('Contraseña correcta')
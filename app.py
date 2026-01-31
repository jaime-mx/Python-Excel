import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Lectura del archivo CSV de clientes
ruta_clientes = './raw/clientes.csv'
clientes = pd.read_csv(ruta_clientes)
# Interacción con el cliente
action = input("Ver la base de datos (ver) o agregar nuevo cliente (nuevo)?: ")

# Cliente escoge ver base de datos
if action == 'ver':
    print('\n'+'Base de datos de clientes'+'\n'+'....................')
    print(clientes)
# Cliente escoge agregar nuevo usario
elif action == 'nuevo':
    print('\n'+'Agregar nuevo cliente'+'\n'+'....................')
    print('Por favor responde las siguientes preguntas:')
    # Recolección de datos del nuevo cliente
    nombre = input("Nombre: ")
    apellido = input("Apellido: ")
    edad = input("Edad: ")
    sexo = input("Sexo: (Masculino/Femenino): ")
    print(f'Hola {nombre} {apellido}, de {edad} años y sexo {sexo}, bienvenido a nuestra base de datos de clientes.')
    #Agregar nuevo cliente al DataFrame
    nuevo_cliente = [nombre, apellido, edad, sexo]
    
    #Agregar renglon al DataFrame
    n = len(clientes)
    clientes.loc[n] = nuevo_cliente
    
    #Sobre escribir el archivo CSV con el nuevo cliente
    clientes.to_csv(ruta_clientes, index=False)


# Cliente no escoge opción válida
else:
    print("Opción no válida. Por favor, elige 'ver' o 'nuevo'.")

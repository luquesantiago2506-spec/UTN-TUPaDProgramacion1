
# Trabajo Práctico 1: secuenciales #

# Ejercicio 1 #

print("¡Hola, Mundo!")

# Ejercicio 2 #

nombre = input("¿Cómo te llamas?: ")
print(f"¡Hola, {nombre}!")

# Ejercicio 3 #

nombre = input("Ingresa tu nombre: ")
apellido = input("Ingresa tu apellido: ")
edad = int(input("Inserte su edad: "))
localidad = input("Inserte su localidad: ")

print(f"Soy {nombre} {apellido}, tengo {edad} años y vivo en {localidad}")

# Ejercicio 4 #

import math

radio = float(input("Ingrese el radio de su círculo: "))
area = math.pi * (radio ** 2)
perimetro = 2 * math.pi * radio

print(f"El área de su círiculo es: {area}")
print(f"El perimetro de su círculo es: {perimetro}")

# Ejercicio 5 #

segundos = int(input("Ingrese un valor de segundos: "))
hora = segundos/3600

print(f"Tu conversión es de: {hora}")

# Ejercicio 6 #

numero = int(input("Ingrese un número para conocer su tabla: "))
for i in range(1, 11):
     resultado = numero * i

print(f"{numero} * {i} = {resultado}")

# Ejercicio 7 #

# IMC (Ïndice de Masa Corporal) #

peso = int(input("Ingree su peso: "))
altura = float(input("Ingrese su altura: "))
resultado = peso / altura ** 2

print(f"Su índice de masa corporal (o IMC) es de: {resultado}")

# Ejercicio 8 # 

# De Celsius a Fahrenheit #

numero = float(input("Ingrese un número para la conversión en Fahrenheit: "))
resultado = (numero * 9/5) + 32

print(f"{numero} °C es {resultado} °Fahrenheit.")

# Ejercicio 10 #

# Ingresando 3 números disitintos para calcular su promedio #

num1 = float(input("Ingrese un número cualquiera: "))
num2 = float(input("Ingrese un número cualquiera: "))
num3 = float(input("Ingrese un número cualquiera: "))

promedio = (num1 + num2 + num3) / 3

print(f"El promedio de sus números es de: {promedio}")

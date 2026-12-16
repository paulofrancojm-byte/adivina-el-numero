# adivina-el-numero
Juego básico desarrollado en Python que permite al usuario adivinar un número generado aleatoriamente.

# Mensaje de bienvenida
print("Bienvenido al juego Adivina el numero")
print("Debes adivinar un numero del 1 al 10")

# Generar el numero secreto
numero_secreto = random.randint(1, 10)

# Solicitar el primer numero
numero = int(input("Ingresa un numero: "))

# Repetir hasta adivinar el numero
while numero != numero_secreto:

    if numero < numero_secreto:
        print("El numero secreto es mayor")

    else:
        print("El numero secreto es menor")

    numero = int(input("Ingresa otro numero: "))

# Mensaje final
print("Felicitaciones, adivinaste el numero")

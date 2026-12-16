import random

# Mensaje de bienvenida
print("==============================")
print("      ADIVINA EL NUMERO")
print("==============================")
print("Debes adivinar un numero del 1 al 10")

# Generar el numero secreto e inicializar variables
numero_secreto = random.randint(1, 10)
numero = 0
intentos = 0

# Repetir hasta adivinar el numero
while numero != numero_secreto:
    dato = input("Ingresa un numero: ")

    # Comprobar que el dato contenga uno o dos digitos
    if dato.isdecimal() and len(dato) <= 2:
        numero = int(dato)

        # Validar el rango permitido
        if numero < 1 or numero > 10:
            print("Ingresa un numero del 1 al 10")

        else:
            # Contar solamente los intentos validos
            intentos = intentos + 1

            # Dar una pista si no se ha acertado
            if numero < numero_secreto:
                print("El numero secreto es mayor")

            elif numero > numero_secreto:
                print("El numero secreto es menor")

    else:
        print("Error: ingresa un numero entero de uno o dos digitos")

# Mostrar el resultado final
print("==============================")
print("Felicitaciones, adivinaste el numero")
print("Numero secreto:", numero_secreto)
print("Total de intentos:", intentos)
print("==============================")
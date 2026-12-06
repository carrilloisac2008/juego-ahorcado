import random

palabras = ["CASA", "PERRO", "PYTHON", "ESCUELA", "AMIGO"]
palabra = random.choice(palabras)
letras = []
intentos = 6

print("¡BIENVENIDO AL JUEGO DEL AHORCADO!")

while intentos > 0:
    progreso = ""

    for letra in palabra:
        if letra in letras:
            progreso += letra + " "
        else:
            progreso += "_ "

    print("\nPalabra:", progreso)
    print("Intentos restantes:", intentos)

    if all(letra in letras for letra in palabra):
        print("¡FELICIDADES! GANASTE")
        break

    respuesta = input("Escribe una letra: ").upper()

    if len(respuesta) != 1 or not respuesta.isalpha():
        print("Escribe solamente una letra.")
        continue

    if respuesta in letras:
        print("Ya escribiste esa letra.")
        continue

    letras.append(respuesta)

    if respuesta not in palabra:
        intentos -= 1
        print("¡Letra incorrecta!")

if intentos == 0:
    print("PERDISTE. La palabra era:", palabra)

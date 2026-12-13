# Libreria para mezclar las palabras aleatoriamente
import random

# Lista de palabras
palabras = ["PYTHON", "TOMATE", "PROGRAMACION", "APRENDIZAJE", "AUTONOMO"]

# Tupla con las reglas del juego
reglas = (
    "1. Solo puedes ingresar letras, no números.",
    "2. Cada letra incorrecta te quita un intento.",
    "3. Si repites una letra, no pierdes intentos."
)


# Funcion para mostrar las reglas
def mostrar_reglas():
    print("     JUEGO DEL AHORCADO   ")
    print()
    print("REGLAS DEL JUEGO:")

    for regla in reglas:
        print(regla)

    print("Tienes 6 intentos por cada palabra.")
    print()


# Funcion que juega UNA palabra
# Devuelve True si el jugador gana y False si pierde
def jugar(palabra):
    letras_usadas = ""
    intentos = 6

    print()
    print("Nueva palabra")

    # El juego sigue si los intentos son mayores a 0
    while intentos > 0:
        mostrar = ""

        # Muestra las letras usadas y oculta las que aun faltan
        for letra in palabra:
            if letra in letras_usadas:
                mostrar = mostrar + letra + " "
            else:
                mostrar = mostrar + "_ "

        print()
        print("Palabra:", mostrar)
        print("Intentos:", intentos)

        # Comprueba si el jugador gano
        if "_" not in mostrar:
            print("¡Has Ganado!")
            return True

        letra = input("Escribe una letra: ").upper()

        contador = 0

        # Cuenta los caracteres que puso el jugador
        for caracter in letra:
            contador = contador + 1

        if contador == 1:

            if letra in "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ":

                if letra in letras_usadas:
                    print("¡Ya utilizaste esa letra!")

                else:
                    letras_usadas = letras_usadas + letra

                    if letra in palabra:
                        print("¡Correcto!")

                    else:
                        intentos = intentos - 1
                        print("¡Incorrecto!")

                        if intentos == 3:
                            print("Te quedan 3 intentos.")

                        if intentos == 2:
                            print("Te quedan 2 intentos.")

                        if intentos == 1:
                            print("Te queda 1 intento, ¡cuidado!")

            else:
                print("Solo puedes ingresar letras, no números.")

        else:
            print("Debes ingresar una sola letra.")

    # Si sale del while sin ganar, es porque se acabaron los intentos
    print()
    print("¡Perdiste esta palabra!")
    print("La palabra era:", palabra)
    return False


# Inicio del programa
mostrar_reglas()

# Mezcla la lista para que las palabras salgan en orden aleatorio
random.shuffle(palabras)

# Juega todas las palabras, una por una
for palabra in palabras:
    resultado = jugar(palabra)

    # Si perdio, el juego termina
    if not resultado:
        break

print()
print("¡FIN DEL JUEGO!")

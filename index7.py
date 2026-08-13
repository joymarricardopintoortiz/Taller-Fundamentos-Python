import random

def crear_tablero():
    tablero = [["~" for columna in range(5)] for fila in range(5)]
    return tablero

def mostrar_tablero(tablero):
    print("1 2 3 4 5")
    for i in range(5):
        print(i + 1, " ".join(tablero[i]))

def configurar_barco():
    fila = random.randint(0, 4)
    columna = random.randint(0, 4)
    return fila, columna

def jugar(tablero, barco):
    intentos = 6
    posiciones_jugadas = []

    print("COMIENZA EL JUEGO")
    print("Tienes 6 intentos para encontrar el barco.")

    while intentos > 0:
        mostrar_tablero(tablero)
        print("Intentos restantes: ", intentos)

        try:
            fila = int(input("Ingresa la fila (1-5): "))
            columna = int(input("Ingresa la columna (1-5): "))

            if fila < 1 or fila > 5 or columna < 1 or columna > 5:
                print("Error: la fila y columna deben estar entre 1 y 5.")
                continue

            fila -= 1
            columna -= 1

            if (fila, columna) in posiciones_jugadas:
                print("Ya seleccionaste esa posición. Intenta otra.")
                continue

            posiciones_jugadas.append((fila, columna))

            if (fila, columna) == barco:
                tablero[fila][columna] = "B"
                mostrar_tablero(tablero)
                print("¡Felicidades! Encontraste el barco.")
                print("¡Ganaste!")
                return

            else:
                tablero[fila][columna] = "X"
                print("¡Agua!")
                intentos -= 1

        except ValueError:
            print("Error: debes ingresar numeros enteros.")

    print("Fin del Juego")
    print("Se terminaron tus 6 intentos.")
    print("¡Perdiste!")
    print("El barco estaba en la fila", barco[0] + 1, "columna", barco[1] + 1)

def main():
    tablero = None
    barco = None

    while True:
        print("BATALLA NAVAL")
        print("1) Configurar tablero")
        print("2) Jugar")
        print("3) Salir")

        try:
            opcion = int(input("Selecciona una opcion: "))

            if opcion == 1:
                tablero = crear_tablero()
                barco = configurar_barco()

                print("Tablero configurado correctamente.")
                mostrar_tablero(tablero)

            elif opcion == 2:
                if tablero is None:
                    print("Primero debes configurar el tablero.")
                else:
                    jugar(tablero, barco)

            elif opcion == 3:
                print("Gracias por jugar. ¡Hasta luego!")
                break

            else:
                print("Error: selecciona una opcion del 1 al 3.")

        except ValueError:
            print("Error: debes ingresar un numero.")

main()
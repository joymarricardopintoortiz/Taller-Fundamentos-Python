dias = ("Lunes", "Martes", "Miercoles", "Jueves", "Viernes",
        "Sabado", "Domingo")

numero = int(input("Ingresa un numero del 1 al 7: "))

if numero >= 1 and numero <= 7:
    print("El dia correspondiente es: ", dias[numero - 1])
else:
    print("Error: el numero debe estar entre 1 y 7.")
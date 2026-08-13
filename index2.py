for i in range(10):
    print(f"Articulo {i + 1}")

    nombre = input("Nombre del articulo: ")
    clave = input("Clave (01 o 02): ")
    precio = float(input("Precio original: "))

    if clave == "01":
        descuento = 0.10
    elif clave == "02":
        descuento = 0.20
    else:
        print("Clave no válida.")
        continue

    precio_descuento = precio - (precio * descuento)

    print("DATOS DEL ARTICULO")
    print("Nombre: ", nombre)
    print("Clave: ", clave)
    print("Precio original: $", precio)
    print("Precio con descuento: $", precio_descuento)
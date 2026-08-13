inventario = {}

def agregar_productos():
    try:
        cantidad = int(input("¿Cuantos productos deseas ingresar? "))

        for i in range(1, cantidad + 1):
            print(f"Producto {i}")

            nombre = input("Nombre del producto: ").strip()
            precio = float(input("Precio del producto: "))
            categoria = input("Categoria del producto: ").strip()

            codigo = nombre[:3].upper() + str(i)
            categoria = (categoria,)

            inventario[codigo] = {
                "nombre": nombre,
                "precio": precio,
                "categoria": categoria
            }

            print("Producto agregado correctamente.")
            print("Codigo: ", codigo)

    except ValueError:
        print("Error: debes ingresar valores numericos validos.")

def mostrar_por_categoria():
    if not inventario:
        print("El inventario esta vacio.")
        return

    categorias = set()

    for producto in inventario.values():
        categorias.add(producto["categoria"][0])

    print("Productos por Categoria")

    for categoria in categorias:
        print(f"{categoria}")

        for codigo, producto in inventario.items():
            if producto["categoria"][0] == categoria:
                print(
                    f"Codigo: {codigo} | "
                    f"Producto: {producto['nombre']} | "
                    f"Precio: ${producto['precio']: }"
                )

def producto_mas_caro():
    if not inventario:
        print("El inventario esta vacio.")
        return

    categorias = set()

    for producto in inventario.values():
        categorias.add(producto["categoria"][0])

    print("Producto mas Caro por Categoria")

    for categoria in categorias:
        productos_categoria = []

        for codigo, producto in inventario.items():
            if producto["categoria"][0] == categoria:
                productos_categoria.append((codigo, producto))

        producto_caro = max(
            productos_categoria,
            key=lambda x: x[1]["precio"]
        )

        codigo = producto_caro[0]
        producto = producto_caro[1]

        print(
            f"{categoria}: {producto['nombre']} "
            f"(Codigo: {codigo}) - "
            f"${producto['precio']: }"
        )

def valor_total():
    total = 0

    for producto in inventario.values():
        total += producto["precio"]

    print(f"Valor total del inventario: ${total}")

def promedio_por_categoria():
    if not inventario:
        print("El inventario esta vacio.")
        return

    categorias = set()

    for producto in inventario.values():
        categorias.add(producto["categoria"][0])

    print("Promedio de precios por categoria")

    for categoria in categorias:
        suma = 0
        cantidad = 0

        for producto in inventario.values():
            if producto["categoria"][0] == categoria:
                suma += producto["precio"]
                cantidad += 1

        promedio = suma / cantidad

        print(f"{categoria}: ${promedio}")

def menu():
    while True:
        print("Inventario de Tienda")
        print("1) Agregar productos")
        print("2) Mostrar productos por categoria")
        print("3) Producto mas caro por categoria")
        print("4) Valor total del inventario")
        print("5) Promedio de precios por categoria")
        print("6) Salir")

        try:
            opcion = int(input("Selecciona una opcion: "))

            if opcion == 1:
                agregar_productos()

            elif opcion == 2:
                mostrar_por_categoria()

            elif opcion == 3:
                producto_mas_caro()

            elif opcion == 4:
                valor_total()

            elif opcion == 5:
                promedio_por_categoria()

            elif opcion == 6:
                print("Programa finalizado.")
                break

            else:
                print("Error: selecciona una opcion del 1 al 6.")

        except ValueError:
            print("Error: debes ingresar un numero.")

menu()
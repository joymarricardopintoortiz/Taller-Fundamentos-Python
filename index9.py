encuestas = []
servicios = {}


def registrar_encuestas():
    try:
        cantidad = int(input("¿Cuántas encuestas deseas registrar? "))

        if cantidad <= 0:
            print("La cantidad debe ser mayor que 0.")
            return

        for i in range(cantidad):
            print(f"Encuesta {i + 1}")

            nombre = input("Nombre del encuestado: ").strip()

            if nombre == "":
                print("El nombre no puede estar vacío.")
                continue

            edad = int(input("Edad: "))

            if edad <= 0:
                print("La edad debe ser mayor que 0.")
                continue

            servicio = input("Servicio utilizado: ").strip()

            if servicio == "":
                print("El servicio no puede estar vacío.")
                continue

            calificacion = int(input("Calificación del servicio (1 a 5): "))

            if calificacion < 1 or calificacion > 5:
                print("La calificación debe estar entre 1 y 5.")
                continue

            encuesta = (nombre, edad, servicio, calificacion)

            encuestas.append(encuesta)

            if servicio not in servicios:
                servicios[servicio] = []

            servicios[servicio].append(calificacion)

            print("Encuesta registrada correctamente.")

    except ValueError:
        print("Error: debes ingresar valores numéricos válidos.")


def mostrar_encuestas():
    if len(encuestas) == 0:
        print("No hay encuestas registradas.")
        return

    print("Encuestas registradas")

    for encuesta in encuestas:
        print(f"Nombre: {encuesta[0]}")
        print(f"Edad: {encuesta[1]}")
        print(f"Servicio: {encuesta[2]}")
        print(f"Calificación: {encuesta[3]}")
        print("------------------------------")


def promedio_servicios():
    if len(servicios) == 0:
        print("No hay servicios registrados.")
        return {}

    print("Promedio de Satisfaccion")

    promedios = {}

    for servicio, calificaciones in servicios.items():
        promedio = sum(calificaciones) / len(calificaciones)
        promedios[servicio] = promedio
        print(f"{servicio}: {promedio:.2f}")

    return promedios


def mejor_peor_servicio():
    if len(servicios) == 0:
        print("No hay servicios registrados.")
        return

    promedios = {}

    for servicio, calificaciones in servicios.items():
        promedio = sum(calificaciones) / len(calificaciones)
        promedios[servicio] = promedio

    mejor = max(promedios, key=promedios.get)
    peor = min(promedios, key=promedios.get)

    print("Mejor y Peor Servicio")
    print(f"Mejor servicio: {mejor} - {promedios[mejor]:.2f}")
    print(f"Peor servicio: {peor} - {promedios[peor]:.2f}")


def usuarios_unicos():
    if len(encuestas) == 0:
        print("No hay encuestas registradas.")
        return

    usuarios = {}

    for encuesta in encuestas:
        nombre = encuesta[0]
        servicio = encuesta[2]

        if servicio not in usuarios:
            usuarios[servicio] = set()

        usuarios[servicio].add(nombre)

    print("Usuarios unicos por servicios")

    for servicio, nombres in usuarios.items():
        print(f"{servicio}: {len(nombres)} usuarios únicos")


def menu():
    while True:
        print("Encuesta de satisfaccion")
        print("1) Registrar encuestas")
        print("2) Mostrar encuestas")
        print("3) Promedio por servicio")
        print("4) Mejor y peor servicio")
        print("5) Usuarios únicos por servicio")
        print("6) Salir")

        try:
            opcion = int(input("Selecciona una opción: "))

            if opcion == 1:
                registrar_encuestas()

            elif opcion == 2:
                mostrar_encuestas()

            elif opcion == 3:
                promedio_servicios()

            elif opcion == 4:
                mejor_peor_servicio()

            elif opcion == 5:
                usuarios_unicos()

            elif opcion == 6:
                print("\nPrograma finalizado.")
                break

            else:
                print("Error: selecciona una opción del 1 al 6.")

        except ValueError:
            print("Error: debes ingresar un número.")

menu()
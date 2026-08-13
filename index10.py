import random

equipos = {}
nombres_equipos = set()
historial = []


def registrar_equipos():
    try:
        cantidad = int(input("¿Cuántos equipos deseas registrar? (4-8): "))

        if cantidad < 4 or cantidad > 8:
            print("Debes registrar entre 4 y 8 equipos.")
            return

        for i in range(cantidad):
            while True:
                print(f"Equipo {i + 1}")

                nombre = input("Nombre del equipo: ").strip()

                if nombre == "":
                    print("El nombre no puede estar vacío.")
                    continue

                nombre = nombre.title()

                if nombre in nombres_equipos:
                    print("Ese equipo ya está registrado.")
                    continue

                break

            color1 = input("Color principal: ").strip()
            color2 = input("Color secundario: ").strip()

            if color1 == "" or color2 == "":
                print("Los colores no pueden estar vacíos.")
                color1 = "Sin definir"
                color2 = "Sin definir"

            colores = (color1, color2)

            estadisticas = {
                "partidos": 0,
                "ganados": 0,
                "empatados": 0,
                "perdidos": 0,
                "goles_favor": 0,
                "goles_contra": 0,
                "puntos": 0
            }

            equipos[nombre] = {
                "colores": colores,
                "estadisticas": estadisticas
            }

            nombres_equipos.add(nombre)

            print("Equipo registrado correctamente.")

        print("Todos los equipos fueron registrados.")

    except ValueError:
        print("Error: debes ingresar un número válido.")


def mostrar_tabla():
    if len(equipos) == 0:
        print("No hay equipos registrados.")
        return

    tabla = []

    for nombre, datos in equipos.items():
        estadisticas = datos["estadisticas"]

        diferencia = (
            estadisticas["goles_favor"]
            - estadisticas["goles_contra"]
        )

        tabla.append({
            "nombre": nombre,
            "partidos": estadisticas["partidos"],
            "ganados": estadisticas["ganados"],
            "empatados": estadisticas["empatados"],
            "perdidos": estadisticas["perdidos"],
            "goles_favor": estadisticas["goles_favor"],
            "goles_contra": estadisticas["goles_contra"],
            "diferencia": diferencia,
            "puntos": estadisticas["puntos"]
        })

    tabla.sort(
        key=lambda equipo: (
            equipo["puntos"],
            equipo["diferencia"],
            equipo["goles_favor"]
        ),
        reverse=True
    )

    print("Tabla de Posiciones")
    print(
        f"{'POS':<5}"
        f"{'EQUIPO':<20}"
        f"{'PJ':<5}"
        f"{'G':<5}"
        f"{'E':<5}"
        f"{'P':<5}"
        f"{'GF':<5}"
        f"{'GC':<5}"
        f"{'DG':<5}"
        f"{'PTS':<5}"
    )

    print("-" * 65)

    for posicion, equipo in enumerate(tabla, 1):
        print(
            f"{posicion:<5}"
            f"{equipo['nombre']:<20}"
            f"{equipo['partidos']:<5}"
            f"{equipo['ganados']:<5}"
            f"{equipo['empatados']:<5}"
            f"{equipo['perdidos']:<5}"
            f"{equipo['goles_favor']:<5}"
            f"{equipo['goles_contra']:<5}"
            f"{equipo['diferencia']:<5}"
            f"{equipo['puntos']:<5}"
        )


def actualizar_estadisticas(local, visitante, goles_local, goles_visitante):

    equipo_local = equipos[local]["estadisticas"]
    equipo_visitante = equipos[visitante]["estadisticas"]

    equipo_local["partidos"] += 1
    equipo_visitante["partidos"] += 1

    equipo_local["goles_favor"] += goles_local
    equipo_local["goles_contra"] += goles_visitante

    equipo_visitante["goles_favor"] += goles_visitante
    equipo_visitante["goles_contra"] += goles_local

    if goles_local > goles_visitante:
        equipo_local["ganados"] += 1
        equipo_local["puntos"] += 3
        equipo_visitante["perdidos"] += 1

    elif goles_local < goles_visitante:
        equipo_visitante["ganados"] += 1
        equipo_visitante["puntos"] += 3
        equipo_local["perdidos"] += 1

    else:
        equipo_local["empatados"] += 1
        equipo_visitante["empatados"] += 1

        equipo_local["puntos"] += 1
        equipo_visitante["puntos"] += 1


def jugar_partido(local, visitante, modo):

    print(f"{local} vs {visitante}")

    if modo == 1:
        goles_local = random.randint(0, 5)
        goles_visitante = random.randint(0, 5)

    else:
        while True:
            try:
                goles_local = int(
                    input(f"Goles de {local}: ")
                )

                goles_visitante = int(
                    input(f"Goles de {visitante}: ")
                )

                if goles_local < 0 or goles_visitante < 0:
                    print("Los goles no pueden ser negativos.")
                    continue

                break

            except ValueError:
                print("Debes ingresar números enteros.")

    print(f"Resultado: {local} {goles_local} - {goles_visitante} {visitante}")

    actualizar_estadisticas(
        local,
        visitante,
        goles_local,
        goles_visitante
    )

    historial.append({
        "local": local,
        "visitante": visitante,
        "goles_local": goles_local,
        "goles_visitante": goles_visitante
    })


def generar_jornadas():

    lista = list(equipos.keys())

    jornadas = []

    cantidad = len(lista)

    if cantidad % 2 != 0:
        lista.append("DESCANSA")
        cantidad += 1

    total_jornadas = cantidad - 1
    partidos_por_jornada = cantidad // 2

    for jornada in range(total_jornadas):

        partidos = []

        for i in range(partidos_por_jornada):
            local = lista[i]
            visitante = lista[cantidad - 1 - i]

            if local != "DESCANSA" and visitante != "DESCANSA":
                partidos.append((local, visitante))

        jornadas.append(partidos)

        lista = [lista[0]] + [lista[-1]] + lista[1:-1]

    return jornadas


def simular_campeonato():

    if len(equipos) < 4:
        print("Primero debes registrar entre 4 y 8 equipos.")
        return

    if len(historial) > 0:
        print("El campeonato ya fue jugado.")
        return

    print("Modo de Juego")
    print("1. Goles aleatorios")
    print("2. Ingresar resultados manualmente")

    while True:
        try:
            modo = int(input("Selecciona una opción: "))

            if modo == 1 or modo == 2:
                break

            print("Selecciona 1 o 2.")

        except ValueError:
            print("Debes ingresar un número.")

    jornadas = generar_jornadas()

    for numero, partidos in enumerate(jornadas, 1):

        print(f"Jornada {numero}")

        for local, visitante in partidos:
            jugar_partido(local, visitante, modo)

        mostrar_tabla()

    print("Campeonato Finalizado")
    mostrar_tabla()


def mostrar_historial():

    if len(historial) == 0:
        print("No hay partidos jugados.")
        return

    print("Historial de Partidos")

    for numero, partido in enumerate(historial, 1):

        print(
            f"{numero}. "
            f"{partido['local']} "
            f"{partido['goles_local']} - "
            f"{partido['goles_visitante']} "
            f"{partido['visitante']}"
        )


def consultar_equipo():

    if len(equipos) == 0:
        print("No hay equipos registrados.")
        return

    nombre = input("Nombre del equipo: ").strip().title()

    if nombre not in equipos:
        print("El equipo no existe.")
        return

    datos = equipos[nombre]
    estadisticas = datos["estadisticas"]

    print("Informacion de Equipo")
    print("Nombre:", nombre)
    print("Colores:", datos["colores"])
    print("Estadísticas:")
    print("Partidos jugados:", estadisticas["partidos"])
    print("Ganados:", estadisticas["ganados"])
    print("Empatados:", estadisticas["empatados"])
    print("Perdidos:", estadisticas["perdidos"])
    print("Goles a favor:", estadisticas["goles_favor"])
    print("Goles en contra:", estadisticas["goles_contra"])
    print(
        "Diferencia de goles:",
        estadisticas["goles_favor"] - estadisticas["goles_contra"]
    )
    print("Puntos:", estadisticas["puntos"])


def mostrar_campeon():

    if len(equipos) == 0:
        print("\nNo hay equipos registrados.")
        return

    if len(historial) == 0:
        print("\nEl campeonato todavía no ha sido jugado.")
        return

    tabla = []

    for nombre, datos in equipos.items():

        estadisticas = datos["estadisticas"]

        diferencia = (
            estadisticas["goles_favor"]
            - estadisticas["goles_contra"]
        )

        tabla.append({
            "nombre": nombre,
            "puntos": estadisticas["puntos"],
            "diferencia": diferencia,
            "goles_favor": estadisticas["goles_favor"]
        })

    tabla.sort(
        key=lambda equipo: (
            equipo["puntos"],
            equipo["diferencia"],
            equipo["goles_favor"]
        ),
        reverse=True
    )

    campeon = tabla[0]

    print("Campeon")
    print("¡El campeón es:", campeon["nombre"], "!")
    print("Puntos:", campeon["puntos"])
    print("Diferencia de goles:", campeon["diferencia"])


def resumen_estadisticas():

    if len(equipos) == 0:
        print("No hay equipos registrados.")
        return

    partidos = len(historial)
    goles = 0

    for partido in historial:
        goles += partido["goles_local"]
        goles += partido["goles_visitante"]

    print("Resumen General")
    print("Equipos participantes:", len(equipos))
    print("Partidos jugados:", partidos)
    print("Goles anotados:", goles)

    if partidos > 0:
        promedio = goles / partidos
        print(f"Promedio de goles por partido: {promedio}")
    else:
        print("Promedio de goles por partido: 0.00")


def menu():

    while True:
        print("Campeonato de Futbol")
        print("1) Registrar equipos")
        print("2) Simular campeonato")
        print("3) Ver tabla de posiciones")
        print("4) Ver historial de partidos")
        print("5) Consultar equipo")
        print("6) Mostrar campeón")
        print("7) Resumen general")
        print("8) Salir")

        try:
            opcion = int(input("Selecciona una opción: "))

            if opcion == 1:
                if len(equipos) > 0:
                    print("Los equipos ya fueron registrados.")
                else:
                    registrar_equipos()

            elif opcion == 2:
                simular_campeonato()

            elif opcion == 3:
                mostrar_tabla()

            elif opcion == 4:
                mostrar_historial()

            elif opcion == 5:
                consultar_equipo()

            elif opcion == 6:
                mostrar_campeon()

            elif opcion == 7:
                resumen_estadisticas()

            elif opcion == 8:
                print("Programa finalizado.")
                break

            else:
                print("Error: selecciona una opción del 1 al 8.")

        except ValueError:
            print("Error: debes ingresar un número.")

menu()
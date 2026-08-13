x1 = float(input("Ingresa la coordenada x del punto 1: "))
y1 = float(input("Ingresa la coordenada y del punto 1: "))
punto1 = (x1, y1)

x2 = float(input("Ingresa la coordenada x del punto 2: "))
y2 = float(input("Ingresa la coordenada y del punto 2: "))
punto2 = (x2, y2)

distancia1 = (x1**2 + y1**2) ** 0.5
distancia2 = (x2**2 + y2**2) ** 0.5

print("Punto 1: ", punto1)
print("Distancia al origen: ", distancia1)

print("Punto 2: ", punto2)
print("Distancia al origen: ", distancia2)

if distancia1 < distancia2:
    print("El punto 1 esta mas cerca del origen.")
elif distancia2 < distancia1:
    print("El punto 2 esta mas cerca del origen.")
else:
    print("Los 2 puntos estan a la misma distancia del origen.")
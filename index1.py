examen_matematicas = float(input("Calificacion del examen de Matemáticas: "))
tarea1_matematicas = float(input("Calificacion de la tarea 1 de Matematicas: "))
tarea2_matematicas = float(input("Calificacion de la tarea 2 de Matematicas: "))
tarea3_matematicas = float(input("Calificacion de la tarea 3 de Matematicas: "))
promedio_tareas_matematicas = (tarea1_matematicas+ tarea2_matematicas + tarea3_matematicas) / 3
promedio_matematicas = (examen_matematicas * 0.90) + (promedio_tareas_matematicas * 0.10)

examen_ingles = float(input("Calificacion del examen de Ingles: "))
tarea1_ingles = float(input("Calificacion de la tarea 1 de Ingles: "))
tarea2_ingles = float(input("Calificacion de la tarea 2 de Ingles: "))
promedio_tareas_ingles = (tarea1_ingles + tarea2_ingles) / 2
promedio_ingles = (examen_ingles * 0.80) + (promedio_tareas_ingles * 0.20)

examen_biologia = float(input("Calificacion del examen de Biologia: "))
tarea1_biologia = float(input("Calificacion de la tarea 1 de Biologia: "))
tarea2_biologia = float(input("Calificacion de la tarea 2 de Biologia: "))
tarea3_biologia = float(input("Calificacion de la tarea 3 de Biologia: "))
promedio_tareas_biologia = (tarea1_biologia + tarea2_biologia + tarea3_biologia) / 3
promedio_biologia = (examen_biologia * 0.85) + (promedio_tareas_biologia * 0.15)

promedio_general = (promedio_matematicas + promedio_ingles + promedio_biologia) / 3

print("RESULTADOS")
print(f"Promedio de Matematicas: {promedio_matematicas}")
print(f"Promedio de Ingles: {promedio_ingles}")
print(f"Promedio de Biologia: {promedio_biologia}")
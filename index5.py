lista1 = [1,2,3,4,5]
lista2 = [4,5,6,7,8]

conjunto1 = set(lista1)
conjunto2 = set(lista2)

comunes = conjunto1.intersection(conjunto2)

print("Conjunto 1: ", conjunto1)
print("Conjunto 2: ", conjunto2)
print("Elementos comunes: ", comunes)
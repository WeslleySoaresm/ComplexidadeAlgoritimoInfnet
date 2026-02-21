def bubble_sort(lista):
    n = len(lista)

    # Percorre todos os elementos da lista
    for i in range(n - 1):
        # Últimos i elementos já estarão no lugar
        for j in range(n - 1 - i):
            # Se o elemento atual é maior que o próximo, troca
            if lista[j] > lista[j + 1]:
                lista[j], lista[j + 1] = lista[j + 1], lista[j]

    return lista


print(bubble_sort([5, 3, 8, 4, 2]))  
# Esperado: [2, 3, 4, 5, 8]

print(bubble_sort([10, 1, 7, 3, 9, 2]))  
# Esperado: [1, 2, 3, 7, 9, 10]

print(bubble_sort([1, 2, 3, 4]))  
# Esperado: [1, 2, 3, 4] (já ordenada)

print(bubble_sort([9]))  
# Esperado: [9] (lista de um elemento)

print(bubble_sort([]))  
# Esperado: [] (lista vazia)

def bubble_sort_strings(lista):
    n = len(lista)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            if lista[j] > lista[j + 1]:  # comparação alfabética
                lista[j], lista[j + 1] = lista[j + 1], lista[j]

    return lista

#Lista simples de strings para teste
print(bubble_sort_strings(["banana", "abacate", "uva", "caju"]))
# Esperado: ['abacate', 'banana', 'caju', 'uva']

#Teste com strings que possuem maiúsculas 
print(bubble_sort_strings(["Zebra", "abelha", "Casa", "arvore"]))
# maiúsculas vêm antes de minúsculas na tabela ASCII
#Logo precismo ajustar a comparação para ignorar maiúsculas usarndo lower()


#Lista já ordenada
print(bubble_sort_strings(["a", "b", "c", "d"]))
# Esperado: ['a', 'b', 'c', 'd']



#Lista com uma palavra
print(bubble_sort_strings(["python"]))
# Esperado: ['python']


#Lista vazia
print(bubble_sort_strings([]))
# Esperado: []

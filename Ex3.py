buscaLiner = [2, 4, 6, 8, 10, 12, 13]


def busca_linear(lista, alvo):
    for i in range(len(lista)):
        if lista[i] == alvo:
            return i + 1 # Retorna o índice do elemento encontrado (1-based)
    return -1 # Retorna -1 se o elemento não for encontrado





Buscando = busca_linear(buscaLiner, 8)  # Retorna 4, pois o elemento 8 está no índice 4
print("Elemento encontrado no índice:", Buscando)
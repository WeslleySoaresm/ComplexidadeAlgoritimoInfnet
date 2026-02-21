# Array ordenado
arr = [2, 4, 6, 8, 10, 12, 13]
alvo = 8


# -------------------------
# BUSCA BINÁRIA
# -------------------------
def busca_binaria(arr, alvo):
    inicio = 0
    fim = len(arr) - 1
    passos = 0

    while inicio <= fim:
        passos += 1
        meio = (inicio + fim) // 2

        if arr[meio] == alvo:
            return passos
        elif arr[meio] < alvo:
            inicio = meio + 1
        else:
            fim = meio - 1

    return passos  # caso não encontre


print("Passos da busca binária:", busca_binaria(arr, alvo))

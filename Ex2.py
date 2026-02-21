import random

# -----------------------------
# 1. Preparação do baralho
# -----------------------------

baralhoCompleto = [
  "Ás de Espadas","2 de Espadas","3 de Espadas","4 de Espadas","5 de Espadas","6 de Espadas","7 de Espadas","8 de Espadas","9 de Espadas","10 de Espadas","Valete de Espadas","Dama de Espadas","Rei de Espadas",
  "Ás de Copas","2 de Copas","3 de Copas","4 de Copas","5 de Copas","6 de Copas","7 de Copas","8 de Copas","9 de Copas","10 de Copas","Valete de Copas","Dama de Copas","Rei de Copas",
  "Ás de Ouros","2 de Ouros","3 de Ouros","4 de Ouros","5 de Ouros","6 de Ouros","7 de Ouros","8 de Ouros","9 de Ouros","10 de Ouros","Valete de Ouros","Dama de Ouros","Rei de Ouros",
  "Ás de Paus","2 de Paus","3 de Paus","4 de Paus","5 de Paus","6 de Paus","7 de Paus","8 de Paus","9 de Paus","10 de Paus","Valete de Paus","Dama de Paus","Rei de Paus"
]

# Pega só as cartas de espadas
cartasDeEspadas = [c for c in baralhoCompleto if "Espadas" in c]

# Embaralha as cartas de espadas
espadas_embaralhadas = random.sample(cartasDeEspadas, len(cartasDeEspadas))

# A primeira mão começa com UMA pilha contendo todas as cartas
primeira_mao = [espadas_embaralhadas]

# A outra mão só pode segurar 1 carta
outra_mao = None


# -----------------------------
# 2. Funções auxiliares
# -----------------------------

# Converte nome da carta para número para poder ordenar
def valor(carta):
    ordem = {
        "Ás": 1, "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7,
        "8": 8, "9": 9, "10": 10, "Valete": 11, "Dama": 12, "Rei": 13
    }
    nome = carta.split()[0]
    return ordem[nome]

# Pega a carta visível (topo da pilha 0)
def pegar_carta(primeira_mao):
    carta = primeira_mao[0].pop(0)
    return carta

# Coloca carta na frente ou atrás de uma pilha
def colocar_carta(primeira_mao, carta, indice_pilha, posicao):
    if posicao == "frente":
        primeira_mao[indice_pilha].insert(0, carta)
    else:
        primeira_mao[indice_pilha].append(carta)

# Cria uma nova pilha entre dedos
def nova_pilha(primeira_mao, carta):
    primeira_mao.append([carta])


# -----------------------------
# 3. Algoritmo de ordenação físico
# -----------------------------

for _ in range(13):

    # Pega a carta visível
    carta = pegar_carta(primeira_mao)

    colocada = False

    # Tenta colocar em uma pilha existente
    for i, pilha in enumerate(primeira_mao):

        topo = pilha[0]
        fundo = pilha[-1]

        # Se a carta deve ir antes do topo
        if valor(carta) < valor(topo):
            colocar_carta(primeira_mao, carta, i, "frente")
            colocada = True
            break

        # Se a carta deve ir depois do fundo
        if valor(carta) > valor(fundo):
            colocar_carta(primeira_mao, carta, i, "atras")
            colocada = True
            break

    # Se não coube em nenhuma pilha, cria uma nova
    if not colocada:
        nova_pilha(primeira_mao, carta)


# -----------------------------
# 4. Junta todas as pilhas em ordem
# -----------------------------

# Ordena as pilhas pelo valor da primeira carta
primeira_mao.sort(key=lambda pilha: valor(pilha[0]))

# Junta tudo em uma única pilha final
pilha_final = []
for pilha in primeira_mao:
    pilha_final.extend(pilha)

print("\nPilha final ordenada:")
print(pilha_final)

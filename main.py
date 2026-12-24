import sys

import functions as func

arrayMapas = func.criarArrayMapas(3)

# Jogar com um mapa especifico: python3 main.py 2
escolha = int(sys.argv[1]) if len(sys.argv) > 1 else None
mapaEscolhido = func.escolherMapa(3, escolha)
arquivo = open(f"./mapas/{str(mapaEscolhido)}.txt", "r")
try:
    mapa, tamanho = func.criarMapa(arquivo)
except func.MapaInvalido as erro:
    arquivo.close()
    print(f"O mapa {mapaEscolhido}.txt nao pode ser carregado: {erro}")
    raise SystemExit(1)
arquivo.close()
matriz = func.mapaUsuario(tamanho)

run = True
vitoria = False

print(f"Campo Minado {tamanho}x{tamanho} - escolha linha e coluna de 1 a {tamanho}")

while run:
    func.exibirMapa(matriz)
    try:
        linha = int(input("Insira a linha do espaço que deseja abrir: "))
        coluna = int(input("Insira a coluna do espaço que deseja abrir: "))
    except ValueError:
        print("Digite apenas números.")
        continue

    if not (1 <= linha <= tamanho and 1 <= coluna <= tamanho):
        print(f"Linha e coluna devem estar entre 1 e {tamanho}.")
        continue

    linha -= 1
    coluna -= 1

    if matriz[linha][coluna] != "#":
        print("Essa casa já está aberta, escolha outra.")
        continue

    continuar, resultado = func.revelarEspaco(mapa, linha, coluna, tamanho)

    if isinstance(resultado, str):
        # pisou numa bomba
        matriz[linha][coluna] = resultado
        run = False
        break

    vizinhas = resultado[0]

    if vizinhas > 0:
        matriz[linha][coluna] = vizinhas
    else:
        # Casa vazia: abre a regiao vazia inteira, nao so as oito vizinhas.
        func.abrirRegiao(matriz, mapa, linha, coluna, tamanho)

    # so checa vitoria se o jogador nao morreu nesta jogada
    if run:
        run, vitoria = func.verificarVitoria(matriz, mapa)

func.exibirMapa(matriz)
if vitoria:
    print("Você venceu!")
else:
    print("Game Over")

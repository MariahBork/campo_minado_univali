import functions as func

arrayMapas = func.criarArrayMapas(3)
mapaEscolhido = func.mapaAleatorio(arrayMapas)
arquivo = open(f"./mapas/{str(mapaEscolhido)}.txt", "r")
mapa, tamanho = func.criarMapa(arquivo)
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
    adjacentes = resultado[1]

    if vizinhas > 0:
        matriz[linha][coluna] = vizinhas
    else:
        # casa vazia: abre ela e mostra o número de cada vizinha
        matriz[linha][coluna] = "-"
        for x, y in adjacentes:
            if matriz[x][y] == "#":
                cont = func.verificarEspaco(mapa, x, y, tamanho)[0]
                matriz[x][y] = cont if cont > 0 else "-"

    # so checa vitoria se o jogador nao morreu nesta jogada
    if run:
        run, vitoria = func.verificarVitoria(matriz, mapa)

func.exibirMapa(matriz)
if vitoria:
    print("Você venceu!")
else:
    print("Game Over")

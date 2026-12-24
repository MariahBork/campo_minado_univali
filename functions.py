import numpy as np


def criarArrayMapas(qnt):
    mapas = []
    for i in range(qnt):
        mapas.append(f"mapa{i+1}")
    return mapas


def mapaAleatorio(mapas):
    return np.random.choice(mapas)


class MapaInvalido(Exception):
    """O arquivo de mapa nao descreve um tabuleiro quadrado e valido."""


def escolherMapa(qnt, escolha=None):
    """Sorteia o mapa, ou usa o numero que o jogador pediu.

    Sem escolha, o comportamento e o de antes: um mapa aleatorio entre os que
    acompanham o projeto. Com escolha, o numero e conferido e o mapa pedido e
    usado, o que tambem deixa o jogo testavel sem depender do sorteio.
    """
    mapas = criarArrayMapas(qnt)
    if escolha is None:
        return mapaAleatorio(mapas)

    if escolha < 1 or escolha > qnt:
        raise ValueError(
            f"O mapa precisa ser um numero de 1 a {qnt}, e veio {escolha}."
        )

    return f"mapa{escolha}"


def criarMapa(arquivo):
    """Le o tamanho e a grade do arquivo, conferindo o formato.

    Antes, uma linha curta virava um array irregular e o jogo quebrava mais
    tarde, ao indexar o tabuleiro, com um ValueError do numpy que nao dizia
    nada sobre o arquivo. Agora o problema e apontado no carregamento, com o
    numero da linha.
    """
    cabecalho = arquivo.readline().split()
    if not cabecalho:
        raise MapaInvalido("O arquivo esta vazio: falta a linha com o tamanho.")

    try:
        tamanho = int(cabecalho[0])
    except ValueError:
        raise MapaInvalido(
            f"O tamanho do tabuleiro precisa ser um numero inteiro, e veio {cabecalho[0]!r}."
        ) from None

    if tamanho < 2:
        raise MapaInvalido(
            f"O tabuleiro precisa ter pelo menos 2 linhas e colunas, e o arquivo pede {tamanho}."
        )

    mapa = []
    for numeroDaLinha, linha in enumerate(arquivo.readlines(), start=2):
        if len(mapa) == tamanho:
            break
        valores = [x for x in linha.strip().split(" ") if x != ""]
        if not valores:
            continue

        if len(valores) != tamanho:
            raise MapaInvalido(
                f"Linha {numeroDaLinha}: o tabuleiro e {tamanho}x{tamanho}, "
                f"mas esta linha tem {len(valores)} valores."
            )

        for valor in valores:
            if valor not in ("0", "1"):
                raise MapaInvalido(
                    f"Linha {numeroDaLinha}: cada casa precisa ser 0 ou 1, e veio {valor!r}."
                )

        mapa.append([int(v) for v in valores])

    if len(mapa) != tamanho:
        raise MapaInvalido(
            f"O arquivo diz que o tabuleiro tem {tamanho} linhas, "
            f"mas foram encontradas {len(mapa)}."
        )

    return np.array(mapa), tamanho


def mapaUsuario(tamanho):
    matriz = np.full((tamanho, tamanho), "#")
    return matriz


def exibirMapa(matriz):
    for i in matriz:
        print(" ".join(str(x) for x in i))


def revelarEspaco(mapa, linha, coluna, tamanho):
    if mapa[linha][coluna] == 1:
        return False, "X"
    simbolo = verificarEspaco(mapa, linha, coluna, tamanho)
    return True, simbolo


def abrirRegiao(matriz, mapa, linha, coluna, tamanho):
    """Abre a casa escolhida e, se ela estiver vazia, toda a regiao vazia.

    Antes, uma casa sem minas vizinhas abria apenas as oito casas ao redor, e
    o jogador tinha que clicar de uma em uma para limpar um canto do tabuleiro.
    A regiao vazia agora se abre inteira, como no campo minado de verdade.

    A varredura usa uma fila, e nao recursao: um tabuleiro grande e vazio
    estouraria o limite de recursao do Python.
    """
    fila = [(linha, coluna)]
    visitadas = set()

    while fila:
        x, y = fila.pop(0)
        if (x, y) in visitadas:
            continue
        visitadas.add((x, y))

        if matriz[x][y] != "#":
            continue

        vizinhas, adjacentes = verificarEspaco(mapa, x, y, tamanho)

        if vizinhas > 0:
            matriz[x][y] = vizinhas
            continue

        # Casa sem mina perto: abre vazia e continua pelas vizinhas. Casa com
        # numero entra na fila para ser aberta, mas nao se espalha a partir dela.
        matriz[x][y] = "-"
        for vizinhaX, vizinhaY in adjacentes:
            if (vizinhaX, vizinhaY) not in visitadas:
                fila.append((vizinhaX, vizinhaY))

    return visitadas


def verificarEspaco(mapa, linha, coluna, tamanho):
    contador = 0
    adj = []
    for x in range(-1, 2):
        for y in range(-1, 2):
            newX, newY = linha + x, coluna + y
            if 0 <= newX < tamanho and 0 <= newY < tamanho and (x, y) != (0, 0):
                adj.append((newX, newY))
    for (x, y) in adj:
        if mapa[x][y] == 1:
            contador += 1
    return contador, adj


def contarBombas(mapa):
    return int(np.count_nonzero(mapa == 1))


def verificarVitoria(matriz, mapa):
    """Retorna (continua_jogando, venceu).

    Venceu quando todas as casas sem bomba foram abertas. As bombas
    sao contadas no mapa real, nao estimadas pelo tamanho.
    """
    total = matriz.size
    abertas = int(np.count_nonzero(matriz != "#"))
    seguras = total - contarBombas(mapa)

    if abertas >= seguras:
        return False, True
    return True, False

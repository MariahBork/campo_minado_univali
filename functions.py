import numpy as np


def criarArrayMapas(qnt):
    mapas = []
    for i in range(qnt):
        mapas.append(f"mapa{i+1}")
    return mapas


def mapaAleatorio(mapas):
    return np.random.choice(mapas)


def criarMapa(arquivo):
    cabecalho = arquivo.readline().split()
    tamanho = int(cabecalho[0])
    mapa = []
    for linha in arquivo.readlines()[:tamanho]:
        valores = [int(x) for x in linha.strip().split(" ") if x != ""]
        if valores:
            mapa.append(valores)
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

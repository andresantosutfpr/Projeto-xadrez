"""
Módulo do Integrante 3: peças especiais (rei e cavalo) e sistema de capturas.

Funções: movimento_rei, movimento_cavalo, mesma_cor,
         captura_permitida, capturar_peca

Notes
-----
Este módulo não importa o tabuleiro.py de propósito: o tabuleiro.py importa
o pecas_linha.py, que importa este módulo. Se este módulo importasse o
tabuleiro.py de volta, o Python daria erro de importação circular.
"""


def movimento_rei(origem, destino, b_roque_c_l=(False, False), p_roque_c_l=(False, False)): 
    """
    Verifica se o movimento do rei se válido.
    Parämetros: origem (tuple), destino (tuple), b_roque_c_l (list), p_roque_c_l (list)
    retorna: bool
    """
    # movimento normal
    dif_linha = abs(destino[0] - origem[0])
    dif_coluna = abs(destino[1] - origem[1])

    if dif_linha <= 1 and dif_coluna <= 1 and origem != destino:
       return True

    # // parte luiz inicio //
    # roque
    elif dif_linha == 0:
        if origem[0] == 0: #brancas, roque curto e longo
            if origem[1] - destino[1] == -2 and b_roque_c_l[0]:
                return True
            elif origem[1] - destino[1] == 2 and b_roque_c_l[1]:
                return True
        elif origem[0] == 7: #pretas, roque curto e longo
            if origem[1] - destino[1] == -2 and p_roque_c_l[0]:
                return True
            elif origem[1] - destino[1] == 2 and p_roque_c_l[1]:
                return True
    # // parte luiz fim //
    return False


def movimento_cavalo(origem, destino):
    """
    Verifica se o movimento do cavalo é válido.
    Parâmetros: origem (tuple), destino (tuple)
    Retorna: bool
    """
    dif_linha = abs(destino[0] - origem[0])
    dif_coluna = abs(destino[1] - origem[1])

    if (dif_linha == 2 and dif_coluna == 1) or (dif_linha == 1 and dif_coluna == 2):
        return True
    else:
        return False


def _cor_da_peca(peca):
    """
    Descobre a cor de uma peça (função auxiliar de uso interno).

    Parâmetros:
        peca (str): símbolo da peça ou da casa (ex.: "♖", "♟", "□")

    Retorna:
        str: "brancas" ou "pretas" (mesmos nomes usados no turno.py);
             None se for casa vazia ("□" ou "■")
    """
    pecas_brancas = ["♖", "♘", "♗", "♕", "♔", "♙"]
    pecas_pretas = ["♜", "♞", "♝", "♛", "♚", "♟"]

    if peca in pecas_brancas:
        return "brancas"
    if peca in pecas_pretas:
        return "pretas"
    return None


def _dentro_do_tabuleiro(posicao):
    """
    Verifica se uma posição está dentro do tabuleiro 8x8 (uso interno).
    Faz a mesma checagem do posicao_valida() do tabuleiro.py, mas sem
    importá-lo (veja a nota no topo do arquivo).

    Parâmetros:
        posicao (tuple): (linha, coluna)

    Retorna:
        bool
    """
    return 0 <= posicao[0] < 8 and 0 <= posicao[1] < 8


def mesma_cor(peca1, peca2):
    """
    Verifica se duas peças são da mesma cor.

    Parâmetros:
        peca1 (str)
        peca2 (str)

    Retorna:
        bool: True se as duas são da mesma cor; False se forem de cores
              diferentes ou se alguma for uma casa vazia
    """
    cor1 = _cor_da_peca(peca1)
    cor2 = _cor_da_peca(peca2)

    return cor1 is not None and cor1 == cor2


def captura_permitida(tabuleiro, origem, destino):
    """
    Verifica se a peça da origem pode capturar a peça do destino.
    Só é permitido capturar peça adversária (cor diferente); destino vazio
    não é captura (nesse caso o movimento é um deslocamento comum).

    Parâmetros:
        tabuleiro (list): matriz 8x8 do jogo
        origem (tuple): (linha, coluna) da peça que captura
        destino (tuple): (linha, coluna) da peça que seria capturada

    Retorna:
        bool
    """
    # posições fora do tabuleiro não são válidas
    if not _dentro_do_tabuleiro(origem) or not _dentro_do_tabuleiro(destino):
        return False

    peca_origem = tabuleiro[origem[0]][origem[1]]
    peca_destino = tabuleiro[destino[0]][destino[1]]

    # precisa haver uma peça na origem
    if _cor_da_peca(peca_origem) is None:
        return False

    # destino vazio não é captura
    if _cor_da_peca(peca_destino) is None:
        return False

    # só captura se for peça adversária
    return not mesma_cor(peca_origem, peca_destino)


def capturar_peca(tabuleiro, origem, destino):
    """
    Executa a captura e atualiza o tabuleiro: a peça da origem passa para a
    casa do destino (substituindo a peça capturada) e a origem volta a ser
    uma casa vazia com a cor correta.

    Parâmetros:
        tabuleiro (list): matriz 8x8 do jogo
        origem (tuple): (linha, coluna) da peça que captura
        destino (tuple): (linha, coluna) da peça capturada

    Retorna:
        bool: True se capturou; False se a captura não era permitida
              (nesse caso o tabuleiro não é alterado)
    """
    if not captura_permitida(tabuleiro, origem, destino):
        return False

    linha_origem, coluna_origem = origem
    linha_destino, coluna_destino = destino

    peca = tabuleiro[linha_origem][coluna_origem]
    casa_origem = "□" if (linha_origem + coluna_origem) % 2 == 0 else "■"

    tabuleiro[linha_destino][coluna_destino] = peca
    tabuleiro[linha_origem][coluna_origem] = casa_origem

    return True


if __name__ == "__main__":
    # O tabuleiro só é importado aqui, para os testes (evita import circular).
    from tabuleiro import criar_tabuleiro, mostrar_tabuleiro

    # --- testes do rei (exemplo do professor: só origem e destino) ---
    print("Rei")
    print(movimento_rei((4,4), (5,5)))  # True
    print(movimento_rei((4,4), (6,4)))  # False
    print(movimento_rei((4,4), (4,4)))  # False

    # --- testes do cavalo (exemplo do professor) ---
    print("Cavalo")
    print(movimento_cavalo((4,4), (6,5)))  # True
    print(movimento_cavalo((4,4), (5,6)))  # True
    print(movimento_cavalo((4,4), (4,4)))  # False
    print(movimento_cavalo((4,7), (4,8)))  # False

    # --- testes de mesma_cor ---
    print("mesma_cor")
    print(mesma_cor("♖", "♙"))  # True: as duas são brancas
    print(mesma_cor("♖", "♜"))  # False: branca e preta
    print(mesma_cor("♖", "□"))  # False: casa vazia

    # --- testes de captura ---
    print("Capturas")
    tabuleiro = criar_tabuleiro()
    tabuleiro[4][4] = "♘"  # cavalo branco no meio do tabuleiro

    # destino com peça da mesma cor (peão branco em (6,5)) -> não pode
    print(captura_permitida(tabuleiro, (4,4), (6,5)))  # False
    # destino vazio -> não é captura
    print(captura_permitida(tabuleiro, (4,4), (5,5)))  # False

    # coloca um peão preto no destino -> captura permitida
    tabuleiro[6][5] = "♟"
    print(captura_permitida(tabuleiro, (4,4), (6,5)))  # True

    mostrar_tabuleiro(tabuleiro)
    print(capturar_peca(tabuleiro, (4,4), (6,5)))      # True
    mostrar_tabuleiro(tabuleiro)

    # captura recusada não altera o tabuleiro
    print(capturar_peca(tabuleiro, (7,0), (6,0)))      # False (peça branca em (6,0))
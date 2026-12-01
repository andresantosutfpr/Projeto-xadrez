"""
Módulo do Integrante 3: peças especiais (rei e cavalo) e sistema de capturas.

Funções: movimento_rei, movimento_cavalo, mesma_cor,
         captura_permitida, capturar_peca
"""

from tabuleiro import criar_tabuleiro, mostrar_tabuleiro, posicao_valida
from pecas_linha import _BRANCAS, _PRETAS

def movimento_rei(linha_origem: int, coluna_origem: int, linha_destino: int, coluna_destino: int, b_roque_curto=False, b_roque_longo=False, p_roque_curto=False, p_roque_longo=False) -> bool:
    """
    Verifica se o movimento do rei é válido (movimento normal ou roque).

    Parâmetros:
        linha_origem (int), coluna_origem (int): posição atual do rei
        linha_destino (int), coluna_destino (int): posição desejada
        b_roque_curto (bool), b_roque_longo (bool): brancas ainda podem fazer o roque
        p_roque_curto (bool), p_roque_longo (bool): pretas ainda podem fazer o roque

    Retorna:
        bool
    """

    dif_linha = abs(linha_destino - linha_origem)
    dif_coluna = abs(coluna_destino - coluna_origem)

    # movimento normal: uma casa em qualquer direção
    if dif_linha <= 1 and dif_coluna <= 1 and (dif_linha != 0 or dif_coluna != 0):
        return True

    # // parte luiz inicio //
    # roque: o rei anda duas casas na mesma linha, partindo da coluna 4
    if dif_linha == 0 and dif_coluna == 2 and coluna_origem == 4:
        if linha_origem == 7:  # brancas (parte de baixo do tabuleiro)
            if coluna_destino == 6 and b_roque_curto:
                return True
            if coluna_destino == 2 and b_roque_longo:
                return True
        elif linha_origem == 0:  # pretas (parte de cima do tabuleiro)
            if coluna_destino == 6 and p_roque_curto:
                return True
            if coluna_destino == 2 and p_roque_longo:
                return True
    # // parte luiz fim //

    return False


def movimento_cavalo(linha_origem: int, coluna_origem: int, linha_destino: int, coluna_destino: int) -> bool:
    """
    Verifica se o movimento do cavalo é válido (formato de "L").

    Parâmetros:
        linha_origem, coluna_origem (int): posição atual do cavalo
        linha_destino, coluna_destino (int): posição desejada

    Retorna:
        bool
    """

    dif_linha = abs(linha_destino - linha_origem)
    dif_coluna = abs(coluna_destino - coluna_origem)

    return (dif_linha == 2 and dif_coluna == 1) or (dif_linha == 1 and dif_coluna == 2)


def _cor_da_peca(peca: str) -> str | None:
    """
    Descobre a cor de uma peça (função auxiliar de uso interno).

    Parâmetros:
        peca (str): símbolo da peça ou da casa (ex.: "♖", "♟", "⬜")

    Retorna:
        str: "brancas" ou "pretas" (mesmos nomes usados no turno.py);
             None se for casa vazia ("⬜" ou "⬛")
    """

    if peca in _BRANCAS:
        return "brancas"
    if peca in _PRETAS:
        return "pretas"
    return None


def mesma_cor(peca1: str, peca2: str) -> bool:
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


def captura_permitida(tabuleiro: list[list[str]], linha_origem: int, coluna_origem: int, linha_destino: int, coluna_destino: int) -> bool:
    """
    Verifica se a peça da origem pode capturar a peça do destino.
    Só é permitido capturar peça adversária; destino vazio não é captura.

    Parâmetros:
        tabuleiro (list): matriz 8x8 do jogo
        linha_origem (int), coluna_origem (int): posição da peça que captura
        linha_destino (int), coluna_destino (int): posição da peça que seria capturada

    Retorna:
        bool
    """

    if not posicao_valida(linha_origem, coluna_origem):
        return False
    if not posicao_valida(linha_destino, coluna_destino):
        return False

    peca_origem = tabuleiro[linha_origem][coluna_origem]
    peca_destino = tabuleiro[linha_destino][coluna_destino]

    # precisa haver uma peça na origem
    if _cor_da_peca(peca_origem) is None:
        return False

    # destino vazio não é captura
    if _cor_da_peca(peca_destino) is None:
        return False

    # só captura se for peça adversária
    return not mesma_cor(peca_origem, peca_destino)


def capturar_peca(tabuleiro: list[list[str]], linha_origem: int, coluna_origem: int, linha_destino: int, coluna_destino: int) -> bool:
    """
    Executa a captura e atualiza o tabuleiro: a peça da origem passa para a
    casa do destino e a origem volta a ser uma casa vazia com a cor correta.

    Parâmetros:
        tabuleiro (list): matriz 8x8 do jogo
        linha_origem (int), coluna_origem (int): posição da peça que captura
        linha_destino (int), coluna_destino (int): posição da peça capturada

    Retorna:
        bool: True se capturou; False se a captura não era permitida
              (nesse caso o tabuleiro não é alterado)
    """

    if not captura_permitida(tabuleiro, linha_origem, coluna_origem, linha_destino, coluna_destino):
        return False

    peca = tabuleiro[linha_origem][coluna_origem]
    casa_origem = "⬜" if (linha_origem + coluna_origem) % 2 == 0 else "⬛"

    tabuleiro[linha_destino][coluna_destino] = peca
    tabuleiro[linha_origem][coluna_origem] = casa_origem

    return True

"""
#Testes das minhas peças e funções:
if __name__ == "__main__":
    from tabuleiro import criar_tabuleiro, mostrar_tabuleiro, posicao_valida
    from pecas_linha import _BRANCAS, _PRETAS

    # --- testes do rei (exemplo do professor: só origem e destino) ---
    print("Rei")
    print(movimento_rei(4, 4, 5, 5))  # True
    print(movimento_rei(4, 4, 6, 4))  # False
    print(movimento_rei(4, 4, 4, 4))  # False
    print(movimento_rei(7, 4, 7, 6, b_roque_curto=True))   # True
    print(movimento_rei(7, 4, 7, 6))                       # False (sem direito)
    print(movimento_rei(0, 4, 0, 2, p_roque_longo=True))   # True

    print("Cavalo")
    print(movimento_cavalo(4, 4, 6, 5))  # True
    print(movimento_cavalo(4, 4, 5, 6))  # True
    print(movimento_cavalo(4, 4, 4, 4))  # False
    print(movimento_cavalo(4, 7, 4, 8))  # False

    print("mesma_cor")
    print(mesma_cor("♖", "♙"))  # True: as duas são brancas
    print(mesma_cor("♖", "♜"))  # False: branca e preta
    print(mesma_cor("♖", "⬜"))  # False: casa vazia

    print("Capturas")
    tabuleiro = criar_tabuleiro()
    tabuleiro[4][4] = "♘"  # cavalo branco no meio do tabuleiro

    # destino com peão branco em (6,5) -> não pode
    print(captura_permitida(tabuleiro, 4, 4, 6, 5))  # False
    # destino vazio -> não é captura
    print(captura_permitida(tabuleiro, 4, 4, 5, 5))  # False

    # peão preto no destino -> captura permitida
    tabuleiro[6][5] = "♟"
    print(captura_permitida(tabuleiro, 4, 4, 6, 5))  # True

    mostrar_tabuleiro(tabuleiro)
    print(capturar_peca(tabuleiro, 4, 4, 6, 5))      # True
    mostrar_tabuleiro(tabuleiro)

    # captura recusada não altera o tabuleiro
    print(capturar_peca(tabuleiro, 7, 0, 6, 0))      # False (peça branca em (6,0))
"""
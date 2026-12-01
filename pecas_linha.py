"""Módulo com a finalidade de verificar se o movimento da peça específica é válido ou inválido.

Notes
-----
Esse modulo foi criado em maior parte pelo Luiz Gustavo(Github: Surslide), exceto a função do movimento do peão que foi criado pelo André 
e as funções de movimento do cavalo e do rei que foram criadas pelo Danilo.
O código prioriza legibilidade em vez de otimização, devido à natureza do projeto que não processa muitos dados.

See Also
--------
tabuleiro
    Módulo criado por Yuki, responsável pela execução do jogo de xadrez.
capturas
    Módulo criado por Danilo, responsável pelo sistema de capturas.
"""
__all__ = ["caminho_livre"]

_CASAS = ["⬛", "⬜"]  #constante global, hash set seria uma melhor pratica

_BRANCAS = ["♙","♖","♘","♗","♕","♔"]
_PRETAS = ["♟","♜","♞","♝","♛","♚"]

def _movimento_torre(linha_origem : int, coluna_origem : int, linha_destino : int, coluna_destino : int, tabuleiro : list[list[str]]) -> bool:
    """Verifica se a torre mover da origem ao destino é um movimento válido.
    
    Parameters
    ----------
    linha_origem : int
        Linha onde a torre está atualmente.
    coluna_origem : int
        Coluna onde a torre está atualmente.
    linha_destino : int
        Linha onde a torre quer chegar.
    coluna_destino : int
        Coluna onde a torre quer chegar.
    tabuleiro : list[list[str]]
        Tabuleiro onde será verificado se movimento é válido.
    
    Returns
    -------
    bool
        Retorna True se o movimento for válido, False se for inválido.
    """
    moveu_esquerda = coluna_origem > coluna_destino
    moveu_direita = coluna_origem < coluna_destino
    moveu_cima = linha_origem > linha_destino
    moveu_baixo = linha_origem < linha_destino
    if moveu_esquerda + moveu_direita + moveu_cima + moveu_baixo != 1:
        return False
    if moveu_esquerda:
        for elemento in tabuleiro[linha_destino][coluna_origem - 1:coluna_destino:-1]:
            if elemento not in _CASAS:
                return False
    elif moveu_direita:
        for elemento in tabuleiro[linha_destino][coluna_origem + 1:coluna_destino:1]:
            if elemento not in _CASAS:
                return False
    elif moveu_cima:
        for linha in tabuleiro[linha_origem - 1:linha_destino:-1]:
            if linha[coluna_destino] not in _CASAS:
                return False
    elif moveu_baixo:
        for linha in tabuleiro[linha_origem + 1:linha_destino:1]:
            if linha[coluna_destino] not in _CASAS:
                return False      
    return True

def _movimento_bispo(linha_origem : int, coluna_origem : int, linha_destino : int, coluna_destino : int, tabuleiro : list[list[str]]) -> bool:
    """Verifica se o bispo mover da origem ao destino é um movimento válido.
    
    Parameters
    ----------
    linha_origem : int
        Linha onde o bispo está atualmente.
    coluna_origem : int
        Coluna onde o bispo está atualmente.
    linha_destino : int
        Linha onde o bispo quer chegar.
    coluna_destino : int
        Coluna onde o bispo quer chegar.
    tabuleiro : list[list[str]]
        Tabuleiro onde será verificado se movimento é válido.
    
    Returns
    -------
    bool
        Retorna True se o movimento for válido, False se for inválido.
    """
    dif_linha = abs(linha_destino - linha_origem)
    dif_coluna = abs(coluna_destino - coluna_origem)
    if dif_linha != dif_coluna or dif_linha == 0:
        return False
    moveu_noroeste = linha_origem > linha_destino and coluna_origem > coluna_destino
    moveu_nordeste = linha_origem > linha_destino and coluna_origem < coluna_destino
    moveu_sudoeste = linha_origem < linha_destino and coluna_origem > coluna_destino
    moveu_sudeste = linha_origem < linha_destino and coluna_origem < coluna_destino
    if moveu_noroeste:
        for i in range(1, dif_linha):
            if tabuleiro[linha_origem - i][coluna_origem - i] not in _CASAS:
                return False
    elif moveu_nordeste:
        for i in range(1, dif_linha):
            if tabuleiro[linha_origem - i][coluna_origem + i] not in _CASAS:
                return False
    elif moveu_sudoeste:
        for i in range(1, dif_linha):
            if tabuleiro[linha_origem + i][coluna_origem - i] not in _CASAS:
                return False
    elif moveu_sudeste:
        for i in range(1, dif_linha):
            if tabuleiro[linha_origem + i][coluna_origem + i] not in _CASAS:
                return False
    return True

def _movimento_dama(linha_origem : int, coluna_origem : int, linha_destino : int, coluna_destino : int, tabuleiro : list[list[str]]) -> bool:
    """Verifica se a dama mover da origem ao destino é um movimento válido.
    
    Parameters
    ----------
    linha_origem : int
        Linha onde a dama está atualmente.
    coluna_origem : int
        Coluna onde a dama está atualmente.
    linha_destino : int
        Linha onde a dama quer chegar.
    coluna_destino : int
        Coluna onde a dama quer chegar.
    tabuleiro : list[list[str]]
        Tabuleiro onde será verificado se movimento é válido.
    
    Returns
    -------
    bool
        Retorna True se o movimento for válido, False se for inválido.
    
    Notes
    -----
    Foi reutilizado a função de torres e bispos para verificar o movimento da dama.

    See Also
    --------
    _movimento_bispo
        Verifica se o bispo mover da origem ao destino é um movimento válido.
    _movimento_torre
        Verifica se a torre mover da origem ao destino é um movimento válido.
    """ 
    if _movimento_bispo(linha_origem, coluna_origem, linha_destino, coluna_destino, tabuleiro):
        return True
    return _movimento_torre(linha_origem, coluna_origem, linha_destino, coluna_destino, tabuleiro)

"""/////////////////////////////////////////////////////// Parte do André (Peão) ///////////////////////////////////////////////////////"""

def _movimento_peao(linha_origem : int, coluna_origem : int, linha_destino : int, coluna_destino : int,peca : str, tabuleiro : list[list[str]]) -> bool:
    """Verifica se o peão movar da origem qo destino é um movimento válido.

    Parameters
    ----------
    linha_origem : int
        Linha onde o peão está atualmente.
    coluna_origem : int
        Coluna onde o peão está atualmente.
    linha_destino : int
        Linha onde o peão quer chegar.
    coluna_destino : int
        Coluna onde o peão quer chegar.
    peca : str
        Peão que será vefiricado, "♙" (branco) ou "♟" (preto).
    tabuleiro : list[list[str]]
        Tabuleiro onde será verificado se movimento é válido.
    
    Returns
    -------
    bools
        Retorna True se o movimento for válido, False se for invélido.
    
    Notes
    -------
    As brancas sobem no tabuleiro (a linha aumenta) e as pretas descem (a linha diminui), então o peão nunca anda para trás.

    Movimentos válidos:

    -Avançar uma casa, com o destino vazio.
    -Avançar duas casas, apenas se estiverem na linha inicial (6 para as brancas e 1 para as pretas), com a casa do meio e do destino vazios.
    -Capturar na diagonal (uma linha a frente e uma colunapara qualquer lado), apenas se o destino tiver uma peça adversária.

    O peão não captura para frente, e a diagonal sem peça adversária é inválida.

    A função assume que o destino está desntro do tabuleiro, então quem a chama deve verificar antes com posicao_valida.
    """
    dif_linha = (linha_destino - linha_origem)
    dif_coluna = abs(coluna_destino - coluna_origem)
    destino = tabuleiro[linha_destino][coluna_destino]
    meio = tabuleiro[linha_origem + dif_linha // 2][coluna_origem]
    
    #Movimento
    if peca in ["♙"] and dif_linha == 1 and dif_coluna == 0 and (destino in _CASAS):
        return True
    elif peca in ["♙"] and linha_origem == 1 and dif_linha == 2 and dif_coluna == 0 and (destino in _CASAS and meio in _CASAS):
        return True
    elif peca in ["♟"] and dif_linha == -1 and dif_coluna == 0 and (destino in _CASAS):
        return True
    elif peca in ["♟"] and linha_origem == 6 and dif_linha == -2 and dif_coluna == 0 and (destino in _CASAS and meio in _CASAS):
        return True
    #Captura
    elif peca in ["♙"] and dif_linha == 1 and dif_coluna == 1 and (destino in _PRETAS):
        return True
    elif peca in ["♟"] and dif_linha == -1 and dif_coluna == 1 and (destino in _BRANCAS):
        return True
    else:
        return False
    
"""/////////////////////////////////////////////////////// FIM da Parte do André ///////////////////////////////////////////////////////"""


"""/////////////////////////////////////////////////////// Parte do Danilo (Rei e Cavalo) ///////////////////////////////////////////////////////"""
def movimento_rei(tabuleiro, origem, destino, b_roque_c_l=(False, False), p_roque_c_l=(False, False)): 
    """
    Verifica se o movimento do rei se válido.
    Parämetros: tabuleiro (list), origem (tuple), destino (tuple), b_roque_c_l (list), p_roque_c_l (list)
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
            if origem[1] - destino[1] == -2 and b_roque_c_l[0] and _movimento_torre(origem[0], origem[1], destino[0], destino[1] + 1, tabuleiro):
                return True
            elif origem[1] - destino[1] == 2 and b_roque_c_l[1] and _movimento_torre(origem[0], origem[1], destino[0], destino[1] - 2, tabuleiro):
                return True
        elif origem[0] == 7: #pretas, roque curto e longo
            if origem[1] - destino[1] == -2 and p_roque_c_l[0] and _movimento_torre(origem[0], origem[1], destino[0], destino[1] + 1, tabuleiro):
                return True
            elif origem[1] - destino[1] == 2 and p_roque_c_l[1] and _movimento_torre(origem[0], origem[1], destino[0], destino[1] - 2, tabuleiro):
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
    
"""/////////////////////////////////////////////////////// FIM da Parte do Danilo ///////////////////////////////////////////////////////"""
def caminho_livre(linha_origem : int, coluna_origem : int, linha_destino : int, coluna_destino : int, peca : str, tabuleiro : list[list[str]], b_roque_c_l : list[bool], p_roque_c_l : list[bool]) -> bool:
    """Verifica se a peça mover da origem ao destino é um movimento válido.
    
    Essa função deve impedir que Torres, Bispos, Damas e Peões atravessem peças.

    Parameters
    ----------
    linha_origem : int
        Linha onde a peça está atualmente.
    coluna_origem : int
        Coluna onde a peça está atualmente.
    linha_destino : int
        Linha onde a peça quer chegar.
    coluna_destino : int
        Coluna onde a peça quer chegar.
    peca : str
        Peça que será verificada se o movimento é válido.
    tabuleiro : list[list[str]]
        Tabuleiro onde será verificado se movimento é válido.
    b_roque_c_l : list[bool]
        Lista que dita respectivamente se roque curto e longo das brancas é permitido
    p_roque_c_l : list[bool]
        Lista que dita respectivamente se roque curto e longo das pretas é permitido
    
    Returns
    -------
    bool
        Retorna True se o movimento for válido, False se for inválido.
    
    See Also
    --------
    _movimento_torre
        Verifica se a torre mover da origem ao destino é um movimento válido.
    _movimento_bispo
        Verifica se o bispo mover da origem ao destino é um movimento válido.
    _movimento_dama
        Verifica se a dama mover da origem ao destino é um movimento válido.
    _movimento_peao
        Verifica se o peao mover da origem ao destino é um movimento válido.
    movimento_cavalo
        Verifica se o movimento do cavalo é válido.
    movimento_rei
        Verifica se o movimento do rei é válido.
    """
    if peca in ["♜", "♖"]:
        return _movimento_torre(linha_origem, coluna_origem, linha_destino, coluna_destino, tabuleiro)
    elif peca in ["♝", "♗"]:
        return _movimento_bispo(linha_origem, coluna_origem, linha_destino, coluna_destino, tabuleiro)
    elif peca in ["♛", "♕"]:
        return _movimento_dama(linha_origem, coluna_origem, linha_destino, coluna_destino, tabuleiro)
    elif peca in ["♞", "♘"]:
        return movimento_cavalo((linha_origem, coluna_origem), (linha_destino, coluna_destino))
    elif peca in ["♚", "♔"]:
        return movimento_rei(tabuleiro, (linha_origem, coluna_origem), (linha_destino, coluna_destino), b_roque_c_l, p_roque_c_l)
    elif peca in ["♟", "♙"]:
        return _movimento_peao(linha_origem, coluna_origem, linha_destino, coluna_destino, peca, tabuleiro)
    return False

"""Módulo do integrante 1: criação, exibição e movimentação no tabuleiro.

Implementa as funções básicas de um tabuleiro de xadrez 8x8 em Python: criação do tabuleiro com as peças nas posições iniciais, exibição formatada no terminal, validação de posições e movimentação de peças.

Notes
-----
O tabuleiro é representado por uma lista de 8 listas, cada uma com 8 strings. Cada string é um caractere Unicode:

    - Peças pretas: ♜ ♞ ♝ ♛ ♚ ♟
    - Peças brancas: ♖ ♘ ♗ ♕ ♔ ♙
    - Casas vazias: ⬜ ou ⬛ (alternando como as cores do tabuleiro)

See Also
--------
    criar_tabuleiro: Cria o tabuleiro na posição inicial.
    mostrar_tabuleiro: Exibe o tabuleiro no terminal.
    posicao_valida: Verifica se uma posição está dentro dos limites.
    eh_peca_branca: Verifica se uma casa contém peça branca.
    eh_peca_preta: Verifica se uma casa contém peça preta.
    mover_peca: Move uma peça de uma casa para outra.
"""

from pecas_linha import caminho_livre
from turno import (controlar_turno, trocar_turno)
from capturas import mesma_cor
turno = "brancas"
jogo_ativo = True
b_roque_c_l = [True, True] #roque curto e longo das brancas
p_roque_c_l = [True, True] #roque curto e longo das pretas

def criar_tabuleiro() -> list[list[str]]:
    """Cria um tabuleiro 8x8 com as peças nas posições iniciais.

    Returns
    -------
    list[list[str]]
        Matriz 8x8 em que cada elemento é uma peça ou uma casa vazia.
    """

    tabuleiro = [
        ["♜", "♞", "♝", "♛", "♚", "♝", "♞", "♜"],
        ["♟", "♟", "♟", "♟", "♟", "♟", "♟", "♟"],
        ["⬜", "⬛", "⬜", "⬛", "⬜", "⬛", "⬜", "⬛"],
        ["⬛", "⬜", "⬛", "⬜", "⬛", "⬜", "⬛", "⬜"],
        ["⬜", "⬛", "⬜", "⬛", "⬜", "⬛", "⬜", "⬛"],
        ["⬛", "⬜", "⬛", "⬜", "⬛", "⬜", "⬛", "⬜"],
        ["♙", "♙", "♙", "♙", "♙", "♙", "♙", "♙"],
        ["♖", "♘", "♗", "♕", "♔", "♗", "♘", "♖"]
    ]

    return tabuleiro


def mostrar_tabuleiro(tabuleiro: list[list[str]]) -> None:
    """Exibe o tabuleiro.

    Parameters
    ----------
    tabuleiro : list[list[str]]
        Tabuleiro que será exibido.

    Returns
    -------
    None
        A função apenas imprime o tabuleiro e não retorna valor.
    """

    print("\n     a  b  c  d  e  f  g  h")
    print("    ‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾‾")
    
    for linha in range(1, 9):
        print(f"{8 - linha}|  ", end="")

        for coluna in range(1, 9):
            casa = tabuleiro[linha - 1][coluna - 1]

            if casa == "⬜" or casa == "⬛":
                print(f"{casa} ", end="")
            else:
                print(f"{casa}  ", end="")
        print()
    print()


def posicao_valida(linha: int, coluna: int) -> bool:
    """Verifica se a posição está dentro dos limites.
    
    Parameters
    ----------
    linha : int
        Linha da posição, de 1 a 8.
    coluna : int
        Coluna da posição, de 1 a 8 (1 = a, 8 = h).

    Returns
    -------
    bool
        Retorna True se a linha e a coluna estão entre 1 e 8, False se não estão.
    """

    return 1 <= linha <= 8 and 1 <= coluna <= 8


def eh_peca_branca(casa: int) -> bool:
    """Retorna True se a casa contém uma peça branca (♔ até ♙).

    Parameters
    ----------
    casa : str
        Conteúdo da casa do tabuleiro (peça ou casa vazia).

    Returns
    -------
    bool
        Retorna True se a casa contém uma peça branca (♔ até ♙), False se não contém.
    """
    return "♔" <= casa <= "♙"

def eh_peca_preta(casa: int) -> bool:
    """Retorna True se a casa contém uma peça preta (♔ até ♙).

    Parameters
    ----------
    casa : str
        Conteúdo da casa do tabuleiro (peça ou casa vazia).

    Returns
    -------
    bool
        Retorna True se a casa contém uma peça preta (♚ até ♟), False se não contém.
    """

    return "♔" <= casa <= "♟"


def mover_peca(tabuleiro: list[list[str]], linha_origem: int, coluna_origem: int, linha_destino: int, coluna_destino: int) -> bool:
    """Move uma peça da origem ao destino, se o movimento for permitido.

    Parameters
    ----------
    tabuleiro : list[list[str]]
        Tabuleiro onde a peça será movida. É modificado diretamente quando o movimento é válido.
    linha_origem : int
        Linha onde a peça está atualmente, de 1 a 8.
    coluna_origem : int
        Coluna onde a peça está atualmente, de 1 a 8.
    linha_destino : int
        Linha onde a peça quer chegar, de 1 a 8.
    coluna_destino : int
        Coluna onde a peça quer chegar, de 1 a 8.

    Returns
    -------
    bool
        Retorna True se o movimento for realizado, False se for inválido.
    """

    if not jogo_ativo:
        print("A partida já foi finalizada!")
        return False
    
    if not posicao_valida(linha_origem, coluna_origem):
        print("Posição de origem inválida!")
        return False

    if not posicao_valida(linha_destino, coluna_destino):
        print("Posição de destino inválida!")
        return False

    if linha_origem == linha_destino and coluna_origem == coluna_destino:
        print("Origem e destino são a mesma casa!")
        return False

    peca = tabuleiro[linha_origem - 1][coluna_origem - 1]
    alvo = tabuleiro[linha_destino - 1][coluna_destino - 1]

    if peca == "⬜" or peca == "⬛":
        print("Não há peça na posição de origem!")
        return False

    if eh_peca_branca(peca) and eh_peca_branca(alvo):
        print("Não é possível capturar uma peça da mesma cor!")
        return False

    if eh_peca_preta(peca) and eh_peca_preta(alvo):
        print("Não é possível capturar uma peça da mesma cor!")
        return False

    if caminho_livre(linha_origem, coluna_origem, linha_destino, coluna_destino, peca, tabuleiro, b_roque_c_l, p_roque_c_l):
        peca_capturada = tabuleiro[linha_destino][coluna_destino]

    tabuleiro[linha_origem - 1][coluna_origem - 1] = peca
    tabuleiro[linha_destino - 1][coluna_destino - 1] = alvo

    print("Peça movida com sucesso!")

    turno = trocar_turno(turno)

    # Verifica se algum rei foi capturado
    if peca_capturada == "♚":
        print("As brancas venceram!")
        jogo_ativo = False
        return True
        
    elif peca_capturada == "♔":
        print("As pretas venceram!")
        jogo_ativo = False
        return True
        
    # Verifica se o roque curto e longo ainda podem ser efetuados
    if peca == "♚":
        b_roque_c_l[0] = False
        b_roque_c_l[1] = False
    elif peca == "♜":
        if coluna_origem == 0:
            b_roque_c_l[1] = False
        elif coluna_origem == 7:
            b_roque_c_l[0] = False
    elif peca == "♔":
        p_roque_c_l[0] = False
        p_roque_c_l[1] = False
    elif peca == "♖":
        if coluna_origem == 0:
            p_roque_c_l[1] = False
        elif coluna_origem == 7:
            p_roque_c_l[0] = False
    return True


# Programa principal
if __name__ == "__main__":

    mostrar_tabuleiro(criar_tabuleiro())

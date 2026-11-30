from pecas_linha import caminho_livre
from turno import (controlar_turno, trocar_turno)
from capturas import mesma_cor
turno = "brancas"
jogo_ativo = True
b_roque_c_l = [True, True] #roque curto e longo das brancas
p_roque_c_l = [True, True] #roque curto e longo das pretas

def criar_tabuleiro():
    """Cria um tabuleiro 8x8 com as peças nas posições iniciais."""

    tabuleiro = [
        ["♜", "♞", "♝", "♛", "♚", "♝", "♞", "♜"],
        ["♟", "♟", "♟", "♟", "♟", "♟", "♟", "♟"],
        ["□", "■", "□", "■", "□", "■", "□", "■"],
        ["■", "□", "■", "□", "■", "□", "■", "□"],
        ["□", "■", "□", "■", "□", "■", "□", "■"],
        ["■", "□", "■", "□", "■", "□", "■", "□"],
        ["♙", "♙", "♙", "♙", "♙", "♙", "♙", "♙"],
        ["♖", "♘", "♗", "♕", "♔", "♗", "♘", "♖"]
    ]

    return tabuleiro


def mostrar_tabuleiro(tabuleiro):
    """Exibe o tabuleiro."""

    print("\n    a   b   c   d   e   f   g   h")

    for i in range(8):
        print(f"{8 - i}   ", end="")

        for j in range(8):
            print(tabuleiro[i][j], end="   ")

        print("")
    
    print()


def posicao_valida(linha, coluna):
    """Verifica se a posição está dentro dos limites."""

    return 0 <= linha < 8 and 0 <= coluna < 8


def mover_peca(tabuleiro, origem, destino):
    """Move uma peça de uma posição para outra."""

    global jogo_ativo, turno
    linha_origem, coluna_origem = origem
    linha_destino, coluna_destino = destino

    if not jogo_ativo:
        print("A partida já foi finalizada!")
        return False
    
    if not posicao_valida(linha_origem, coluna_origem):
        print("Posição de origem inválida!")
        return False

    if not posicao_valida(linha_destino, coluna_destino):
        print("Posição de destino inválida!")
        return False

    if tabuleiro[linha_origem][coluna_origem] in ["□", "■"]:
        print("Não existe peça na posição de origem!")
        return False

    if not controlar_turno(tabuleiro, linha_origem, coluna_origem, turno):
        print(f"Não é a vez das peças {turno}!")
        return False

    # Guarda a peça e a cor da casa de origem
    peca = tabuleiro[linha_origem][coluna_origem]
    casa_origem = "□" if (linha_origem + coluna_origem) % 2 == 0 else "■"

    # impede capturar peça da mesma cor (usa a mesma_cor do capturas.py)
    peca_destino = tabuleiro[linha_destino][coluna_destino]
    if mesma_cor(peca, peca_destino):
        print("Não pode capturar peça da mesma cor!")
        return False

    if caminho_livre(linha_origem, coluna_origem, linha_destino, coluna_destino, peca, tabuleiro, b_roque_c_l, p_roque_c_l):
        peca_capturada = tabuleiro[linha_destino][coluna_destino]

        # Move a peça
        tabuleiro[linha_destino][coluna_destino] = peca
        tabuleiro[linha_origem][coluna_origem] = casa_origem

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
    return False


# Programa principal
if __name__ == "__main__":

    tabuleiro = criar_tabuleiro()

    mostrar_tabuleiro(tabuleiro)

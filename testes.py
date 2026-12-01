"""Testes automatizados do projeto de xadrez.

Como executar (na pasta do projeto):

    python testes.py

Cada teste monta uma situação, chama uma função do projeto e compara o
resultado obtido com o esperado. No final, o programa mostra quantas
verificações passaram e quais falharam.
"""

from tabuleiro import criar_tabuleiro, posicao_valida
from pecas_linha import caminho_livre
from capturas import mesma_cor, captura_permitida, capturar_peca
from turno import controlar_turno, trocar_turno


# ---------------------------------------------------------------------------
# Funções auxiliares
# ---------------------------------------------------------------------------

def verificar(resultados, descricao, obtido, esperado):
    """Compara o resultado obtido com o esperado e registra a verificação.

    Mostra OK ou FALHOU na tela e guarda True ou False na lista resultados.
    """
    if obtido == esperado:
        print(f"  OK     {descricao}")
        resultados.append(True)
    else:
        print(f"  FALHOU {descricao} (esperado {esperado}, obtido {obtido})")
        resultados.append(False)


def tabuleiro_vazio():
    """Cria um tabuleiro 8x8 sem peças, só com as casas ⬜ e ⬛."""
    tabuleiro = []
    for linha in range(8):
        nova_linha = []
        for coluna in range(8):
            if (linha + coluna) % 2 == 0:
                nova_linha.append("⬜")
            else:
                nova_linha.append("⬛")
        tabuleiro.append(nova_linha)
    return tabuleiro


def copiar_tabuleiro(tabuleiro):
    """Devolve uma cópia do tabuleiro, para comparar antes e depois de uma jogada."""
    copia = []
    for linha in tabuleiro:
        copia.append(linha[:])
    return copia


def valido(linha_origem, coluna_origem, linha_destino, coluna_destino, peca, tabuleiro):
    """Atalho para caminho_livre, sem o roque (que não importa para estes testes)."""
    return caminho_livre(linha_origem, coluna_origem, linha_destino, coluna_destino,
                         peca, tabuleiro, [False, False], [False, False])


# ---------------------------------------------------------------------------
# Todas as peças
# ---------------------------------------------------------------------------

def testar_torre(resultados):
    print("\nTorre")
    t = tabuleiro_vazio()
    t[4][4] = "♖"
    verificar(resultados, "move para a esquerda", valido(4, 4, 4, 0, "♖", t), True)
    verificar(resultados, "move para a direita", valido(4, 4, 4, 7, "♖", t), True)
    verificar(resultados, "move para cima", valido(4, 4, 0, 4, "♖", t), True)
    verificar(resultados, "move para baixo", valido(4, 4, 7, 4, "♖", t), True)
    verificar(resultados, "não move na diagonal", valido(4, 4, 6, 6, "♖", t), False)
    verificar(resultados, "não move em L", valido(4, 4, 6, 5, "♖", t), False)
    verificar(resultados, "não fica parada", valido(4, 4, 4, 4, "♖", t), False)

    t = tabuleiro_vazio()
    t[0][0] = "♜"
    verificar(resultados, "torre preta também move", valido(0, 0, 0, 5, "♜", t), True)


def testar_bispo(resultados):
    print("\nBispo")
    t = tabuleiro_vazio()
    t[4][4] = "♗"
    verificar(resultados, "move para noroeste", valido(4, 4, 1, 1, "♗", t), True)
    verificar(resultados, "move para nordeste", valido(4, 4, 1, 7, "♗", t), True)
    verificar(resultados, "move para sudoeste", valido(4, 4, 7, 1, "♗", t), True)
    verificar(resultados, "move para sudeste", valido(4, 4, 7, 7, "♗", t), True)
    verificar(resultados, "não move em linha reta (horizontal)", valido(4, 4, 4, 7, "♗", t), False)
    verificar(resultados, "não move em linha reta (vertical)", valido(4, 4, 0, 4, "♗", t), False)
    verificar(resultados, "não fica parado", valido(4, 4, 4, 4, "♗", t), False)


def testar_dama(resultados):
    print("\nDama")
    t = tabuleiro_vazio()
    t[4][4] = "♕"
    verificar(resultados, "move em linha reta", valido(4, 4, 4, 0, "♕", t), True)
    verificar(resultados, "move na diagonal", valido(4, 4, 0, 0, "♕", t), True)
    verificar(resultados, "não move em L", valido(4, 4, 6, 5, "♕", t), False)
    verificar(resultados, "não fica parada", valido(4, 4, 4, 4, "♕", t), False)


def testar_cavalo(resultados):
    print("\nCavalo")
    t = tabuleiro_vazio()
    t[4][4] = "♘"
    verificar(resultados, "move em L (2 linhas, 1 coluna)", valido(4, 4, 6, 5, "♘", t), True)
    verificar(resultados, "move em L (1 linha, 2 colunas)", valido(4, 4, 5, 6, "♘", t), True)
    verificar(resultados, "move em L para cima", valido(4, 4, 2, 3, "♘", t), True)
    verificar(resultados, "não fica parado", valido(4, 4, 4, 4, "♘", t), False)
    verificar(resultados, "não move uma casa", valido(4, 4, 4, 5, "♘", t), False)
    verificar(resultados, "não move na diagonal", valido(4, 4, 6, 6, "♘", t), False)

    # No tabuleiro inicial o cavalo está cercado de peças e mesmo assim pode sair.
    t = criar_tabuleiro()
    verificar(resultados, "cavalo branco salta por cima das peças", valido(0, 1, 2, 2, "♘", t), True)
    verificar(resultados, "cavalo preto salta por cima das peças", valido(7, 6, 5, 5, "♞", t), True)


def testar_rei(resultados):
    print("\nRei")
    t = tabuleiro_vazio()
    t[4][4] = "♔"
    destinos = [(5, 5), (5, 4), (4, 5), (3, 3), (3, 4), (4, 3)]
    for destino in destinos:
        verificar(resultados, f"move uma casa para {destino}", valido(4, 4, destino[0], destino[1], "♔", t), True)
    verificar(resultados, "não fica parado", valido(4, 4, 4, 4, "♔", t), False)
    verificar(resultados, "não move duas casas", valido(4, 4, 6, 4, "♔", t), False)
    verificar(resultados, "não move duas casas na diagonal", valido(4, 4, 6, 6, "♔", t), False)

    t = tabuleiro_vazio()
    t[4][4] = "♔"
    verificar(resultados, "rei pelo caminho_livre: uma casa", valido(4, 4, 5, 5, "♔", t), True)
    verificar(resultados, "rei pelo caminho_livre: duas casas", valido(4, 4, 6, 4, "♔", t), False)


def testar_peao(resultados):
    print("\nPeão")
    t = criar_tabuleiro()
    verificar(resultados, "branco avança 1", valido(1, 0, 2, 0, "♙", t), True)
    verificar(resultados, "preto avança 1", valido(6, 0, 5, 0, "♟", t), True)
    verificar(resultados, "branco avança 2 na linha inicial", valido(1, 0, 3, 0, "♙", t), True)
    verificar(resultados, "preto avança 2 na linha inicial", valido(6, 0, 4, 0, "♟", t), True)
    verificar(resultados, "branco não anda 3 casas", valido(1, 0, 4, 0, "♙", t), False)
    verificar(resultados, "preto não anda 3 casas", valido(6, 0, 3, 0, "♟", t), False)
    verificar(resultados, "branco não anda na diagonal sem captura", valido(1, 0, 2, 1, "♙", t), False)

    t = tabuleiro_vazio()
    t[2][0] = "♙"
    t[5][0] = "♟"
    verificar(resultados, "branco que já saiu não avança 2", valido(2, 0, 4, 0, "♙", t), False)
    verificar(resultados, "preto que já saiu não avança 2", valido(5, 0, 3, 0, "♟", t), False)
    verificar(resultados, "branco não anda para trás", valido(2, 0, 1, 0, "♙", t), False)
    verificar(resultados, "preto não anda para trás", valido(5, 0, 6, 0, "♟", t), False)


# ---------------------------------------------------------------------------
# Capturas
# ---------------------------------------------------------------------------

def testar_mesma_cor(resultados):
    print("\nmesma_cor")
    verificar(resultados, "duas brancas", mesma_cor("♖", "♙"), True)
    verificar(resultados, "duas pretas", mesma_cor("♟", "♜"), True)
    verificar(resultados, "branca e preta", mesma_cor("♖", "♜"), False)
    verificar(resultados, "preta e branca", mesma_cor("♟", "♙"), False)
    verificar(resultados, "peça e casa vazia", mesma_cor("♖", "⬜"), False)
    verificar(resultados, "duas casas vazias", mesma_cor("⬜", "⬛"), False)


def testar_capturas(resultados):
    print("\nCapturas")

    # captura_permitida
    t = tabuleiro_vazio()
    t[4][0] = "♖"
    t[4][5] = "♟"
    verificar(resultados, "permite capturar peça adversária", captura_permitida(t, (4, 0), (4, 5)), True)

    t[4][5] = "♘"
    verificar(resultados, "não permite capturar peça da mesma cor", captura_permitida(t, (4, 0), (4, 5)), False)

    t[4][5] = "⬜"
    verificar(resultados, "casa vazia não é captura", captura_permitida(t, (4, 0), (4, 5)), False)

    verificar(resultados, "origem vazia não captura", captura_permitida(t, (3, 3), (4, 0)), False)
    verificar(resultados, "destino fora do tabuleiro", captura_permitida(t, (4, 0), (4, 8)), False)

    # capturar_peca: captura e atualização do tabuleiro
    t = tabuleiro_vazio()
    t[4][0] = "♖"
    t[4][5] = "♟"
    verificar(resultados, "torre captura peça preta", capturar_peca(t, (4, 0), (4, 5)), True)
    verificar(resultados, "a torre ocupa a casa capturada", t[4][5], "♖")
    verificar(resultados, "a casa de origem fica vazia", t[4][0] in ["⬜", "⬛"], True)

    t = tabuleiro_vazio()
    t[4][4] = "♝"
    t[6][6] = "♙"
    verificar(resultados, "bispo preto captura peça branca", capturar_peca(t, (4, 4), (6, 6)), True)
    verificar(resultados, "o bispo ocupa a casa capturada", t[6][6], "♝")

    # captura recusada não altera o tabuleiro
    t = tabuleiro_vazio()
    t[4][0] = "♖"
    t[4][5] = "♘"
    antes = copiar_tabuleiro(t)
    verificar(resultados, "captura da mesma cor é recusada", capturar_peca(t, (4, 0), (4, 5)), False)
    verificar(resultados, "tabuleiro não muda após captura recusada", t == antes, True)

    # captura do peão (na diagonal)
    t = tabuleiro_vazio()
    t[2][1] = "♙"
    t[3][2] = "♟"
    t[3][0] = "♞"
    verificar(resultados, "peão branco captura na diagonal direita", valido(2, 1, 3, 2, "♙", t), True)
    verificar(resultados, "peão branco captura na diagonal esquerda", valido(2, 1, 3, 0, "♙", t), True)

    t = tabuleiro_vazio()
    t[5][1] = "♟"
    t[4][2] = "♘"
    t[4][0] = "♙"
    verificar(resultados, "peão preto captura na diagonal direita", valido(5, 1, 4, 2, "♟", t), True)
    verificar(resultados, "peão preto captura na diagonal esquerda", valido(5, 1, 4, 0, "♟", t), True)

    t = tabuleiro_vazio()
    t[2][1] = "♙"
    t[3][2] = "♘"
    verificar(resultados, "peão branco não captura peça branca", valido(2, 1, 3, 2, "♙", t), False)

    t = tabuleiro_vazio()
    t[5][1] = "♟"
    t[4][2] = "♜"
    verificar(resultados, "peão preto não captura peça preta", valido(5, 1, 4, 2, "♟", t), False)

    t = tabuleiro_vazio()
    t[2][1] = "♙"
    verificar(resultados, "peão não anda na diagonal com a casa vazia", valido(2, 1, 3, 2, "♙", t), False)

    t = tabuleiro_vazio()
    t[2][1] = "♙"
    t[3][1] = "♟"
    verificar(resultados, "peão não captura para frente", valido(2, 1, 3, 1, "♙", t), False)

    t = tabuleiro_vazio()
    t[2][1] = "♙"
    t[1][2] = "♟"
    verificar(resultados, "peão não captura para trás", valido(2, 1, 1, 2, "♙", t), False)


# ---------------------------------------------------------------------------
# Obstruções
# ---------------------------------------------------------------------------

def testar_obstrucoes(resultados):
    print("\nObstruções")

    t = tabuleiro_vazio()
    t[4][0] = "♖"
    t[4][3] = "♙"
    verificar(resultados, "torre não atravessa peça (horizontal)", valido(4, 0, 4, 6, "♖", t), False)
    verificar(resultados, "torre anda até antes da peça", valido(4, 0, 4, 2, "♖", t), True)

    t = tabuleiro_vazio()
    t[7][0] = "♖"
    t[4][0] = "♟"
    verificar(resultados, "torre não atravessa peça (vertical)", valido(7, 0, 2, 0, "♖", t), False)

    t = tabuleiro_vazio()
    t[4][4] = "♗"
    t[5][5] = "♟"
    verificar(resultados, "bispo não atravessa peça", valido(4, 4, 7, 7, "♗", t), False)

    t = tabuleiro_vazio()
    t[4][4] = "♕"
    t[4][6] = "♙"
    t[2][2] = "♟"
    verificar(resultados, "dama não atravessa peça em linha reta", valido(4, 4, 4, 7, "♕", t), False)
    verificar(resultados, "dama não atravessa peça na diagonal", valido(4, 4, 0, 0, "♕", t), False)

    t = criar_tabuleiro()
    verificar(resultados, "torre inicial está bloqueada", valido(0, 0, 3, 0, "♖", t), False)
    verificar(resultados, "bispo inicial está bloqueado", valido(0, 2, 2, 4, "♗", t), False)
    verificar(resultados, "dama inicial está bloqueada", valido(0, 3, 3, 3, "♕", t), False)

    t = criar_tabuleiro()
    t[2][0] = "♟"
    verificar(resultados, "peão não pula peça na casa do meio", valido(1, 0, 3, 0, "♙", t), False)
    verificar(resultados, "peão não anda para cima de peça (1 casa)", valido(1, 0, 2, 0, "♙", t), False)

    t = criar_tabuleiro()
    t[3][0] = "♟"
    verificar(resultados, "peão não anda para cima de peça (2 casas)", valido(1, 0, 3, 0, "♙", t), False)


# ---------------------------------------------------------------------------
# Turnos
# ---------------------------------------------------------------------------

def testar_turnos(resultados):
    print("\nTurnos")
    t = criar_tabuleiro()
    verificar(resultados, "brancas jogam com peão branco", controlar_turno(t, 1, 0, "brancas"), True)
    verificar(resultados, "brancas jogam com rei branco", controlar_turno(t, 0, 4, "brancas"), True)
    verificar(resultados, "pretas jogam com peão preto", controlar_turno(t, 6, 0, "pretas"), True)
    verificar(resultados, "pretas jogam com dama preta", controlar_turno(t, 7, 3, "pretas"), True)
    verificar(resultados, "brancas não jogam com peça preta", controlar_turno(t, 6, 0, "brancas"), False)
    verificar(resultados, "pretas não jogam com peça branca", controlar_turno(t, 1, 0, "pretas"), False)
    verificar(resultados, "casa vazia na vez das brancas", controlar_turno(t, 4, 3, "brancas"), False)
    verificar(resultados, "casa vazia na vez das pretas", controlar_turno(t, 4, 3, "pretas"), False)

    verificar(resultados, "trocar_turno de brancas", trocar_turno("brancas"), "pretas")
    verificar(resultados, "trocar_turno de pretas", trocar_turno("pretas"), "brancas")

    turno = "brancas"
    esperado = ["pretas", "brancas", "pretas", "brancas"]
    for i in range(len(esperado)):
        turno = trocar_turno(turno)
        verificar(resultados, f"sequência de turnos, troca {i + 1}", turno, esperado[i])


def testar_turno_invalido(resultados):
    # try/except captura o erro que trocar_turno deve levantar para turno inválido.
    print("\nTurno inválido")
    try:
        trocar_turno("azul")
        levantou_erro = False
    except ValueError:
        levantou_erro = True
    verificar(resultados, "trocar_turno('azul') levanta ValueError", levantou_erro, True)


# ---------------------------------------------------------------------------
# Movimentos inválidos
# ---------------------------------------------------------------------------

def testar_movimentos_invalidos(resultados):
    print("\nMovimentos inválidos")

    verificar(resultados, "posição (1, 1) é válida", posicao_valida(1, 1), True)
    verificar(resultados, "posição (8, 8) é válida", posicao_valida(8, 8), True)
    verificar(resultados, "linha 0 é inválida", posicao_valida(0, 1), False)
    verificar(resultados, "coluna 9 é inválida", posicao_valida(1, 9), False)
    verificar(resultados, "posição (9, 9) é inválida", posicao_valida(9, 9), False)

    t = tabuleiro_vazio()
    t[4][4] = "♖"
    verificar(resultados, "torre na diagonal", valido(4, 4, 6, 6, "♖", t), False)
    t[4][4] = "♗"
    verificar(resultados, "bispo em linha reta", valido(4, 4, 4, 6, "♗", t), False)
    t[4][4] = "♞"
    verificar(resultados, "cavalo em linha reta", valido(4, 4, 4, 6, "♞", t), False)
    t[4][4] = "♔"
    verificar(resultados, "rei andando duas casas", valido(4, 4, 2, 4, "♔", t), False)
    t[4][4] = "♙"
    verificar(resultados, "peão em L", valido(4, 4, 2, 5, "♙", t), False)

    t = tabuleiro_vazio()
    verificar(resultados, "peça desconhecida é recusada", valido(4, 4, 5, 4, "X", t), False)
    verificar(resultados, "casa vazia como peça é recusada", valido(4, 4, 5, 4, "⬜", t), False)


# ---------------------------------------------------------------------------
# Execução
# ---------------------------------------------------------------------------

def executar_testes():
    resultados = []

    grupos = [
        testar_torre,
        testar_bispo,
        testar_dama,
        testar_cavalo,
        testar_rei,
        testar_peao,
        testar_mesma_cor,
        testar_capturas,
        testar_obstrucoes,
        testar_turnos,
        testar_turno_invalido,
        testar_movimentos_invalidos,
    ]

    for grupo in grupos:
        # Se uma função do projeto quebrar com um erro,
        # o grupo é marcado como falha e os demais continuam.
        try:
            grupo(resultados)
        except Exception as erro:
            print(f"  FALHOU {grupo.__name__} parou com o erro {type(erro).__name__}: {erro}")
            resultados.append(False)


    passaram = 0
    falharam = 0
    for i in resultados:
        if i == True:
            passaram += 1
        elif i == False:
            falharam += 1
    
    print(f"\nResultado: {passaram} verificações passaram e {falharam} falharam, de {len(resultados)}.")
    if falharam == 0:
        print("Todos os testes passaram!")


if __name__ == "__main__":
    executar_testes()

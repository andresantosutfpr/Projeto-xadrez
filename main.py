"""Arquivo principal do Projeto Xadrez (main.py).

Apenas importa e coordena as funções já existentes nos módulos do projeto
(`tabuleiro.py`, `turno.py`, `pecas_linha.py` e `capturas.py`), sem reescrever
a lógica das regras de xadrez.
"""

import tabuleiro as tab
from tabuleiro import (criar_tabuleiro, mostrar_tabuleiro, mover_peca, reiniciar_jogo, finalizar_jogo)
from turno import trocar_turno

def _interpretar_casa(texto: str) -> tuple[int, int] | None:
    """Converte notação simples (ex.: 'e2') para (linha, coluna) de 1 a 8."""
    
    texto = texto.strip().lower()
    if len(texto) == 2 and texto[0] in "abcdefgh" and texto[1] in "12345678":
        coluna = ord(texto[0]) - ord("a") + 1
        linha = int(texto[1])
        return linha, coluna
    return None


def _interpretar_jogada(entrada: str) -> tuple[int, int, int, int] | None:
    """Lê uma jogada no formato 'linha_o col_o linha_d col_d' (1 a 8) ou 'e2 e4'."""

    partes = entrada.strip().split()

    if len(partes) == 4:
        try:
            l_o, c_o, l_d, c_d = (int(p) for p in partes)
            return l_o, c_o, l_d, c_d
        except ValueError:
            return None

    if len(partes) == 2:
        origem = _interpretar_casa(partes[0])
        destino = _interpretar_casa(partes[1])
        if origem is not None and destino is not None:
            return origem[0], origem[1], destino[0], destino[1]

    return None


def _mostrar_ajuda() -> None:
    """Exibe legenda das peças e instruções de entrada."""

    print("\n--- AJUDA ---")
    print("Brancas (linhas 1 e 2): ♙ Peão | ♖ Torre | ♘ Cavalo | ♗ Bispo | ♕ Dama | ♔ Rei")
    print("Pretas  (linhas 7 e 8): ♟ Peão | ♜ Torre | ♞ Cavalo | ♝ Bispo | ♛ Dama | ♚ Rei")
    print("Colunas: 1=a, 2=b, 3=c, 4=d, 5=e, 6=f, 7=g, 8=h")
    print("\nComo jogar:")
    print("  • 4 números (linha_origem col_origem linha_destino col_destino): ex. 2 5 4 5")
    print("  • Notação de casas (origem destino): ex. e2 e4")
    print("  • Roque: mova o rei duas casas na direção da torre (ex.: 1 5 1 7 ou e1 g1)")
    print("\nComandos: ajuda | reiniciar | desistir | sair")
    print("-------------\n")


def jogar_partida() -> None:
    """Executa uma partida interativa usando as funções de tabuleiro.py e turno.py."""

    tabuleiro = criar_tabuleiro()
    reiniciar_jogo(tabuleiro)
    _mostrar_ajuda()
    mostrar_tabuleiro(tabuleiro)

    while True:
        if not tab.jogo_ativo:
            try:
                resp = input("Deseja jogar novamente? (s/n): ").strip().lower()
            except (EOFError, KeyboardInterrupt):
                print("\nVoltando ao menu...")
                return
            if resp == "s":
                reiniciar_jogo(tabuleiro)
                mostrar_tabuleiro(tabuleiro)
                continue
            return

        print(f"Vez das {tab.turno}.")
        try:
            entrada = input("Jogada (ex: 2 5 4 5 ou e2 e4 | ajuda / reiniciar / desistir / sair): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nPartida interrompida.")
            return

        cmd = entrada.lower()
        if cmd == "sair":
            return
        elif cmd == "ajuda":
            _mostrar_ajuda()
            continue
        elif cmd == "reiniciar":
            reiniciar_jogo(tabuleiro)
            mostrar_tabuleiro(tabuleiro)
            continue
        elif cmd == "desistir":
            finalizar_jogo(trocar_turno(tab.turno))
            continue

        jogada = _interpretar_jogada(entrada)
        if jogada is None:
            print("Entrada inválida! Use 'linha_o col_o linha_d col_d' (ex: 2 5 4 5) ou 'e2 e4'.")
            continue

        l_o, c_o, l_d, c_d = jogada
        if mover_peca(tabuleiro, l_o, c_o, l_d, c_d):
            mostrar_tabuleiro(tabuleiro)


if __name__ == "__main__":
    jogar_partida()

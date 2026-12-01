"""Módulo responsável pela execução da partida simulada de xadrez.

Realiza a criação do tabuleiro, a execução de uma sequência de jogadas
predefinidas, a alternância de turnos e a identificação do encerramento
da partida quando um dos reis é capturado.

Notes
-----
As jogadas são armazenadas em uma lista contendo a posição de origem,
a posição de destino e uma descrição do movimento.

O módulo utiliza as funções de outros módulos para controlar o tabuleiro,
validar os movimentos e alternar os turnos.

See Also
--------
tabuleiro
    Módulo responsável pela criação, exibição e movimentação das peças.
turno
    Módulo responsável pelo controle e alternância dos turnos.
"""
import sys
sys.stdout.reconfigure(encoding='utf-8') #Utilizado para puxar o encoding das peças e exibilas

from tabuleiro import criar_tabuleiro, mostrar_tabuleiro, mover_peca, finalizar_jogo
from turno import trocar_turno

def nome_casa(posicao):
    """Converte a notação de uma casa de xadrez para linha e coluna.

    Parameters
    ----------
    posicao : str
        Posição no formato de notação do xadrez, exemplo: "e2".

    Returns
    -------
    tuple[int, int]
        Retorna uma tupla contendo a linha e a coluna da posição,
        ambas com valores de 1 a 8.

    Examples
    --------
    >>> nome_casa("e2")
    (2, 5)
    """
    colunas = "abcdefgh"
    return int(posicao[1]), colunas.index(posicao[0]) + 1
  
def main():
    def main():
        """Executa uma partida simulada de xadrez.

        Cria o tabuleiro inicial e executa as jogadas armazenadas na lista,
        verificando se cada movimento é válido e realizando as capturas
        quando necessário.

        Durante a partida, alterna os turnos após cada jogada válida,
        mantém o turno quando uma jogada é inválida e encerra a simulação
        quando um dos reis é capturado.

        Returns
        -------
        None
            Não retorna nenhum valor. A função exibe as jogadas,
            mensagens e o estado do tabuleiro no terminal.

        See Also
        --------
        nome_casa
            Converte a notação de uma casa de xadrez para linha e coluna.
        criar_tabuleiro
            Cria o tabuleiro na posição inicial.
        mostrar_tabuleiro
            Exibe o tabuleiro no terminal.
        mover_peca
            Realiza e valida a movimentação das peças.
        trocar_turno
            Alterna o turno entre as peças brancas e pretas.
        """
    tabuleiro = criar_tabuleiro()
    turno = "brancas"
    
    # Cada jogada: (origem, destino, descrição)
    jogadas = [
        ("e2", "e4", "Peão avança duas casas"), #Jogada do peão(avanço de 2 casa)
        ("b8", "c6", "Cavalo pula para c6"), #Jogada do cavalo
        ("f1", "b5", "Bispo avança a diagonal para b5"), #Jogada do bispo
        ("e7", "e6", "Peão avança uma casa"), #Jogada do peão(avanço de 1 casa)
        ("b5", "c6", "Bispo captura o cavalo de c6"), #Jogada de captura
        ("a8", "a6", "Torre de a8 tenta atraveças o peão de a5"), #Jogada invalida de obstrução
        ("f8", "c5", "Bispo avança a diagonal para c5"),
        ("c6", "d7", "Bispo captura o peão de d7"),
        ("d8", "d7", "Dama captura o bispo em d7"),#Jogada da Dama
        ("h2", "h4", "Peão avança duas casas"),
        ("c5", "f2", "Bispo captura o peão de f2"),
        ("e1", "f2", "Rei captura o bispo de f2"),#Jogada do Rei
        ("d7", "c7", "Dama tenta ir para c7, uma casa com peça da mesma cor"),#Movimento invalido
        ("g8","f6","Cavalo pula para c6"), 
        ("d1","f1","Dama vai para f1"),
        ("e8","g8","Rei faz roque pequeno"),#Movimento de roque
        ("b1","a3","Cavalo pula para a3"),
        ("d7", "d4", "Dama avança para d4"),
        ("h1", "h3", "Torre avança para h3"),#Movimento da Torre 
        ("d4", "f2", "Dama captura o rei"),
    ]
    
    
    print("=" * 10 + " Partida Simulada " + "=" * 10)
    print("Tabuleiro inicial: ")
    mostrar_tabuleiro(tabuleiro)
    
    for origem, destino, descricao in jogadas:
        linha_origem, coluna_origem = nome_casa(origem)
        linha_destino, coluna_destino = nome_casa(destino)
        
        print("-" * 30)
        print(f"vez das {turno}:{descricao}.")
        print(f"jogada: {nome_casa(origem)} para {nome_casa(destino)}.")
        
        # Guarda o que há no destino antes da jogada, para saber se foi uma captura
        casa_destino = tabuleiro[linha_destino - 1][coluna_destino - 1]
        
        if mover_peca(tabuleiro, linha_origem, coluna_origem, linha_destino, coluna_destino):
            if casa_destino not in ["⬛", "⬜"]:
                print(f"peça capturada: {casa_destino}.")
                
            if casa_destino in ["♚", "♔"]:
                mostrar_tabuleiro(tabuleiro)
                break
            
            turno = trocar_turno(turno)
            print(f"Turno Trocado, agora é a vez das: {turno}.")
            mostrar_tabuleiro(tabuleiro)

        else:
            print(f"Jogada Invalida. Continua a vez das {turno}.")
    
    print("=" * 30)
    print("=" * 10 + " FIM da Partida Simulada " + "=" * 10)
    print(f"Tabuleiro final:")
    mostrar_tabuleiro(tabuleiro)

    
if __name__ == "__main__":
    main()
            
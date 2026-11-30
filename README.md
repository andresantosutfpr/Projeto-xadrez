# Projeto Xadrez
 
Projeto Integrador de Lógica de Programação: um sistema de simulação de xadrez em Python, feito em equipe, usando funções, matrizes, validação de regras e modularização.
 
O sistema cria um tabuleiro virtual 8x8, valida o movimento de todas as peças, impede que peças atravessem outras, permite capturas apenas de peças adversárias, controla os turnos e atualiza o tabuleiro a cada jogada.
 
## Funcionalidades
 
- Tabuleiro virtual 8x8 com todas as peças nas posições iniciais
- Movimentos de torre, bispo, dama, cavalo, rei e peão
- Verificação dos limites do tabuleiro
- Verificação de obstrução (torre, bispo, dama e peão não atravessam peças)
- Captura de peças adversárias, com bloqueio de captura de peça da mesma cor
- Controle de turnos (brancas e pretas se alternam)
- Fim de partida quando um rei é capturado
- Testes automatizados
- Simulação de uma partida com múltiplas jogadas
## Como o tabuleiro é representado
 
O tabuleiro é uma matriz 8x8 . As casas vazias guardam `⬜` ou `⬛`, que são as cores das casas, e não existe um valor `None`.
 
| Peça | Brancas | Pretas |
|---|---|---|
| Peão | ♙ | ♟ |
| Torre | ♖ | ♜ |
| Cavalo | ♘ | ♞ |
| Bispo | ♗ | ♝ |
| Dama | ♕ | ♛ |
| Rei | ♔ | ♚ |
 
!! Atenção: os símbolos ♙ ♖ ♘ ♗ ♕ ♔ (só com contorno) são as peças **brancas**, e ♟ ♜ ♞ ♝ ♛ ♚ (preenchidos) são as **pretas**. Em editores e terminais com tema escuro a aparência pode parecer invertida, mas o que vale para o código é esta tabela.
 
**Posições e direção de movimento**
 
- Nas funções do `tabuleiro.py` (`posicao_valida` e `mover_peca`), linhas e colunas vão de **1 a 8**. A linha 1 é a base do tabuleiro (brancas) e a linha 8 é o topo (pretas). A coluna 1 é `a` e a coluna 8 é `h`. Exemplo: `e2` é linha 2, coluna 5, e `e4` é linha 4, coluna 5.
- Dentro da matriz e nos módulos `pecas_linha.py`, `capturas.py` e `turno.py`, os índices vão de **0 a 7**. A `mover_peca` subtrai 1 das posições antes de chamar esses módulos, então `e2` vira `(1, 4)`.
- As **brancas** começam nas linhas 0 e 1 da matriz e **sobem** (a linha aumenta). As **pretas** começam nas linhas 6 e 7 e **descem** (a linha diminui).
- O turno é sempre a string `"brancas"` ou `"pretas"`.
## Estrutura do projeto
 
```
Projeto-xadrez/
├── main.py          # partida simulada com 10 ou mais jogadas
├── tabuleiro.py     # tabuleiro, exibição e execução das jogadas
├── pecas_linha.py   # movimento de torre, bispo, dama e peão
├── capturas.py      # movimento de rei e cavalo, sistema de capturas
├── turno.py         # controle e troca de turnos
├── testes.py        # testes automatizados
├── README.md
└── relatorio.pdf
```
 
## Como executar
 
É necessário Python 3.10 ou superior. Todos os arquivos devem ficar na mesma pasta, e os comandos abaixo são executados nela.
 
```
python main.py        # executa a partida simulada
python testes.py      # executa os testes automatizados
python tabuleiro.py   # mostra apenas o tabuleiro inicial
```
 
## Módulos
 
### `tabuleiro.py`
 
| Função | O que faz |
|---|---|
| `criar_tabuleiro()` | Cria o tabuleiro 8x8 com as peças nas posições iniciais. |
| `mostrar_tabuleiro(tabuleiro)` | Exibe o tabuleiro com as colunas `1` a `8` e as linhas `8` a `1`. |
| `posicao_valida(linha, coluna)` | Retorna `True` se a posição estiver dentro dos limites (1 a 8). |
| `mover_peca(tabuleiro, linha_origem, coluna_origem, linha_destino, coluna_destino)` | Valida e executa uma jogada, com posições de 1 a 8. Retorna `True` se a peça foi movida e `False` se a jogada for inválida. |
 
**O que o `mover_peca` verifica, nesta ordem**
 
1. A partida ainda está ativa.
2. A origem e o destino estão dentro do tabuleiro.
3. A peça da origem é do jogador da vez (`controlar_turno`). Uma casa vazia também é recusada nesta etapa.
4. A origem e o destino não são a mesma casa.
5. O destino não tem peça da mesma cor (`mesma_cor`).
6. O movimento é válido para aquela peça e o caminho está livre (`caminho_livre`).
Se tudo estiver certo, a peça é movida, a casa de origem volta a ser uma casa vazia com a cor correta, o turno é trocado (a própria `mover_peca` faz isso) e, se a peça capturada era um rei, a partida termina. Os indicadores de roque também são atualizados: eles são desabilitados quando o rei ou a torre se move, ou quando a torre é capturada. Em qualquer jogada inválida, o tabuleiro não é alterado e uma mensagem explica o motivo.
 
O `tabuleiro.py` guarda o estado da partida em variáveis globais: `turno`, `jogo_ativo`, `b_roque_c_l` e `p_roque_c_l`.
 
### `pecas_linha.py`
 
A única função pública é `caminho_livre(...)`, que recebe a peça e chama a validação certa. O restante é interno ao módulo.
 
| Função | Visibilidade | O que faz |
|---|---|---|
| `caminho_livre(linha_origem, coluna_origem, linha_destino, coluna_destino, peca, tabuleiro, b_roque_c_l, p_roque_c_l)` | pública | Verifica se o movimento da peça é válido, sem atravessar outras peças. |
| `_movimento_torre(...)` | interna | Valida o movimento da torre. |
| `_movimento_bispo(...)` | interna | Valida o movimento do bispo. |
| `_movimento_dama(...)` | interna | Reaproveita as regras da torre e do bispo. |
| `_movimento_peao(...)` | interna | Valida o movimento do peão. |
 
Constantes de módulo, somente leitura: `_PERMITIDOS` (casas vazias `⬛` e `⬜`) e as listas de peças brancas e pretas, usadas na captura do peão.
 
### `capturas.py`
 
| Função | O que faz |
|---|---|
| `movimento_rei(origem, destino, b_roque_c_l, p_roque_c_l)` | Valida o movimento do rei. |
| `movimento_cavalo(origem, destino)` | Valida o movimento em "L" do cavalo. |
| `mesma_cor(peca1, peca2)` | Retorna `True` se as duas peças forem da mesma cor. Casa vazia retorna `False`. |
| `captura_permitida(tabuleiro, origem, destino)` | Retorna `True` somente se o destino tiver uma peça adversária. |
| `capturar_peca(tabuleiro, origem, destino)` | Executa a captura e atualiza o tabuleiro. Se a captura não for permitida, o tabuleiro não muda. |
 
### `turno.py`
 
| Função | O que faz |
|---|---|
| `controlar_turno(tabuleiro, linha_origem, coluna_origem, turno)` | Retorna `True` se a peça da origem for do jogador da vez, e `False` se for do adversário ou se a casa estiver vazia. |
| `trocar_turno(turno)` | Devolve o turno seguinte (`"brancas"` ↔ `"pretas"`) e levanta `ValueError` se o valor for inválido. |
 
## Regras implementadas
 
| Peça | Regra |
|---|---|
| Torre | Linhas e colunas, qualquer distância, sem atravessar peças. |
| Bispo | Diagonais, qualquer distância, sem atravessar peças. |
| Dama | Combina torre e bispo, sem atravessar peças. |
| Cavalo | Movimento em "L" (duas casas e uma). Pode saltar sobre outras peças. |
| Rei | Uma casa em qualquer direção. Também aceita o movimento de duas casas do roque enquanto ele estiver habilitado (a torre não é movida, veja as limitações). |
| Peão | Veja abaixo. |
 
**Peão**
 
- Avança uma casa, se o destino estiver vazio.
- Avança duas casas apenas a partir da linha inicial (linha 1 da matriz para as brancas e linha 6 para as pretas), com a casa do meio e o destino vazios.
- Captura na diagonal, uma casa à frente, apenas se houver peça adversária.
- Não captura para frente e não anda para trás.
**Captura**
 
- Só é permitido capturar peça adversária. Capturar peça da mesma cor é recusado.
- A peça que captura ocupa a casa do destino, e a casa de origem volta a ser uma casa vazia.
## Como os módulos se conectam
 
```
tabuleiro.py ──► pecas_linha.py ──► capturas.py
     │
     ├──────────► turno.py
     └──────────► capturas.py
```
 
Cada seta é um `import`. As dependências vão sempre em um sentido, sem importação circular, e `capturas.py` e `turno.py` não importam nenhum outro módulo do projeto.
 
## Testes
 
Os testes ficam em `testes.py` e usam apenas funções do próprio projeto. Cada teste monta uma situação, chama uma função e compara o resultado com o esperado, mostrando `OK` ou `FALHOU` na tela. No final, o programa informa quantas verificações passaram. Eles cobrem:
 
- **Todas as peças:** movimentos válidos e inválidos de torre, bispo, dama, cavalo, rei e peão, nas duas cores.
- **Capturas:** captura de peças adversárias, atualização do tabuleiro, captura do peão (diagonal, e nunca para frente ou para trás) e recusa de captura da mesma cor.
- **Obstruções:** torre, bispo, dama e peão sem atravessar peças.
- **Turnos:** peça da vez, peça do adversário, casa vazia, sequência de trocas e erro para turno inválido.
- **Movimentos inválidos:** casa de origem vazia, posições fora do tabuleiro e jogadas que não devem alterar o tabuleiro.
Cada teste cria o seu próprio tabuleiro, então um teste nunca depende do resultado de outro. Para executar:
 
```
python testes.py
```
 
## Decisões de design
 
- **Peão em `pecas_linha.py`:** o professor autorizou reunir todas as peças nesse módulo, então o movimento do peão fica ali, atrás do `caminho_livre`.
- **Constantes de módulo só de leitura:** `_PERMITIDOS` e as listas de peças por cor nunca são alteradas durante a execução.
- **Estado da partida no `tabuleiro.py`:** o turno, o fim da partida e os indicadores de roque ficam em variáveis globais, para a `mover_peca` conseguir validar a vez, trocar o turno e encerrar a partida sozinha.
- **Módulos independentes:** `turno.py` e `pecas_linha.py` mantêm as próprias constantes de casas vazias em vez de importá-las de outro módulo, para não depender de nomes privados dos colegas.
- **Validação em um só lugar:** `mover_peca` concentra todas as verificações de uma jogada, e as funções de cada peça só dizem se o movimento é válido.
- **Documentação:** as funções usam docstrings no estilo numpy.
## Limitações conhecidas
 
- Não há verificação de xeque nem de xeque-mate. A partida termina quando um rei é capturado.
- Não há promoção do peão nem *en passant*.

## Equipe
 
| Integrante | Responsabilidade |
|---|---|
| Yuki | `tabuleiro.py` (tabuleiro e execução das jogadas) |
| Luiz Gustavo | `pecas_linha.py` (torre, bispo, dama) e o roque |
| Danilo | `capturas.py` (rei, cavalo e sistema de capturas) |
| André | `turno.py`, movimento do peão, testes, README e relatório |
 
 
 

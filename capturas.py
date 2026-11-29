def movimento_rei(origem, destino, b_roque_c_l, p_roque_c_l): 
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
    else:
        return False


if __name__ == "__main__":
    print(movimento_rei((4,4), (5,5)))
    print(movimento_rei((4,4), (6,4)))
    print(movimento_rei((4,4), (4,4)))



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

if __name__ == "__main__":
    print(movimento_cavalo((4,4), (6,5)))
    print(movimento_cavalo((4,4), (5,6)))
    print(movimento_cavalo((4,4), (4,4)))
    print(movimento_cavalo((4,7), (4,8)))

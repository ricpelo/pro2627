def enteros_cubiertos(lista: list[tuple[int, int]]) -> int:
    """
    >>> enteros_cubiertos([(80, 81), (1, 2), (9, 11)])
    7
    >>> enteros_cubiertos([(3, 6), (4, 6), (5, 6)])
    4
    >>> enteros_cubiertos([(1, 2), (1, 2)])
    2
    """
    vistos = []
    i = 0
    while i < len(lista):
        inf, sup = lista[i]
        while inf <= sup:
            if inf not in vistos:
                vistos.append(inf)
            inf += 1
        i += 1
    return len(vistos)

def particiones_crecientes(xs: list[int]) -> list[list[int]]:
    """
    Recibe una lista de enteros y la divide en una lista de sublistas,
    donde cada sublista sea una secuencia estrictamente creciente máxima.
    
    >>> particiones_crecientes([1, 2, 3, 1, 2, 0, 5])
    [[1, 2, 3], [1, 2], [0, 5]]
    >>> particiones_crecientes([])
    []
    """
    if xs == []:
        return []
    res: list[list[int]] = []
    elem: list[int] = [xs[0]]
    i = 1
    while i < len(xs):
        if xs[i] > xs[i - 1]:
            elem.append(xs[i])
        else:
            res.append(elem)
            elem = [xs[i]]
        i += 1
    res.append(elem)
    return res

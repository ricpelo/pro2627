def suma2(lista: list[int], total: int) -> list[int]:
    """
    Busca dos números en la lista que sumen el total.
    
    >>> suma2([1, 2, 3], 5)
    [2, 3]
    >>> suma2([4, 10, 8], 12)
    [4, 8]
    >>> suma2([4, 10, 8], 24)
    []
    """
    i = 0
    while i < len(lista):
        if total - lista[i] in lista[i + 1:]:
            return [lista[i], total - lista[i]]
        i += 1
    return []

def evaluar_posfija(expresion: str) -> int:
    """
    >>> evaluar_posfija("3 4 + 2 *")
    14
    >>> evaluar_posfija("10 3 - 4 *")
    28
    >>> evaluar_posfija("5 1 2 + 4 * + 3 -")
    14
    """
    pila: list[int|str] = []
    exp: list[str] = expresion.split()
    i = 0
    while i < len(exp):
        token = exp[i]
        if token in ('+', '-', '*'):
            op1, op2 = pila.pop(), pila.pop()
            match token:
                case '+':
                    res = op2 + op1
                case '-':
                    res = op2 - op1
                case '*':
                    res = op2 * op1
        else:
            res = int(token)
        pila.append(res)
        i += 1
    return pila[-1]


def mezclar_ordenadas(lst1: list[int], lst2: list[int]) -> list[int]:
    """
    >>> mezclar_ordenadas([1, 4, 5, 7], [2, 3, 6])
    [1, 2, 3, 4, 5, 6, 7]
    >>> mezclar_ordenadas([1, 4, 4], [2, 4, 8])
    [1, 2, 4, 4, 4, 8]
    >>> mezclar_ordenadas([], [2, 5])
    [2, 5]
    """
    if lst1 == []:
        return lst2[:]
    if lst2 == []:
        return lst1[:]
    if lst1[0] <= lst2[0]:
        return [lst1[0]] + mezclar_ordenadas(lst1[1:], lst2)
    return [lst2[0]] + mezclar_ordenadas(lst1, lst2[1:])


def rotar(lista: list, k: int) -> list:
    """
    >>> rotar([1, 2, 3, 4, 5], 2)
    [4, 5, 1, 2, 3]
    >>> rotar([1, 2, 3, 4, 5], -1)
    [2, 3, 4, 5, 1]
    >>> rotar([], 3)
    []
    """
    if lista == []:
        return []
    res = lista[:]
    if k > 0:
        saca, mete = -1, 0
    else:
        saca, mete = 0, len(lista)
    i = 0
    while i < abs(k):
        e = res.pop(saca)
        res.insert(mete, e)
        i += 1
    return res


def es_alternante(secuencia: list[int]) -> bool:
    """
    >>> es_alternante([4, 5, 6, 7])
    True
    >>> es_alternante([4, 6, 7])
    False
    >>> es_alternante([10])
    True
    >>> es_alternante([])
    True
    """
    if len(secuencia) <= 1:
        return True
    if secuencia[0] % 2 == secuencia[1] % 2:
        return False
    return es_alternante(secuencia[1:])

    

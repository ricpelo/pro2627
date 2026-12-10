def es_palindromo(lista: list) -> bool:
    """
    Comprueba si una lista es un palíndromo.
    
    >>> es_palindromo([1, 2, 3, 2, 1])
    True
    >>> es_palindromo(['a', 'b', 'b', 'a'])
    True
    >>> es_palindromo([1, 2, 3, 4])
    False
    >>> es_palindromo([])
    True
    """
    if lista == []:
        return True
    if lista[0] != lista[-1]:
        return False
    return es_palindromo(lista[1:-1])


def clasificar_notas(estudiantes: list[tuple[str, float]]) -> list[tuple[str, list[str]]]:
    """
    >>> clasificar_notas([("Ana", 9.5), ("Luis", 4.8), ("Marta", 8.2), ("Pedro", 4.0), ("Juan", 9.0)])
    [('Susp', ['Luis', 'Pedro']), ('Aprob', ['Marta']), ('Sob', ['Ana', 'Juan'])]
    """
    susp, aprob, sob = [], [], []
    i = 0
    while i < len(estudiantes):
        nombre, nota = estudiantes[i]
        if nota < 5.0:
            susp.append(nombre)
        elif nota < 9.0:
            aprob.append(nombre)
        else:
            sob.append(nombre)
        i += 1
    return [('Susp', susp), ('Aprob', aprob), ('Sob', sob)]


def son_anagramas(palabra1: str, palabra2: str) -> bool:
    """
    >>> son_anagramas("Roma", "Amor")
    True
    >>> son_anagramas("La frase", "Falsa re")
    True
    >>> son_anagramas("Python", "Java")
    False
    """
    palabra1 = sorted(list(''.join(palabra1.lower().split())))
    palabra2 = sorted(list(''.join(palabra2.lower().split())))
    return palabra1 == palabra2


def es_triangular_superior(matriz: list[list[int]]) -> bool:
    """
    >>> es_triangular_superior([[1, 2, 3], [0, 5, 6], [0, 0, 9]])
    True
    >>> es_triangular_superior([[1, 2, 3], [4, 5, 6], [0, 0, 9]])
    False
    >>> es_triangular_superior([[5]])
    True
    """
    i = 0
    while i < len(matriz):
        j = 0
        while j < len(matriz[i]):
            if i == j:
                break
            if matriz[i][j] != 0:
                return False
            j += 1
        i += 1
    return True

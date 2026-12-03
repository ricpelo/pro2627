def interpretar_codigos(codigos: list[str]) -> list[int]:
    """
    >>> interpretar_codigos(["SUMA:10", "RESTA:4", "DOBLE:7"])
    [11, 3, 14]
    """
    res = []
    i = 0
    while i < len(codigos):
        accion, valor = codigos[i].split(':')
        valor = int(valor)
        match accion:
            case 'SUMA':
                valor += 1
            case 'RESTA':
                valor -= 1
            case 'DOBLE':
                valor *= 2
        res.append(valor)
        i += 1
    return res
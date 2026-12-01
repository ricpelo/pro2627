"""
10. Escribir una función

calcular_nota_final(peso_examen, *notas_practicas, penalizacion=0)

que reciba:
- peso_examen: un float entre 0.0 y 1.0
               (por ejemplo, 0.6 representa el 60 % de la nota).
- *notas_practicas: una cantidad variable de notas numéricas (entre 0 y 10).
                    La última nota recibida en *notas_practicas corresponde
                    siempre a la nota del examen, y las anteriores a las
                    prácticas.
- penalizacion: parámetro opcional por palabra clave (por defecto vale 0)
                que se resta directamente a la nota calculada.

Condiciones de evaluación:
- Si no se pasa al menos una práctica y un examen (es decir, menos de 2
  notas en total), debe lanzar un ValueError con el mensaje de error
  "Faltan notas para calcular".
- La nota final nunca puede ser menor que 0.0 ni mayor que 10.0, redondeada
  a 2 decimales.
"""

def calcular_nota_final(peso_examen, *notas_practicas, penalizacion=0) -> float:
    """
    Calcula la nota final a partir de notas de prácticas y examen.
    
    >>> calcular_nota_final(0.5, 2.0, 4.0, 9.0)
    6.0
    """
    if len(notas_practicas) < 2:
        raise ValueError('Faltan notas para calcular')
    nota_examen = peso_examen * notas_practicas[-1]
    practicas = notas_practicas[:-1]
    peso_practica = 1.0 - peso_examen
    nota_practicas = sum(practicas) * peso_practica / len(practicas)
    return round(nota_practicas + nota_examen - penalizacion, 2)

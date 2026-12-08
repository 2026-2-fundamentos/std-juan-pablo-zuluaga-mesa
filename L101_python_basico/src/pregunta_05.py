from ._datos import leer_registros


def pregunta_05():
    """
    Para cada letra de la primera columna (`letter`), encuentre el valor
    máximo y el valor mínimo de la segunda columna (`value`). Retorne una lista
    de tuplas `(letra, máximo, mínimo)` ordenada alfabéticamente por la letra.

    Ejemplo del formato de la respuesta:

        [("A", 9, 2), ("B", 9, 1), ...]
    """

    valores = {}
    for registro in leer_registros():
        valores.setdefault(registro["letter"], []).append(registro["value"])
    return [(letra, max(lista), min(lista)) for letra, lista in sorted(valores.items())]

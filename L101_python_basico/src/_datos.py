"""Lectura compartida de data/data.csv.gz para las preguntas de este laboratorio."""

import csv
import gzip


def leer_registros(ruta="data/data.csv.gz"):
    """Retorna una lista de registros con los campos ya convertidos:

    letter (str), value (int), date (str), codes (list[str]), metrics (dict[str, int])
    """
    registros = []
    with gzip.open(ruta, "rt", encoding="utf-8", newline="") as archivo:
        for fila in csv.reader(archivo, delimiter="\t"):
            letra, valor, fecha, codigos, metricas = fila
            registros.append(
                {
                    "letter": letra,
                    "value": int(valor),
                    "date": fecha,
                    "codes": codigos.split(","),
                    "metrics": {
                        clave: int(numero)
                        for clave, numero in (par.split(":") for par in metricas.split(","))
                    },
                }
            )
    return registros

from pathlib import Path

import pandas as pd

TEXT_COLUMNS = ["sexo", "tipo_de_emprendimiento", "idea_negocio", "barrio", "línea_credito"]


def pregunta_01():
    """
    El archivo `data/solicitudes_de_credito.csv.gz` contiene las solicitudes de
    un programa de crédito, pero llegó sucio: tiene una columna de índice que
    no pertenece a los datos, registros duplicados, registros incompletos y
    valores que representan lo mismo escritos de formas distintas en los
    campos de texto, las fechas, el estrato y el monto.

    Su tarea es limpiarlo y guardar el resultado en
    `submission/solicitudes_de_credito.csv`, usando punto y coma (`;`) como
    separador y sin el índice de Pandas.

    El archivo limpio debe cumplir lo siguiente:

    - Contiene solamente las nueve columnas `sexo`, `tipo_de_emprendimiento`,
      `idea_negocio`, `barrio`, `estrato`, `comuna_ciudadano`,
      `fecha_de_beneficio`, `monto_del_credito` y `línea_credito`, en ese
      orden.
    - Los campos de texto están en minúsculas y sus palabras separadas por
      espacios.
    - `estrato` y `monto_del_credito` son números enteros, sin símbolos ni
      separadores de miles.
    - Todas las fechas de `fecha_de_beneficio` usan un mismo formato, por
      ejemplo `AAAA-MM-DD`.
    - No hay registros incompletos. La única excepción es
      `comuna_ciudadano`: sus valores faltantes son parte de los datos
      originales y deben conservarse.
    - No hay registros duplicados.

    Ejemplo del formato del archivo:

        sexo;tipo_de_emprendimiento;idea_negocio;barrio;estrato;...
        femenino;comercio;almacen de ropa en;los cerros el vergel;2;...
        ...
    """

    df = pd.read_csv(
        "data/solicitudes_de_credito.csv.gz",
        sep=";",
        index_col=0,  # la primera columna es un índice que no pertenece a los datos
    )

    # Texto: minúsculas, guiones y guiones bajos como espacios, un solo espacio entre palabras.
    for column in TEXT_COLUMNS:
        df[column] = (
            df[column]
            .str.lower()
            .str.replace(r"[-_]", " ", regex=True)
            .str.replace(r"\s+", " ", regex=True)
            .str.strip()
            .replace("", pd.NA)
        )

    df["estrato"] = pd.to_numeric(df["estrato"]).astype("Int64")
    df["comuna_ciudadano"] = pd.to_numeric(df["comuna_ciudadano"]).astype("Int64")

    # Monto: "$ 7,000,000.00" -> 7000000
    df["monto_del_credito"] = (
        df["monto_del_credito"]
        .astype(str)
        .str.replace(r"[$,\s]", "", regex=True)
        .str.replace(r"\.00$", "", regex=True)
        .pipe(pd.to_numeric)
        .astype("Int64")
    )

    # Fechas: vienen como DD/MM/AAAA o AAAA/MM/DD; todas quedan como AAAA-MM-DD.
    fecha = df["fecha_de_beneficio"].astype(str).str.strip()
    df["fecha_de_beneficio"] = pd.to_datetime(fecha, format="%d/%m/%Y", errors="coerce").fillna(
        pd.to_datetime(fecha, format="%Y/%m/%d", errors="coerce")
    ).dt.strftime("%Y-%m-%d")

    # Registros incompletos (salvo comuna_ciudadano, cuyos faltantes son válidos) y duplicados.
    df = df.dropna(subset=[c for c in df.columns if c != "comuna_ciudadano"])
    df = df.drop_duplicates()

    salida = Path("submission")
    salida.mkdir(parents=True, exist_ok=True)
    df.to_csv(salida / "solicitudes_de_credito.csv", sep=";", index=False)

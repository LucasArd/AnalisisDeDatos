from zipfile import ZipFile

import pandas as pd


ZIP = "EPH_usu_3_Trim_2024_txt.zip"
ARCHIVO_HOGAR = "EPH_usu_3_Trim_2024_txt/usu_hogar_T324.txt"
ARCHIVO_INDIVIDUAL = "EPH_usu_3_Trim_2024_txt/usu_individual_T324.txt"


def leer_base(nombre_archivo: str) -> pd.DataFrame:
    # Abre el zip y lee uno de los archivos .txt que hay adentro.
    with ZipFile(ZIP) as archivo_zip:
        with archivo_zip.open(nombre_archivo) as archivo_txt:
            df = pd.read_csv(archivo_txt, sep=";", encoding="latin-1", low_memory=False)
    return df


def mostrar_resumen(nombre_base: str, df: pd.DataFrame, clave: list[str]) -> None:
    print(f"\nBASE: {nombre_base}")
    print(f"Cantidad de filas: {df.shape[0]}")
    print(f"Cantidad de columnas: {df.shape[1]}")

    print("\nTipos de columnas:")
    print(df.dtypes.value_counts())

    print("\nPosible indice:")
    if df["CODUSU"].is_unique:
        print("La columna CODUSU podria usarse como indice.")
    else:
        print("CODUSU sola no alcanza como indice.")

    if not df.duplicated(subset=clave).any():
        print(f"La combinacion {clave} identifica cada fila.")
    else:
        print(f"La combinacion {clave} no identifica cada fila.")


def main() -> None:
    print("Analisis de la EPH - 3er trimestre de 2024")
    print(f"Archivo usado: {ZIP}")

    df_hogar = leer_base(ARCHIVO_HOGAR)
    mostrar_resumen("HOGAR", df_hogar, ["CODUSU", "NRO_HOGAR"])

    df_individual = leer_base(ARCHIVO_INDIVIDUAL)
    mostrar_resumen("INDIVIDUAL", df_individual, ["CODUSU", "NRO_HOGAR", "COMPONENTE"])


if __name__ == "__main__":
    main()

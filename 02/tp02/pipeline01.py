#!/usr/bin/env python3
"""Combine two Excel .xls files into one JSON array."""

import argparse
from pathlib import Path

import pandas as pd


OUTPUT_FILE = Path("resultado.json")


def main():
    parser = argparse.ArgumentParser(
        description="Combina las filas de dos archivos .xls en resultado.json."
    )
    parser.add_argument("archivo1", help="Primer archivo .xls")
    parser.add_argument("archivo2", help="Segundo archivo .xls")
    args = parser.parse_args()

    archivos = [Path(args.archivo1), Path(args.archivo2)]
    for archivo in archivos:
        if archivo.suffix.lower() != ".xls":
            parser.error("los dos argumentos deben ser archivos .xls")
        if not archivo.is_file():
            parser.error("no se encontro el archivo: {}".format(archivo))

    tablas = [pd.read_excel(archivo) for archivo in archivos]
    combinado = pd.concat(tablas, ignore_index=True, sort=False)
    combinado.to_json(
        OUTPUT_FILE,
        orient="records",
        force_ascii=False,
        date_format="iso",
        indent=2,
    )

    print("JSON generado: {}".format(OUTPUT_FILE.resolve()))


if __name__ == "__main__":
    main()
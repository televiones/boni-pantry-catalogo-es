#!/usr/bin/env python3
"""Genera productos-es.tsv.gz a partir de la exportación CSV de Open Food Facts.

Uso:
  curl -sSL https://static.openfoodfacts.org/data/en.openfoodfacts.org.products.csv.gz \
    | gzip -dc | python3 build.py
"""
import csv
import gzip
import io
import re
import sys

OUT = "productos-es.tsv.gz"
LIMITS = {"name": 80, "brand": 80, "size": 40}


# Hay correos, usuarios y enlaces escritos por error en los campos: no se publican.
PERSONAL = re.compile(r"\S*@\S+\.\S+|(?<!\S)@\w{3,}|https?://\S+|www\.\S+", re.IGNORECASE)


def clean(value, limit):
    """Una sola línea, sin correos ni enlaces y con longitud acotada."""
    value = PERSONAL.sub(" ", re.sub(r"[\x00-\x1f\x7f]", " ", value))
    return " ".join(value.split())[:limit].strip()


def number(value):
    try:
        return int(float(value))
    except (ValueError, OverflowError):
        return 0


def main():
    csv.field_size_limit(10**9)
    source = io.TextIOWrapper(sys.stdin.buffer, encoding="utf-8", errors="replace")
    reader = csv.reader(source, delimiter="\t", quoting=csv.QUOTE_NONE)
    header = next(reader)
    at = {
        key: header.index(key)
        for key in ("code", "product_name", "brands", "quantity",
                    "countries_tags", "unique_scans_n")
    }
    products = {}
    total = 0
    for row in reader:
        total += 1
        if len(row) < len(header) or "en:spain" not in row[at["countries_tags"]].split(","):
            continue
        code = row[at["code"]]
        name = clean(row[at["product_name"]], LIMITS["name"])
        if not re.fullmatch(r"[0-9]{8}|[0-9]{12,14}", code) or not name:
            continue
        products.setdefault(code, (
            number(row[at["unique_scans_n"]]),
            name,
            clean(row[at["brands"]], LIMITS["brand"]),
            clean(row[at["quantity"]], LIMITS["size"]),
        ))
    # Una exportación cortada no debe sustituir a una lista buena.
    if len(products) < 200_000:
        sys.exit(f"Solo {len(products)} productos de {total}: exportación incompleta.")
    # Primero los más escaneados: el orden sirve de relevancia al sugerir.
    ordered = sorted(products.items(), key=lambda item: (-item[1][0], item[0]))
    with open(OUT, "wb") as raw, gzip.GzipFile(filename="", fileobj=raw, mode="wb", mtime=0) as out:
        for code, (_, name, brand, size) in ordered:
            out.write(f"{code}\t{name}\t{brand}\t{size}\n".encode())
    print(f"{len(ordered)} productos de {total}")


if __name__ == "__main__":
    main()

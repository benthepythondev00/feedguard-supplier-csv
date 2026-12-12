"""Find repeated supplier SKUs in a local CSV. No network or third-party packages."""
import argparse
import csv
from pathlib import Path


def repeats(stream, sku="Product code", stock="Stock", price="Price"):
    rows = csv.DictReader(stream)
    for name in (sku, stock, price):
        if (rows.fieldnames or []).count(name) != 1:
            raise ValueError(f"Expected one column named {name!r}")
    first = {}
    for number, row in enumerate(rows, start=2):
        if None in row or None in row.values():
            raise ValueError(f"Unexpected number of fields in record {number}")
        code = row[sku].strip()
        if not code:
            continue
        values = (row[stock].strip(), row[price].strip())
        if code in first:
            prior, original = first[code]
            yield code, prior, number, "repeat" if original == values else "conflict"
        else:
            first[code] = (number, values)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--sku", default="Product code")
    parser.add_argument("--stock", default="Stock")
    parser.add_argument("--price", default="Price")
    args = parser.parse_args()
    try:
        with args.file.open(encoding="utf-8-sig", newline="") as stream:
            for code, a, b, status in repeats(stream, args.sku, args.stock, args.price):
                print(f"{code!r} rows {a} and {b}: {status}")
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()

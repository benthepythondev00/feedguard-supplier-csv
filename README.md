# Feedguard supplier CSV starter

![Python 3](https://img.shields.io/badge/Python-3-blue) [![MIT license](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Find SKUs with two different stock or price values before importing a supplier CSV into Shopify. The script runs locally using the Python standard library. It reads a file without uploading or changing it.

## Reproduce the two cases

```sh
python3 repeats.py sample-supplier.csv
```

```text
'CHR-02' rows 4 and 5: conflict
'LAM-40' rows 2 and 9: repeat
```

The two chair prices differ by 10.00. The lamp rows agree. A last-row-wins import would lose the evidence needed to distinguish them. Keep both chair rows until the supplier confirms the price.

## Try your own export

```sh
python3 repeats.py inventory.csv --sku SKU --stock Quantity --price Cost
```

Use a UTF-8 comma-delimited CSV with one header row. Records start at 2. A quoted multiline field is part of one record. The script skips blank identifiers and compares each later occurrence to the first, trimming surrounding spaces. It compares strings, so 12.0 and 12.00 differ. No output means no repeated nonempty identifiers under those rules. It says nothing about whether the stock figures are correct.

The [Feedguard comparison and sample](https://feedguard.listingrail.com/compare/stock-sync/) explains when to check a file and when to use a scheduled sync. For the full set of checks, [read the sample report](https://feedguard.listingrail.com/api/sample) or try the keyless [MCP tools](https://feedguard.listingrail.com/mcp/). The web checker processes submitted files on the server. The local script works offline.

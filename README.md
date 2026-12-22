# PricePulse

A price history tool for tracking products across stores and finding the lowest recorded price.

## Getting started

```bash
python main.py report "Headphones" --file sample.csv
python main.py add "Headphones" "Store A" 1499
python main.py report "Headphones"
```

## Notes

Prices are manually entered or imported from a CSV with columns date, product, store, price. There is no automatic scraping or live price feed. The example data is fictional.

## Tests

```bash
python -m unittest discover -s tests
```

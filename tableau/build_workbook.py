"""Writes tableau/household_costs_tableau.csv from data/household_costs_long.csv.

Tableau reads a text file with the number format of its own language setting. A Dutch Tableau reads
"31.54" as text. This file therefore holds the costs in whole euro cents, which every setting reads as
a number. The workbook divides them by 100 in two calculated fields.

The workbook itself (co2-prijscheck-dashboard-v2.twbx) is saved by Tableau and is not written here.

Run after the data changes:  python tableau/build_workbook.py
"""
import csv
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SRC = REPO / 'data' / 'household_costs_long.csv'
OUT = REPO / 'tableau' / 'household_costs_tableau.csv'
DROP = ('litres_per_year', 'cost_eur_per_year', 'cost_eur_per_month')


def build():
    rows = list(csv.DictReader(open(SRC, encoding='utf-8')))
    keep = [k for k in rows[0] if k not in DROP]
    with open(OUT, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(keep + ['cost_cents_per_year', 'cost_cents_per_month'])
        for r in rows:
            w.writerow([r[k] for k in keep] + [round(float(r['cost_eur_per_year']) * 100), round(float(r['cost_eur_per_month']) * 100)])
    return len(rows)


if __name__ == '__main__':
    print(f'{build()} rows written to {OUT.relative_to(REPO)}')

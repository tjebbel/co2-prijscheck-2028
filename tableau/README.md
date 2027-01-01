# Tableau workbook

One workbook for Tableau Public, with the data it reads. The published dashboard: [CO2-prijscheck 2028](https://public.tableau.com/app/profile/tjebbe.lodeizen/viz/CO2-prijscheck2028/CO2-prijscheck2028).

| File | What it holds |
| --- | --- |
| `co2-prijscheck-dashboard-v2.twbx` | Five sheets, one dashboard and its own copy of the data (an extract) |
| `household_costs_tableau.csv` | The data behind the workbook, with costs in whole euro cents |
| `build_workbook.py` | Writes that CSV from `data/household_costs_long.csv` |

## How it was made

Tableau Public saved this workbook, and it was opened there on 25 December 2026. The sheets and the dashboard were first written by hand and then placed in a workbook that Tableau made.

Two things went wrong with the first, hand-written files, and both shaped this version:

- Tableau Public opens a workbook only when its data source is an extract. A workbook that reads the CSV directly is refused.
- Tableau reads a text file with the number format of its own language setting. A Dutch Tableau read `31.54` as text. The CSV here holds whole cents, and the workbook divides them by 100 in two calculated fields.

## Check the numbers before you publish

Each sheet starts with the example household: an old small terraced house, a petrol car with 13,000 km a year, VAT included.

| Sheet | What you should see |
| --- | --- |
| Cost a month | 31.27 |
| Cost a year by price path | In 2030: 191.99 market, 248.71 low, 375.24 middle, 589.05 high |
| Gas and fuel | In 2030: 15.60 natural gas and 15.67 car fuel |
| Which home pays most | Middle path: 291.01 apartment, 359.87 average, 375.24 terraced, 398.19 gas boiler (TNO), 534.26 detached |
| The CO2 price | In 2030: 44 market, 57 low, 86 middle, 135 high |

These are the values of version 4.3, computed from the CSV. Until you renew the data (see below), the workbook still shows those of version 4.2, such as 31.54 for the cost a month. A wrong number most likely means a filter did not load; each sheet lists its filters on the Filters shelf.

## What is not in the workbook

- No filter controls on the dashboard. Right-click a filter on a sheet and choose **Show filter** to add one.
- No number format. Set the two cost fields to currency with two decimals.
- The number on "Cost a month" is small. Enlarge it under Marks, Text.

## Publish

Choose File, Save to Tableau Public As. This makes the workbook and its data visible to everyone. Decide in the workbook settings whether others may download it.

## Renew the data

1. Run `python tableau/build_workbook.py`. It needs Python 3.9 or later and nothing else.
2. Open the workbook in Tableau Public and go to the Data Source tab.
3. Right-click the connection, choose Edit Connection and pick the new `household_costs_tableau.csv`. The workbook remembers the folder of the computer it was made on.
4. Refresh the extract, check the numbers above and save again.

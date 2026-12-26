# Tableau guide

This guide builds a small dashboard in Tableau Public from `tableau/household_costs_tableau.csv`.

A ready-made workbook is in `tableau/`; it was saved by Tableau Public and opens there. This guide is for building the dashboard yourself. It uses the file in `tableau/` and not the one in `data/`: a Tableau in Dutch reads decimal points as text, and the file in `tableau/` holds the costs in whole cents.

## The data

One row is one home × one car × one price path × one year × one cost part × one VAT setting. There are 2,560 rows.

| Field | Meaning |
| --- | --- |
| `household_label` | Example home |
| `gas_m3_per_year`, `energy_bill_eur_per_year` | Its gas use and energy bill |
| `car_label`, `km_per_year` | Car profile |
| `scenario_label` | Price path |
| `year` | 2028 to 2035 |
| `co2_price_eur_per_tonne` | Price in that path and year |
| `price_basis` | Where that price comes from: source, counted back, or assumption |
| `component_label` | Natural gas or car fuel |
| `vat` | "incl. VAT" or "excl. VAT" |
| `cost_cents_per_year`, `cost_cents_per_month` | The answer, in whole euro cents |

**One rule keeps the sums right.** The file is a full cross product. Always filter `vat`, `household_label` and `car_label` to one value each. Without those filters Tableau adds up homes and VAT settings that do not belong together.

## Connect

1. Open Tableau Public and choose **Text file**. Pick `tableau/household_costs_tableau.csv`.
2. Set the connection to **Extract**. Tableau Public saves a workbook only with an extract.
3. Drag `cost_cents_per_year`, `cost_cents_per_month` and `co2_price_eur_per_tonne` to **Measures**. Keep `year` as a dimension.
4. Make two calculated fields and use them wherever this guide says cost a year or cost a month:

```
Cost a year:   [cost_cents_per_year] / 100
Cost a month:  [cost_cents_per_month] / 100
```

## Three filters for the whole dashboard

Make these on the first sheet and apply them to all sheets that use this data source. Show each as a single-value dropdown.

- `household_label`, start at "Old small terraced house"
- `car_label`, start at "Petrol, 13,000 km a year"
- `vat`, start at "incl. VAT"

## Sheets

**1. Cost a year, by price path (line chart)**

- Columns: `year`
- Rows: `SUM(Cost a year)`
- Colour: `scenario_label`
- Check: the middle path shows 378.50 in 2030 for the starting filters.

**2. Gas and fuel (stacked bars)**

- Columns: `year`
- Rows: `SUM(Cost a month)`
- Colour: `component_label`
- Filter: `scenario_label`, single value, start at "Middle (PBL)"
- Check: 2030 shows 15.60 for gas and 15.94 for fuel.

**3. Which home pays most (bars)**

- Rows: `household_label`
- Columns: `SUM(Cost a year)`
- Colour: `scenario_label`
- Filters: `year` = 2030. Take `household_label` out of the dashboard filter for this sheet only.
- Check: the detached house shows about 538 in the middle path.

**4. The price itself (line chart)**

- Columns: `year`
- Rows: `AVG(co2_price_eur_per_tonne)`. Use the average: the price repeats on every row.
- Colour: `scenario_label`
- Detail or tooltip: `price_basis`, so the reader sees which years are assumptions.
- Check: 2030 shows 44, 57, 86 and 135.

**5. One big number**

- Text: `SUM(Cost a month)`
- Filters: `year` and `scenario_label`, single value each.
- Check: 31.54 for the starting filters, 2030, middle path.

## Two more calculated fields

Share of the energy bill, gas part only:

```
SUM(IF [component] = "gas" THEN [cost_cents_per_year] END) / 100 / MIN([energy_bill_eur_per_year])
```

Total for 2028 to 2035, for a table without `year` on it:

```
{ FIXED [household], [car], [scenario], [vat] : SUM([cost_cents_per_year]) } / 100
```

Check for the starting filters: about 3,578 in the middle path.

## Optional: two more sheets

- **Futures price.** Connect `data/market_price_history.csv` as a second data source. Put `date` on Columns as an exact date and `eua2_dec2028_eur_per_tonne` on Rows. Check: the last point is 43.50 on 18 December 2026.
- **Blend against fossil.** Connect `data/fuel_basis_sensitivity.csv`. Put `fuel` and `fuel_basis` on Columns and `cents_per_litre_incl_vat` on Rows, and filter `scenario` to middle. Check: petrol shows 22.6 and 25.1.

## Say what is assumed

Put two lines in the dashboard caption:

- "After 2030 the 10% yearly rise is an assumption. The market path holds the futures price of 18 December 2026 flat."
- "Sources: PBL (2026) and CBS (2026) under CC BY 4.0, CO2emissiefactoren.nl, Advantag. PBL and CBS do not endorse this work. Model and data: link to the repository."

## Publish

Saving to Tableau Public makes the workbook and its data visible to everyone. Decide in the workbook settings whether others may download the workbook.

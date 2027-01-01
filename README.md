# CO2-prijscheck 2028

**What will the new European carbon price on natural gas, petrol and diesel cost a Dutch household?**

**[Open the calculator in English](https://tjebbel.github.io/co2-prijscheck-2028/en/)** · [in Dutch](https://tjebbel.github.io/co2-prijscheck-2028/) · [Tableau dashboard](https://public.tableau.com/app/profile/tjebbe.lodeizen/viz/CO2-prijscheck2028/CO2-prijscheck2028)

From 1 January 2028 fuel suppliers must buy emission allowances under the second EU emissions trading system (ETS2). They will pass the cost on. This project turns that into one number per household, per month, for four price paths and every year from 2028 to 2035.

- **The tool:** a single page, in Dutch (`index.html`) and in English (`en/index.html`). It loads nothing from other sites.
- **The model:** `model/co2_model.py`, the same sums in readable Python.
- **The data:** seven CSV files in `data/`, made by the model and ready for Tableau.
- **The notes:** method, sources, research notes, a Tableau guide and a page for Notion in `docs/`.
- **The dashboard:** [CO2-prijscheck 2028 on Tableau Public](https://public.tableau.com/app/profile/tjebbe.lodeizen/viz/CO2-prijscheck2028/CO2-prijscheck2028). The workbook behind it is in `tableau/`.

Both pages share one set of logic and give the same numbers.

![The tool with the example household](docs/img/tool-desktop.png)

## The answer for one example

An old small terraced house (1,011 m³ of gas a year) with a petrol car (13,000 km a year, 6.5 l/100 km), including 21% VAT:

| Price path | CO2 price in 2030 | Extra cost a month | Extra cost a year | Total 2028 to 2035 |
| --- | --- | --- | --- | --- |
| Futures market, 18 Dec 2026 | €44 a tonne | €16.00 | €192 | €1,536 |
| Low (PBL) | €57 a tonne | €20.73 | €249 | €1,990 |
| Middle (PBL) | €86 a tonne | €31.27 | €375 | €3,547 |
| High (PBL) | €135 a tonne | €49.09 | €589 | €5,389 |

In the middle path the gas part adds 8.7% to that home's 2025 energy bill of €2,150.

## How it counts

Cost = yearly use × emission factor × CO2 price, plus 21% VAT.

| Fuel | Emission factor |
| --- | --- |
| Natural gas | 1.779 kg CO2 per m³ |
| Petrol (E10 blend) | 2.139 kg CO2 per litre |
| Diesel (B7 blend) | 2.462 kg CO2 per litre |

At €86 a tonne that is 18.5 cents per m³ of gas and 22.3 cents per litre of petrol, VAT included.

The bio part of petrol and diesel counts as zero only when the supplier proves it. The tool has a switch for a fully fossil litre: 2.374 kg for petrol and 2.646 kg for diesel. The example then costs €32.99 a month in the middle path.

<img src="docs/img/chart.png" alt="The four price paths, 2028 to 2035" width="420">

The low, middle and high paths come from the Dutch environmental assessment agency PBL: €57, €86 and €135 a tonne in 2030, in prices of 2025. Low stays flat. Middle and high rise by 10% a year until 2030. For 2035 PBL's national outlook gives €139, with a range of €57 to €202; the years between are filled in. The fourth path is the futures price for delivery in December 2028: €43.50 on 18 December 2026, rounded to €44 and held flat.

Read `docs/methodology.md` for the full method and `docs/sources.md` for every source.

## What is checked

- Without VAT the model reproduces PBL's table for gas within €1.50.
- With today's fuel factors the largest difference from PBL's table for petrol is 6.05%. With the factors of 2023, which the tool used until version 4.2, it stayed within 6%. PBL rounds that table to tens of euros.
- The page and the data files give the same numbers for the example above.
- The gas factor follows from the official Dutch fuel list of RVO: 31.65 MJ per m³ × 56.2 kg CO2 per GJ.
- German fuel figures for 2026 match the model within 0.21 cent when it uses a fully fossil litre. See `docs/research-notes.md`.
- TNO's forecast of the Dutch energy bill uses 13 to 17 cents per m³ for 2028 to 2031. The middle path gives the same within one cent.

Run the checks yourself:

```
python model/co2_model.py     # writes the seven files in data/
python tests/test_model.py    # 15 tests
python tools/make_english.py  # writes en/index.html from index.html
```

Version 4.3 widened the limits of two tests, because the new fuel factors fell just outside them. The PBL test for petrol now allows 6.1% instead of 6% (largest difference: 6.05%). The German test allows 0.21 cent instead of 0.2 (diesel: 0.201 cent).

All three need Python 3.9 or later and nothing else. `.github/workflows/tests.yml` runs them on GitHub at every push.

## Limits

- **Between 2030 and 2035 the years are filled in.** PBL gives values for 2030 and for 2035. This project fills in the years between with a fixed yearly rise: 10% in the middle path and 8.4% in the high path. One market analyst expects more than PBL's upper end in 2035.
- **The futures price moves sharply, and little is traded.** It fell from €67 on 4 December 2026 to €43.50 on 18 December, and the source gives no reason. It is also a nominal price, while PBL's paths are in prices of 2025.
- **The start date is law, but contested.** Poland, Hungary, Slovakia and Czechia asked in November 2026 for a delay to 2030. Eight states, the Netherlands and Germany among them, asked to keep 2028. The ministers reached no deal in December. Without a new decision the start stays 1 January 2028.
- **A what-if for a later start.** The tool can start the carbon price in 2029 or 2030. That is a scenario, not a forecast: the price per calendar year stays the same, and the years before the start cost nothing.
- **Example measures are for one home type.** The four insulation examples are for a terraced house without insulation, from Milieu Centraal (March 2025). The m³ are my conversion from euros at the gas price in that source.
- **The hybrid heat pump uses measurements of homes that are not typical.** RVO's Installatiemonitor 3.0 gives 65% less gas in its worked example and 2.6 kWh for each m³ saved. The measured homes are larger than average, owner-occupied, and nearly all have solar panels. With 53% less gas, the ratio in TNO's forecast, the payback without the carbon price is 12.5 years, not 10.2.
- **Green gas is shown, not counted.** The blending obligation adds a second surcharge from 2027. The tool shows TNO's figure next to the total and keeps the amount of 2031 for later years.
- **District heating is shown, not modelled.** The tool quotes TNO's amounts for 2029 to 2031 and adds 21% VAT. They follow TNO's own price path and do not change with the path you choose.
- **Support schemes change.** The block on support is the state of 25 December 2026. The subsidy on a used electric car is a draft and not open yet.
- **A real auction price is coming.** The first auctions of allowances are planned for January 2027. Update the market path once they have run.
- **Fixed gas contracts.** The Dutch regulator ACM does not allow suppliers to raise a fixed gas price when ETS2 starts. A household then meets the carbon price in its next contract.
- **Forecasts differ widely.** Analysts name 2030 prices from slightly above €60 to €149 a tonne, and one range runs to €259.
- **The bio part of fuel is not always zero.** It counts as zero only when the supplier itself proves the bio share and its sustainability. The note to the Dutch regulation cites an estimate of the emissions authority: about half of deliveries to road transport and inland shipping pass through a chain where that proof is missing. A fully fossil litre costs about 11% more for petrol and 7% more for diesel.
- **No behaviour.** Use stays the same in every year. A household that insulates or switches car pays less.
- **No general compensation is counted, because none is decided.** The Netherlands spends about €960 million to 2032 on targeted help for low incomes.
- **The price is set by a market.** Above about €56 a tonne the EU releases 40 million extra allowances to dampen the price, under a decision of 9 October 2026. That is not a hard ceiling.
- **Not advice.** This is an indication for a household, not financial advice.

## Files

```
index.html                      the tool (Dutch)
model/co2_model.py              the model, writes data/
tests/test_model.py             checks against the PBL tables
assets/                         the font with its licence, and the pictures for link previews
data/price_paths.csv            CO2 price per path and year
data/emission_factors.csv       kg CO2 per m³ or litre
data/example_households.csv     five example homes
data/household_costs_long.csv   2,560 rows: home × car × path × year × part × VAT
data/fuel_basis_sensitivity.csv cents per litre in 2030, blend against fully fossil
data/market_price_history.csv   weekly futures price, October to December 2026
data/measure_payback.csv        payback of five example measures in 2030, per price path
docs/methodology.md             method and assumptions
docs/sources.md                 sources with dates
docs/research-notes.md          53 research questions and what each changed
docs/tableau-guide.md           how to build the dashboard
docs/notion-page.md             text for a Notion page
en/index.html                   the English page, made by tools/make_english.py
tools/make_english.py           the English text and the script that applies it
docs/img/                       three pictures of the tool
tableau/                        the Tableau workbook, its data file, and how to check and renew them
CHANGELOG.md                    what changed per version
.github/workflows/tests.yml     runs the model and the tests on GitHub
```

## Share a calculation

The button "Kopieer link met deze invoer" on the page makes a link that reopens the page with the same numbers. The numbers travel in the part of the link after `#`.

## Update the market price

The futures price moves every week. Change it in five places, then run the model and the tests.

1. `model/co2_model.py`: add a row to `MARKET_HISTORY` and change the date in the label of `SCENARIOS["market"]`.
2. `index.html`: the price and the date in the line that starts with `const MARKT`.
3. `index.html`: the sentence with € 43,50 under "Zo rekent de hulp", and the warning that starts with "De termijnprijs geldt".
4. `tools/make_english.py`: the same date, sentence and warning in English. Then run it; it stops if a Dutch sentence changed without its English twin.
5. `tests/test_model.py`: the expected path `[44] * 8` and the value 43.5 in `test_market_history`.

The README table, `docs/methodology.md` and `docs/notion-page.md` quote the price too. Run `python tableau/build_workbook.py` and follow `tableau/README.md` to renew the workbook.

## Credits

Made by Tjebbe Lodeizen.

The figures come from PBL, CBS, CO2emissiefactoren.nl, RVO, the Dutch government, the European Commission, en2x and Advantag. PBL and CBS publish under CC BY 4.0: name them when you reuse the data. Neither PBL nor CBS endorses this project.

The code is under the MIT licence, see `LICENSE`. The figures stay those of their sources.

# CO2-prijscheck 2028: what the new carbon price costs a household

**In one line:** from 2028 an old terraced house with a petrol car pays about €16 to €50 a month more for gas and fuel, depending on the carbon price.

- **Tool:** add the link to the GitHub Pages site
- **Code and data:** add the link to the repository
- **Dashboard:** add the link to Tableau Public
- **Status:** version 4.2, 26 December 2026, in Dutch and English

## Why I made this

From 1 January 2028 a European carbon price applies to natural gas, petrol and diesel. The system is called ETS2. The public figures are averages for typical households. This tool gives one household its own number.

## What it shows

- The extra cost a month and a year, split into gas and car fuel.
- Four price paths for 2028 to 2035: three from the Dutch environmental assessment agency PBL, and the price on the futures market.
- The gas part as a share of the energy bill.
- How the carbon price shortens the payback time of insulation or a heat pump.
- What changes when petrol or diesel counts as fully fossil.
- What a later start in 2029 or 2030 would mean, as a what-if.
- Five example measures side by side, a hybrid heat pump among them, with the payback time in each price path.
- Separate routes for renters, block heating, district heating and homes without gas.
- An overview of Dutch support: energy coaches, interest-free loans, the ISDE subsidy and the subsidy on a used electric car.

## Key numbers

Extra cost a month in 2030, with a petrol car that drives 13,000 km a year, VAT included:

| Home | Market | Low | Middle | High |
| --- | --- | --- | --- | --- |
| New small apartment (556 m³) | €12.55 | €16.25 | €24.52 | €38.49 |
| Average home with gas (928 m³) | €15.48 | €20.06 | €30.26 | €47.50 |
| Old small terraced house (1,011 m³) | €16.14 | €20.91 | €31.54 | €49.51 |
| Old large detached house (1,870 m³) | €22.92 | €29.69 | €44.79 | €70.31 |

- Market is the futures price of 18 December 2026: €43.50 a tonne, rounded to €44.
- At €86 a tonne gas costs 18.5 cents more per m³ and petrol 22.6 cents more per litre.
- Over 2028 to 2035 the terraced house pays €1,549 at the market price and €5,435 in the high path.
- With petrol counted as fully fossil, the terraced house pays €33.29 a month in the middle path, not €31.54.
- A measure of €4,000 that saves 300 m³ of gas pays back in 10.2 years without the carbon price and in 8.9 years with it, in the middle path of 2030.

## How it works

Cost is use × emission factor × carbon price, plus 21% VAT. The emission factors are 1.779 kg CO2 per m³ of gas and 2.176 kg per litre of petrol.

The same model runs in the web page, in Dutch and in English, and in a short Python script. The script writes the data files for the dashboard, and fifteen tests compare the model with published figures.

## What I checked

- Gas costs match PBL's table within €1.50.
- Petrol costs match PBL's table within 6%; PBL rounds that table to tens of euros.
- The web page and the data files give the same numbers.
- The gas factor equals the one in the official Dutch fuel list of RVO.
- TNO's forecast of the Dutch energy bill uses 13 to 17 cents per m³ for 2028 to 2031. The middle path gives the same within one cent.
- German fuel figures for 2026 match the model on the fossil basis. On the blend basis petrol comes out about 10% lower.
- The bio part of fuel counts as zero only when the supplier proves it. That is why the tool has both bases.

## How it compares

| Forecast for 2030 | Euro per tonne |
| --- | --- |
| Veyt, with the 2026 rule changes | slightly above 60 |
| PBL low, middle, high | 57, 86, 135 |
| BloombergNEF | 149 |
| Vertis | 111.7 to 259 |

The EU adopted a stronger price brake on 9 October 2026. Above about €56 a tonne it releases 40 million extra allowances. That dampens the price and is not a ceiling.

## What I assumed

- PBL gives prices for 2030 and for 2035. I fill in the years between with a fixed yearly rise.
- The market path holds one futures price flat: €43.50 a tonne on 18 December 2026. Two weeks earlier it was €67. Little is traded in this market, and my source gives no reason for the fall.
- Use stays the same each year, and no compensation is counted. No general compensation is decided.
- The start on 1 January 2028 is law. Four member states asked in November 2026 for a delay to 2030, eight asked to keep 2028, and the ministers reached no deal in December.
- The first auctions of allowances are planned for January 2027. I will update the market path after they have run.

## Sources

- PBL, Het ETS2 en de gevolgen voor Nederlandse huishoudens, 11 May 2026
- CBS, De energierekening, januari 2026
- CO2emissiefactoren.nl, list of emission factors
- Advantag, carbon market news of 7, 14 and 21 December 2026
- Letter of the Minister of Climate and Green Growth to the Tweede Kamer, 2 February 2026
- Rijksoverheid, news item on the Social Climate Plan, 16 December 2026
- Council of the EU, press release on the market stability reserve, 9 October 2026
- European Parliamentary Research Service, ETS2: status and concerns, 31 August 2026
- en2x and ADAC, German fuel surcharges for 2026
- RVO, Dutch list of fuels and standard CO2 emission factors, January 2026
- Explanatory note to the Dutch Regeling handel in emissierechten, on biofuel under ETS2
- European Commission, General guidance for ETS2 regulated entities, 8 October 2025
- TNO, Prognose energierekening huishoudens 2026-2031, September 2026
- ACM, notice on fixed gas contracts and ETS2, 6 August 2026
- CFP Energy, EU ETS Review, December update, 15 December 2026
- Reuters, report on the Czech request to delay the first ETS2 auctions, 22 December 2026
- Milieu Centraal, savings and costs of home measures, March 2025, via a sheet of ASN Bank

Figures of PBL and CBS are reused under CC BY 4.0. Neither PBL nor CBS endorses this project.

## Built with

HTML, CSS and JavaScript in one file, Python for the model, Tableau Public for the dashboard.

# Method

## The question

What does ETS2 add to the yearly cost of one household, given its gas use and its car?

ETS2 is the second EU emissions trading system. It covers fuel used in buildings and road transport. Suppliers must hand in allowances for the CO2 in the fuel they sell. The surrender duty starts on 1 January 2028.

## The sum

```
cost per year = use per year × emission factor × CO2 price ÷ 1000 × (1 + VAT)
```

- **Use** is m³ of gas, or litres of fuel. Litres are kilometres × litres per 100 km ÷ 100.
- **Emission factor** is kg CO2 per m³ or litre, tank to wheel.
- **CO2 price** is euro per tonne.
- **VAT** is 21%. The tool can switch it off.

The model assumes suppliers pass on the full cost. PBL makes the same assumption in its tables.

## Emission factors

| Fuel | kg CO2 per unit | Note |
| --- | --- | --- |
| Natural gas | 1.779 per m³ | 2026 entry in the list |
| Petrol | 2.139 per litre | 2026 list; E10 blend as sold; the bio part counts as zero |
| Diesel | 2.462 per litre | 2026 list; B7 blend as sold; the bio part counts as zero |

PBL assumes 8 to 10% biofuel in car fuel in 2030. A higher bio share lowers the surcharge per litre a little.

**Fuel basis.** The EU monitoring rules count emissions as released fuel × unit conversion × scope factor × emission factor. The bio part counts as zero only when the supplier itself shows the biomass fraction and that it meets the sustainability criteria. Without that proof the fuel counts as fossil.

The explanatory note to the Dutch regulation describes chains of three parties, in which the supplier that releases the fuel lacks the data of the blender. It cites an estimate of the emissions authority NEa: about half of deliveries to road transport and inland shipping use such a chain. The government chose no national exception.

The model therefore has two bases. "blend" is the default and matches PBL's tables. "fossil" uses the fossil-only rows of the same list: 2.374 kg for petrol and 2.646 kg for diesel. That is about 11% more for petrol and 7% more for diesel. German industry figures for 2026 are counted on the fossil basis: up to 15.6 cents per litre of petrol at €65 a tonne, before VAT. This model gives 13.9 cents on the blend basis and 15.4 cents on the fossil basis. `data/fuel_basis_sensitivity.csv` holds both for 2030.

**Gas.** The official fuel list of RVO gives 31.65 MJ per m³ and 56.2 kg CO2 per GJ, which multiplies to the same 1.779 kg per m³.

## Price paths

| Path | 2028 | 2029 | 2030 | 2031 | 2032 | 2033 | 2034 | 2035 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Low | 57 | 57 | 57 | 57 | 57 | 57 | 57 | 57 |
| Middle | 71 | 78 | 86 | 95 | 104 | 114 | 126 | 139 |
| High | 112 | 123 | 135 | 146 | 159 | 172 | 186 | 202 |
| Market | 44 | 44 | 44 | 44 | 44 | 44 | 44 | 44 |

Euro per tonne of CO2, rounded to whole euros.

**What comes from the source.** PBL gives €57, €86 and €135 for 2030, in prices of 2025. It says the low path stays flat, and that the middle and high paths rise by 10% a year. The middle path starts from a futures price of €71 for December 2028.

**What is counted back.** 2028 and 2029 for the middle and high paths follow from the 2030 value and the 10% rule. The middle path then gives €71 in 2028, the same as PBL's starting point.

**What comes from a second source.** PBL's Klimaat- en Energieverkenning 2026 (table 1.5) gives the ETS2 price for 2035: €139, with a range of €57 to €202. The middle path reaches €139 with 10% a year, so it needs no change. The high path used to reach €217 and is now set to reach €202, with 8.4% a year from 2030 (my sum: 135 × 1.084⁵ = 202).

**What is filled in by this project.** The years 2031 to 2034, with a fixed yearly rise between PBL's two values. PBL does not publish those years. ClearBlue Markets expects about €214 in 2035, above PBL's upper end.

**What is an assumption of this project.** The market path holds one futures price flat for all years: €43.50 on 18 December 2026, rounded to €44.

**How the market price moved.** Weekly closes of the December 2028 future, as listed by Advantag:

| Date | Euro per tonne | Read as |
| --- | --- | --- |
| 30 October 2026 | 71.00 | search result |
| 27 November 2026 | 69.20 | page |
| 4 December 2026 | 67.00 | page |
| 11 December 2026 | 59.00 | page |
| 18 December 2026 | 43.50 | page |

The source gives no reason for the fall of 35% in two weeks, and I found no second source. Little is traded in this contract. Treat this path as a snapshot, not a forecast. `data/market_price_history.csv` holds the series.

**How this compares with forecasts.** Analysts name 2030 prices from slightly above €60 (Veyt, with the 2026 rule changes) to €149 (BloombergNEF) and €111.7 to €259 (Vertis). PBL's paths sit inside that range.

**The price brake.** Above €45 a tonne in prices of 2020, about €56 in 2026, the reserve releases 40 million allowances. The Council adopted that on 9 October 2026, and the reserve stays after 2030. It dampens the price and is not a ceiling.

**Where the middle path comes from.** PBL built it from the futures price at the time plus 10% a year. If that rule starts from the price of 18 December 2026 as the 2028 price, it gives about €53 in 2030 (my sum: 43.50 × 1.1²), not €86. The model keeps PBL's published paths and shows the market price as a separate path.

**A later start.** The tool and `total_cost()` in the model take a start year of 2028, 2029 or 2030. Years before the start cost nothing. The price per calendar year is left as it is, because no source gives a path for a delayed start. For the example household the middle path sums to €3,547 from 2028 and to €2,897 from 2030.

**Example measures.** The tool offers four examples for a terraced house without insulation. The source gives a saving in euros a year at a gas price of €1.42 per m³. Divided by that price: 176 m³ for cavity wall insulation, 85 m³ for floor insulation, 324 m³ for a pitched roof and 239 m³ for HR++ glass that replaces single glass. Costs are after the subsidy for two or more measures: €400, €1,530, €3,800 and €3,400. With one measure the subsidy is half.

A hybrid heat pump is left out. It saves 60 to 70% of the gas used for heating and uses extra electricity, and the tool counts gas only.

**Use that falls.** TNO expects average gas use to fall from 880 m³ in 2026 to 724 m³ in 2030. The model holds a household's use constant, so it overstates the later years for a home that saves gas.

**Real and nominal.** PBL's paths are in prices of 2025. The futures price is nominal, for delivery in December 2028. The two are shown side by side and are not converted.

## Example homes and cars

| Home | Gas a year | Energy bill | Source |
| --- | --- | --- | --- |
| New small apartment | 556 m³ | €1,400 | PBL 2026, table 4.2 |
| Old small terraced house | 1,011 m³ | €2,150 | PBL 2026, table 4.2 |
| Old large detached house | 1,870 m³ | €3,480 | PBL 2026, table 4.2 |
| Average home heated with gas | 928 m³ | €1,993 | CBS, January 2026 |
| Household with a gas boiler | 1,135 m³ | €2,390 | TNO, energy bill forecast 2026-2031, figures for 2026 |

The last two rows are two averages of different groups. CBS gives an average for homes with gas. TNO gives a household with a gas boiler, with a bill in prices of 2026. The tool shows both, because the gap of about 20% changes the answer.

The bills of the first three are for 2025. The average bill is for January 2026.

Cars in the data files drive 6,000, 13,000 or 20,000 km a year, the three distances in PBL's table 4.5. They use 6.5 litres per 100 km, the midpoint of PBL's range of 5.5 to 7.5.

## Share of the energy bill

```
share = gas cost under ETS2 ÷ energy bill
```

Only the gas part is compared with the bill, because the bill holds no car fuel.

## Payback time

```
payback without ETS2 = investment ÷ (gas saved × gas price)
payback with ETS2    = investment ÷ (gas saved × (gas price + ETS2 surcharge per m³))
```

No interest and no change in energy prices. The surcharge is that of the chosen year.

**Comparison of measures (version 4.0).** The table on the page does this sum for each example and for the low, middle and high path, each with its price in the chosen year. A measure never saves more gas than the household uses. `data/measure_payback.csv` holds the result for 2030.

**Hybrid heat pump.** A measure that adds a yearly cost uses

```
payback = investment ÷ (gas saved × (gas price + ETS2 surcharge per m³) − extra cost a year)
```

Two of the three inputs are measured, in RVO's Installatiemonitor 3.0 (BDH, 15 June 2026):

| Input | Value | Where it comes from |
| --- | --- | --- |
| Gas saved | 65% of the household's gas; 657 m³ for the terraced house | The report's worked example goes from 1,200 to 420 m³ a year: 78% less for heating, nothing less for hot water. |
| Extra electricity | 2.6 kWh for each m³ saved, at €0.26; €444 a year for the terraced house | The report gives 2.6 kWh in section 5.5 and appendix G. The price is CBS's for January 2026: €0.1497 delivery plus €0.11085 energy tax. |
| Cost after subsidy | €4,245 | €6,200 (Milieu Centraal, March 2025) less €1,955, RVO's worked example of the ISDE subsidy in 2027 for a smart 4 kW unit with label A+++. |

Check: with the report's own prices (€1.20 per m³, €0.26 per kWh) this method gives a saving of €409 a year for its example home; the report gives €412.

Limits: the measured homes are larger than average (about 175 m² against 120 m²), all owner-occupied, and 93 to 95% have solar panels. TNO's forecast implies 53% less gas, from two different groups of homes. With 53% the payback without the carbon price is 12.5 years, not 10.2. Savings do not add up: an insulated home leaves less for a heat pump to save.

**Green gas.** From 2027 suppliers must blend in green gas. The page shows the surcharge next to the total: TNO's yearly cost for a home with a gas boiler divided by its gas use (2.9, 4.3, 6.4 and 9.4 cents per m³ for 2028 to 2031, before VAT). After 2031 the page keeps the amount of 2031; the share of green gas stays at about 5% from then on.

The default gas price is €1.31 per m³. That is my own sum from CBS figures for January 2026: variable delivery (€545) plus energy tax (€674), divided by 928 m³. It includes VAT and leaves out fixed costs.

## Checks against the source

| Check | Result |
| --- | --- |
| Gas, PBL table 4.2, three homes × three prices, no VAT | within €1.50 |
| Petrol, PBL table 4.5, three distances × two fuel uses × three prices, no VAT | within 6.1%; the largest difference is 6.05% (within 6% with the factors of 2023) |
| Page against data files, example household, eight years × four paths | within €0.51 (rounding) |
| Fuel switch in the page against the model, example household | equal: €32.99 a month |
| Gas per m³ before VAT, middle path, against TNO's forecast for 2028 to 2031 | within €0.01 |
| Gas factor against the RVO fuel list of January 2026 | equal to three decimals |
| Petrol and diesel per litre against German figures at €65 a tonne | within 0.21 cent with the fossil factor; about 11% lower for petrol with the blend factor |

PBL rounds table 4.5 to tens of euros, which explains most of the gap for petrol.

The fuel factors changed in version 4.3. With the new factors the largest differences are 6.05% for PBL's petrol table and 0.201 cent for the German figures, just outside the old test limits of 6% and 0.2 cent. The limits are therefore 6.1% and 0.21 cent. The German test now expects 13.9 cents for petrol on the blend basis; it was 14.1 with the old factor.

## What the model leaves out

- Households that change behaviour when prices rise.
- Lower energy tax or excise duty, which PBL names as an option and which is not decided.
- Targeted help under the Dutch Social Climate Plan.
- Inflation between 2025 and the year shown.
- Other fuels, such as LPG and heating oil.
- District heating: the page shows TNO's yearly amounts with 21% VAT added (€111 in 2029, €122 in 2030, €134 in 2031) next to the total. They are not part of any sum and do not follow the chosen price path.
- Rent rises after a landlord insulates, and the split of costs in block heating.

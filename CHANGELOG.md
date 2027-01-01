# Changelog

## 4.3, 1 January 2027

Correction:

- **Fuel factors.** The tool used the factors of CO2emissiefactoren.nl from 2023. It now uses the 2026 list: petrol (E10) 2.139 instead of 2.176 kg CO2 per litre, diesel (B7) 2.462 instead of 2.468. Fully fossil petrol goes from 2.414 to 2.374 and fully fossil diesel from 2.652 to 2.646. Gas stays at 1.779 kg per m³.
- The example household pays €31.27 a month in the middle path of 2030; it was €31.54. The total for 2028 to 2035 goes from €3,578 to €3,547. Nothing changes for homes without a petrol or diesel car.
- **Checks.** The largest difference from PBL's petrol table is now 6.05%, and the German diesel figure is 0.201 cent away. Both fell just outside the test limits, so those go from 6% to 6.1% and from 0.2 to 0.21 cent. The expected German petrol figure on the blend basis goes from 14.1 to 13.9 cents.
- Research notes: question 53.
- Tableau: the data file is renewed. The workbook and the published dashboard keep the old factors until the extract is refreshed.

## 4.2, 26 December 2026

No change in the numbers.

- **Link preview.** A shared link now carries a title, a line of text and a picture, in Dutch and English (`assets/preview-nl.png`, `assets/preview-en.png`).
- **No outside font.** The page loaded its font from Google. It now uses a copy in `assets/` (Figtree, SIL Open Font License), so the page makes no request to another site.
- **Phone.** The table of costs per year fits the screen.
- **Screen readers.** The page has a main landmark and a correct order of headings. The automated check axe-core finds no problems in either language, light or dark. That check does not replace a test with a real screen reader.

## 4.1, 26 December 2026

Corrections:

- **Hybrid heat pump.** Version 4.0.1 said the tool was on the cautious side. That held for the gas saved, not for the money: it left too little for electricity. The example now uses measurements of RVO's Installatiemonitor 3.0: 65% less gas and 2.6 kWh for each m³ saved. The payback for the example home goes from 9.4 to 10.2 years without the carbon price, and from 7.7 to 7.9 years in the middle path of 2030. The saving follows the gas use you fill in.
- **District heating.** TNO's amounts are before VAT. The tool now shows them with VAT: €111, €122 and €134 for 2029 to 2031.
- **Interest-free loans.** The card now gives the income limit of €60,000 and the maximum loan.
- **Notes under the measures** now say which lines hold for insulation only.

New:

- A line under the result with the separate surcharge for green gas, on TNO's figures. It is not in the total.
- A source link on every support card.
- Long choices are no longer cut off, and on a phone the comparison of measures and the bar at the top fit the screen.
- A fifteenth test. Research notes: questions 49 to 52. Six new sources, 66 in total.
- Tableau: no change. The household cost file is the same as in 3.9.

## 4.0.1, 25 December 2026

- The method text now sets the hybrid heat pump next to measurements: 78% less gas for heating in more than 6,000 homes (Installatiemonitor 3.0, 2026). The tool's 53% of all gas is on the cautious side. No change in the numbers.
- Research notes: question 48. One new source, 60 in total.

## 4.0, 25 December 2026

- **Measures side by side.** A table compares four insulation measures and a hybrid heat pump: gas saved, cost after subsidy, and the payback time without the carbon price and in the low, middle and high path.
- **Hybrid heat pump as an example.** 536 m³ of gas less, about €250 a year of extra electricity and €4,245 after subsidy. All three are my own sums from TNO, Milieu Centraal and RVO; `docs/methodology.md` shows them.
- **Your situation.** A new choice: owned home, rented home, block heating, district heating, or no gas. District heating and no gas set the gas part to zero; district heating shows TNO's amounts for 2029 to 2031 beside the total, not in it.
- **Support and schemes.** A block with six cards on the Dutch Social Climate Plan, the ISDE subsidy in 2027, the subsidy on a used electric car, and the position of renters.
- **New layout.** A larger result, a bar that jumps to each part, and the long method list and the sources folded away under a short summary.
- New data file `data/measure_payback.csv` (20 rows) and a fourteenth test.
- Research notes: questions 44 to 47. Five new sources, 59 in total.
- Tableau: no change. The dashboard uses the household cost file, which is the same as in 3.9.

## 3.9, 25 December 2026

- A fifth example home: a household with a gas boiler, 1,135 m³ and a bill of €2,390 (TNO, 2026), next to the CBS average of 928 m³. The data file grows from 2,048 to 2,560 rows.
- Tableau: the extract in the workbook still has four homes until it is refreshed.

## 3.8, 25 December 2026

- The high path now ends at €202 a tonne in 2035, PBL's upper end in the Klimaat- en Energieverkenning 2026; it was €217. The total for the example household in the high path goes from €5,620 to €5,435. Nothing changes up to 2030.
- The text no longer calls the rise after 2030 an assumption: PBL gives €139 for 2035, which the middle path already reached.
- New lines in the method: the price the ECB and the Commission assume, the blending obligation for green gas, district heating, and the gas use behind the average home.
- Research notes: questions 29 to 43. Question 40 withdraws an earlier claim that TNO's yearly amounts matched the tool.

## 3.7, 25 December 2026

- The gas field shows CBS's average gas use in 2025 for three home types, and the method section gives all five with the source.
- Research notes: questions 22 to 28, with the official auction date, new reports and extra figures.

## 3.6.1, 25 December 2026

- Tableau: the two hand-written workbook files did not open in Tableau Public and are replaced by `co2-prijscheck-dashboard-v2.twbx`, saved by Tableau itself with an extract.
- New data file `tableau/household_costs_tableau.csv` with costs in whole cents, because a Tableau in Dutch read decimal points as text. `tableau/build_workbook.py` now writes this file.

## 3.6, 25 December 2026

- English page at `en/index.html`, made from the Dutch page by `tools/make_english.py`. Both pages link to each other.
- Correction: the Publiek Energiefonds was in the plan of February 2026; the news on the approved funding of December does not name it. The text on compensation now says only what the sources say.
- The workflow on GitHub also checks that the English page is up to date.

## 3.5, 25 December 2026

- New choice in the tool: start of the carbon price in 2028, 2029 or 2030, as a what-if for a delay.
- Four example measures with sourced savings and costs, for the payback time.
- The model has `total_cost()` with a start year and a `MEASURES` table. Thirteen tests.

## 3.4, 25 December 2026

- Fourth research round: the requests for a delay to 2030, the first auctions in January 2027, existing taxes per tonne of CO2, and the state's revenue.
- Three lines of explanation in the tool changed or added. No change in the numbers.
- Removed an unsupported sentence from the Notion text.

## 3.3, 24 December 2026

- Third research round: the push for a further ETS2 delay, TNO's forecast as a cross-check, the ACM rule on fixed gas contracts, who is hit hardest, and the planned support.
- Four new lines of explanation in the tool. No change in the numbers.
- One new test holds TNO's figures. Eleven tests.

## 3.2, 24 December 2026

- Market path updated to the futures price of 18 December 2026: €43.50 a tonne, rounded to €44. It was €59 a week earlier.
- New switch in the tool: petrol and diesel as the blend at the pump, or as fully fossil fuel.
- The model takes `fuel_basis`. Two new data files: `fuel_basis_sensitivity.csv` and `market_price_history.csv`.
- The market price and its date now sit in one line of the page (`const MARKT`).
- Research notes extended to ten questions. Ten tests.
- Pictures in the README, and a workflow that runs the tests on GitHub.
- Two Tableau workbook files in `tableau/`, with the script that makes them. MIT licence for the code.

## 3.1, 24 December 2026

- Text follows the Council decision of 9 October 2026 on the market stability reserve.
- Forecast range and fuel sensitivity added. Credit and reuse terms for PBL and CBS added.
- New file `docs/research-notes.md`. Eight tests.

## 3, 24 December 2026

- One source file for every build of the page.
- Chart of four price paths, link that carries the input, Python model, data files, Tableau guide and Notion text.

## 2, 24 December 2026

- Years 2028 to 2035, share of the energy bill, compensation field, payback time, WhatsApp and print.

## 1, 19 December 2026

- First version: extra cost a month for gas and car fuel at one carbon price.

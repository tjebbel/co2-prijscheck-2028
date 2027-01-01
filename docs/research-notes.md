# Research notes

Five rounds of research, done on 24 and 25 December 2026 before publishing. Each note gives the question, what I found, and what it changed.

## 1. Is the start in 2028 law?

**Found.** Yes. Regulation (EU) 2026/667 moved ETS2 from 2027 to 2028. The Council adopted the change on 5 March 2026, and the duty starts on 1 January 2028. Auctions of allowances begin in 2027.

**Changed.** Nothing. The tool already said 1 January 2028; it now names the regulation.

## 2. Is the stronger price brake law?

**Found.** The Council adopted it on 9 October 2026. The reserve releases 40 million allowances when the price passes the trigger, instead of 20 million. The trigger is €45 a tonne in prices of 2020, about €56 in 2026. The reserve stays in place after 2030, and releases become more gradual when fewer than 260 million allowances are in circulation.

**Changed.** The tool said "plans to"; it now says the decision is taken. PBL's page for its report says costs can rise much further if the price mechanism ends after 2030; I read that line as a search result. The October decision keeps the reserve after 2030, so that warning is weaker now. It is still not a hard ceiling.

## 3. Do analysts agree with PBL's range?

**Found.** They disagree with each other. A briefing of the European Parliament's research service of 31 August 2026 lists these forecasts for 2030:

| Forecaster | 2030 price, euro per tonne | Condition |
| --- | --- | --- |
| Veyt | slightly above 60 | with the reserve changes, early auctions and the delay |
| BloombergNEF | 149 | none stated |
| Vertis | 111.7 to 259 | none stated |

PBL's three paths give 57, 86 and 135.

**Changed.** The three paths stay. The range of forecasts is now shown as context. A user who expects more than PBL's high path can type an own price.

## 4. Does the market price hold up?

**Found.** No. The same source lists €43.50 for 18 December 2026, after €59 on 11 December and €67 on 4 December. It gives no reason for the fall, and I found no second source. Search results point to a thin market: trades at €71.25 to €71.50 in early October 2026, with 8 lots in the busiest week in six months. I did not open those pages.

**Changed.** The market path is now €43.50, rounded to €44. The tool names the date, warns that the price moves sharply, and the README says how to update it. `data/market_price_history.csv` holds the weekly series.

## 5. Are the cents per litre right?

**Found.** Germany has had a national carbon price on fuel since 2021, so it offers a real comparison.

| Source | Petrol at €65 a tonne | Diesel at €65 a tonne |
| --- | --- | --- |
| en2x, fuel industry association, before VAT | up to 15.6 ct per litre | up to 17.4 ct per litre |
| ADAC, at the pump | about 18.6 ct per litre | about 20.5 ct per litre |
| This model, blend factor, before VAT | 14.1 ct per litre | 16.0 ct per litre |
| This model, fossil factor, before VAT | 15.7 ct per litre | 17.2 ct per litre |

en2x says renewable fuels are exempt. Its figures match a fully fossil litre. This model uses the blend sold at the pump, in which the bio part counts as zero, and so lands about 10% lower for petrol.

The same briefing cites the European Commission: at €48 a tonne petrol rises by €0.11 a litre and diesel by €0.13. This model gives 10.4 and 11.8 cents before VAT.

**Changed.** The method states the sensitivity: charged on a fully fossil litre, the surcharge is about 11% higher for petrol and 7% higher for diesel. A test holds the German figures. Question 9 explains when each basis applies.

## 6. Is the gas factor official?

**Found.** Yes. The RVO fuel list of January 2026 gives 31.65 MJ per m³ and 56.2 kg CO2 per GJ. Multiplied, that is 1.779 kg per m³, the factor in the model. The list gives petrol and diesel per kilogram and no density, so it does not settle the factor per litre.

**Changed.** A test now derives the gas factor from the RVO list.

## 7. May the figures be reused?

**Found.** Yes, with credit. PBL and CBS both publish under CC BY 4.0. Both ask to be named as the source. Both say a derived work must not suggest that they endorse it. The CBS logo is not covered.

**Changed.** The page, the README, the Tableau caption and the Notion text now credit PBL and CBS and say that neither endorses this work.

## 8. Is compensation coming?

**Found.** No general compensation. The approved Dutch Social Climate Plan holds about €960 million to 2032 for targeted help. PBL names a lower energy tax or excise duty as an option when the carbon price is high. I found no decision on that.

**Changed.** Nothing. The compensation field stays empty by default.

## 9. When does the bio part of fuel count as zero?

**Found.** Only with proof from the supplier. The EU monitoring guidance counts emissions as released fuel × unit conversion × scope factor × emission factor. The explanatory note to the Dutch regulation says a supplier may report zero for sustainable biofuel only if it shows the biomass fraction and the sustainability itself. Fuel without that proof is treated as fossil.

The note describes chains of three parties, where the supplier that releases the fuel lacks the data of the blender. It cites an estimate of the emissions authority NEa: about half of deliveries to road transport and inland shipping use such a chain. The government considered a national fix with renewable-fuel units and rejected it.

**Changed.** The tool has a switch "Brandstof telt als": blend or fully fossil. The model takes `fuel_basis`, and `data/fuel_basis_sensitivity.csv` shows both. The default stays the blend, because that matches PBL's tables.

## 10. Are the fossil factors from a source?

**Found.** Yes. The list of CO2emissiefactoren.nl holds four rows in one table: petrol E10 at 2.176, fossil petrol at 2.414, diesel B7 at 2.468 and fossil diesel at 2.652 kg per litre, tank to wheel. The blend rows are marked "2020 blend".

**Changed.** Nothing in the numbers. The share of biofuel in 2028 may differ from the 2020 blend, so the true figure can fall between the two bases.

## 11. Could the start slip again?

**Found.** It is contested. In the talks on the wider review of emissions trading, ten member states pushed to add a further delay of ETS2: Poland, Italy, Greece, Czechia, Slovakia, Hungary, Romania, Bulgaria, Cyprus and Estonia. The presidency and seven states, the Netherlands among them, opposed it. The environment ministers reached no position on 11 and 12 December 2026. Their next meeting is on 12 March 2027. Without a new decision the law stands, and ETS2 starts on 1 January 2028.

**Changed.** The tool and the README now name this risk. The futures price fell from €59 to €43.50 in the week after the failed meeting. No source I opened ties the two together; the link is my reading.

## 12. Does an independent Dutch forecast agree?

**Found.** Yes. TNO's forecast of the household energy bill (September 2026) takes PBL's middle path. It counts ETS2 at €0.13 per m³ of gas in 2028, €0.14 in 2029, €0.16 in 2030 and €0.17 in 2031, before VAT and in prices of 2026. The model gives €0.126, €0.139, €0.153 and €0.169 in prices of 2025.

TNO also carries the rise on to 2031. That supports the model's assumption for the first year after 2030, and no further. TNO puts the effect on the average bill at €105 in 2028 and €122 in 2031, and at €144 and €186 for homes with a gas boiler.

**Changed.** A test holds TNO's four figures. The method notes that TNO lets gas use fall, from 880 m³ in 2026 to 724 m³ in 2030, while the model holds use constant.

## 13. What happens to fixed gas contracts?

**Found.** The regulator ACM said on 6 August 2026 that suppliers may not offer fixed gas contracts whose price can rise when ETS2 starts. Suppliers that had such clauses removed them. A fixed price may change for three reasons only: grid costs, energy tax and VAT. The page says nothing on variable contracts.

**Changed.** The tool says so. A household with a fixed contract meets the carbon price when it signs the next one.

## 14. Who is hit hardest?

**Found.** PBL names renters who depend on a landlord for insulation, people who cannot pay for measures up front, and low-income households that need a car where public transport is thin. It cites CE Delft: about 400,000 households are vulnerable to transport poverty in 2030, and 24,000 more households fall into energy poverty at a price of €60 a tonne. TNO counts 113,000 to 270,000 low-income households with high fuel costs.

PBL's figure of €0 to €10 a month for 2028 is the cost that businesses pass on, not the direct price for a household.

**Changed.** Nothing in the numbers. The tool gives one household its own figure and does not rank groups.

## 15. What support is planned?

**Found.** The letter to parliament of 6 February 2026 lists five measures for the Dutch Social Climate Plan: advice and fixers through the Energiehuis, interest-free loans of the Nationaal Warmtefonds, an end to energy labels E, F and G in rented homes from 1 January 2029, fixteams for micro-entrepreneurs, and a Publiek Energiefonds. The last one is temporary income support for low-income households with high energy costs. Question 21 compares this with the funding approved in December.

PBL lists a flat payment per person as an option that keeps the price signal. It notes that the previous cabinet rejected a matching cut in energy tax and excise.

**Changed.** The tool names the Publiek Energiefonds as part of the plan of February, see question 21.

## 16. How serious is the push for a delay?

**Found.** It runs at the highest level. The prime ministers of Poland, Hungary, Slovakia and Czechia wrote to the Commission president in late November 2026. They asked for a delay to 2030. Eight climate ministers wrote to the climate commissioner on 23 November: the Netherlands, Germany, Denmark, Finland, Luxembourg, Portugal, Spain and Sweden. They asked for a start in 2028 without delay or weakening.

The first auctions of allowances are planned for January 2027. On 21 December 2026 the Czech prime minister asked the Commission to postpone them. The report I read gives no answer from the Commission.

**Changed.** The tool names both camps and the auctions. The first auction gives a price from a real sale, so the market path should be renewed after it.

## 17. How does the carbon price compare with taxes that exist?

**Found.** PBL expresses the current taxes per tonne of CO2, in prices of 2026: €360 for the excise on petrol, €211 for diesel and €338 for the energy tax on natural gas. The petrol figure becomes €427 in 2028 if the temporary excise cut ends. PBL puts the rise at the pump at 9 to 11% for petrol in the middle path, before VAT.

PBL gives the rise for gas as €0.10, €0.15 and €0.24 per m³ in its three paths. The model gives €0.101, €0.153 and €0.240.

**Changed.** The tool shows the two tax figures as a comparison. Nothing changed in the numbers.

## 18. What does the state earn, and what goes back?

**Found.** A letter to parliament of 15 December 2025 puts the cost of the one-year delay at €4,103 million in 2027, as a first estimate. I read that as the revenue the budget counted on for one year. The letter says the revenue goes to general funds, and that the Netherlands already spends more on buildings than ETS2 brings in. The Social Climate Plan holds €960 million over seven years, about €137 million a year (my sum), or 3% of that revenue.

**Changed.** Nothing. This is context for readers who ask where the money goes.

## 19. Do people know about this, and does a Dutch calculator exist?

**Found.** I found no survey of how many Dutch households know ETS2. Several websites say most people do not, without a source. One search for a Dutch calculator found news articles and explainers, and no tool that takes a household's own use. The Flemish government shows four example households; its page did not load for me.

**Changed.** The Notion text said most households had not heard of ETS2. I removed that sentence, because I cannot support it.

## 20. What does a typical measure save?

**Found.** A sheet of ASN Bank gives figures of Milieu Centraal of March 2025 for a terraced house without insulation, at a gas price of €1.42 per m³ and with costs from an RVO overview of January 2025.

| Measure | Saving a year | Cost | Subsidy |
| --- | --- | --- | --- |
| Cavity wall insulation | €250 | €800 | €400 |
| Floor insulation | €120 | €2,050 | €520 |
| Pitched roof insulation | €460 | €5,500 | €1,700 |
| HR++ glass, replacing single glass | €340 | €4,400 | €1,000 |
| Hybrid heat pump, moderate insulation | €510 | €6,200 | €2,125 |

The subsidy amounts assume two or more measures; with one measure the subsidy is half. Milieu Centraal says a hybrid heat pump saves 60 to 70% of the gas used for heating.

**Changed.** The tool has four example measures. The m³ are the euros divided by €1.42 (my sum). The hybrid heat pump is not an example, because its saving includes extra electricity that the tool does not count.

## 21. Is the Publiek Energiefonds in the approved funding?

**Found.** Not by name. The government news item of 16 December 2026 on the approved European funding names four items: energy coaches and fixers through the Energiehuis (about €329 million), fixteams for small businesses (€36 million), interest-free loans of the Nationaal Warmtefonds (€360 million), and a further €157 million for a subsidy on second-hand electric cars for low incomes. The total is about €960 million to 2032. The item does not mention the Publiek Energiefonds or the energy labels. It says nothing on general compensation.

**Changed.** An earlier version of the tool said the plan "holds" the Publiek Energiefonds. That was too firm: it rested on the letter of February. The tool now says the fund was in the plan of February and is not named in the news on the approval. "No general compensation" became "no general compensation is decided", because I found no decision either way.

## 22. Does the Commission's own page on the Dutch plan name the Publiek Energiefonds?

**Found.** No. The Commission's page on the Dutch Social Climate Plan (read on 25 December 2026 in a copy stored on 16 December) lists loans for home renovation of up to €10,000, loans for apartment buildings, energy coaches and fixers, fixteams for microenterprises, and up to €6,000 for a second-hand electric car when an old fossil car is scrapped. It also names one reform: energy labels E, F and G are phased out for rental homes from 1 January 2029. The plan totals €959 million for 2026 to 2032, of which €719 million comes from the fund. The page names no public energy fund and no direct income support.

**Changed.** Nothing in the tool; its text already says the fund is not named in the news on the approval. This is a second source for that. A page that summarises a plan can leave a measure out, so the plan itself is still the final check.

## 23. Do the January auctions go ahead?

**Found.** Not settled. A news article of 22 December 2026 (The Eastern Herald) gives 18 January 2027 as the date of the first auction on the European Energy Exchange and says the Commission has confirmed the revised auction calendar. The Czech prime minister asked on 21 December that the auctions do not go ahead. The article reports no public answer from the Commission and says it is unclear whether the date can move without a change to the auctioning rules. I did not open the auction calendar itself.

**Changed.** Nothing. The market path is renewed after the first auction.

## 24. Why did the futures price fall to 43.50?

**Found.** No confirmed reason. Advantag's weekly item of 21 December 2026 gives the fall from 59.00 to 43.50 in its table and no explanation. The same article of 22 December cites two reference values close to the new price: the European Central Bank's baseline of September at €46 a tonne, and the Commission's guidance for the social climate plans at €30 to €60 in 2023 prices. I still have one source for the price itself.

**Changed.** Nothing. The tool shows the price with its date and calls the path a snapshot.

## 25. Is 18 January 2027 confirmed by an official source?

**Found.** Yes. The European Commission's news item of 16 December 2026 says the auctions of ETS2 allowances start on 18 January 2027, on Mondays, Tuesdays and Thursdays from 1pm to 3pm. The European Energy Exchange gives the same date on its page for these auctions. The Commission's item adds that the 2027 volume holds 140 million allowances for the Social Climate Fund plus the volumes of member states that have put the surrender obligation and the penalties into national law. States that finished this only recently are added in a further adjustment in January 2027, before the auctions start. The item names no countries, so I do not know whether Dutch volumes are in.

**Changed.** Nothing in the tool. Question 23 rested on a news site; this is the official date. Whether the Czech request changes it is still open.

## 26. Is there a survey of how well people know ETS2?

**Found.** Not for the Netherlands; I searched twice. For Germany there are two, both read through Clean Energy Wire. A survey by the heat pump company Aira (article of 24 April 2025) found that nearly a quarter of respondents had not heard of the reform and that a large majority could not predict the cost increase; 9% had already taken measures and another 19% planned to. The article gives no sample size, and Aira sells heat pumps. A survey of the Hans Böckler foundation on the German national CO2 price found that three in four citizens felt poorly informed and that respondents guessed the yearly cost at about €400 where the foundation calculated €190; I read this one only in a search result. Several Dutch sites write that most people do not know ETS2, without a source.

**Changed.** Nothing. The Notion text and the tool make no claim about awareness, and should not until a Dutch survey exists.

## 27. More figures to set the result against

Every figure in this question comes from a search result or its excerpt, not from a page I opened, unless it says "opened". Open the source before quoting one.

| Figure | Value | Source |
| --- | --- | --- |
| Average gas use of a home in 2025, all homes | 790 m³; 1,180 m³ in 2019 | CBS, as quoted by Installatie.nl |
| The same by type, 2025 | apartment 550, terraced 770, corner 890, semi-detached 1,010, detached 1,260 m³ | CBS, as quoted by two comparison sites |
| Homes without natural gas | 12% | CBS, as quoted by Installatie.nl |
| Effect of ETS2 on euro-area inflation | +0.2 percentage point in 2028 and in 2029 | Eurosystem staff projections, December 2026 |
| What Dutch households and firms pay in 2030 at €57 a tonne | €2.6 billion | PBL 2026 |
| What the state expects from the auctions in 2028 | about €4 billion | PBL 2026 |
| Social Climate Fund, all member states, 2026 to 2032 | €86.7 billion; €720 million for the Netherlands | PBL 2026 |
| Price and volume in the state budget of 2025 | €56.1, €57.2 and €58.3 a tonne for 2027 to 2029; 64.5, 46.3 and 38.2 million allowances | Budget of Climate and Green Growth 2025 |
| Petrol in the middle path, per litre | +€0.20, or about €160 a year for one petrol car | CE Delft for Energie-Nederland, August 2026 |
| Low-income households with a fossil car | 422,000 now, 403,000 expected in 2030 | CE Delft 2025 |
| Extra heating cost a year at €60 a tonne (opened) | about €17 in Germany and other states that already price carbon in buildings; €100 to €400 in Poland, Hungary and Slovakia | Bertelsmann Stiftung, 22 January 2026; the page does not name the Netherlands |

**Checks against the model (my sums).**

- €2.6 billion at €57 a tonne is 45.6 million tonnes. The budget counts on 46.3 million allowances for 2028. The two agree.
- The model gives 18.7 cents a litre of petrol at €86 without VAT and 22.6 cents with VAT. CE Delft's 20 cents lies between them; the excerpt does not say whether VAT is in.
- CBS's averages over all homes (790 m³) are lower than the example homes in the tool (928 m³ for the average home heated with gas). The CBS figure counts homes on district heating and homes without gas. The tool's figure is for homes heated with gas, so the two do not conflict, but a reader who fills in the CBS average gets a lower cost.

**Changed.** Version 3.7 shows the 2025 averages by home type next to the gas field. I opened the CBS table (81528NED, changed on 31 August 2026) for that: 790 m³ for all homes, apartment 550, terraced 770, corner 890, semi-detached 1,010, detached 1,260. The page marks 2025 with an asterisk; I read that as provisional. I did not see the definitions, so that the figure includes homes without gas rests on the table's district-heating column and on a secondary site.

## 28. Which reports are new since the tool was built?

**Found.** Five, read on 25 December 2026.

- **Jacques Delors Institute, "Reforming the EU ETS", December 2026 (opened, first part only).** The states that want ETS2 moved to 2030 hold 35.5% of the EU population with their allies, enough for a blocking minority. Only 17 member states have fully transposed what is needed to start the auctions; the authors expect a partial start with those states, which would weaken price formation. They propose a conditional opt-out until 2031 for states with a national carbon tax of at least €15 a tonne.
- **DNB, Najaarsraming, December 2026 (opened).** ETS2 adds 0.3 percentage point to Dutch inflation in 2028. An average household spends 4.8% of its disposable income on gas and electricity in 2026 and 5.6% in 2027 and 2028; a low-income household 10.2%, 12.0% and 11.9%.
- **PBL, Klimaat- en Energieverkenning 2026 (opened later, see questions 32 and 33).** Gives an ETS2 price for 2030, 2035 and 2040.
- **Bertelsmann Stiftung and Forschungszentrum Jülich, "Heating Up Inequality?", January 2026 (opened, first half read).** About 103 of 188 million EU households heat with gas, oil or coal. At €60 a tonne the extra heating cost averages about €61 a year per such household, at €180 about €285. The part I read has no figures for the Netherlands; it says more than half of the people in the Benelux rely on fossil heating.
- **Irish Climate Change Advisory Council, ETS2 fact sheet, updated 9 October 2026 (opened).** Collects price forecasts: €45 to €80 for 2027 to 2030 in the Commission's impact assessment, €71 to €261 in 2030 in research with the PRIMES model, and up to €149 (BloombergNEF) or €259 (Vertis) by 2030.

**Changed.** Nothing in the tool. Two things to watch: the DNB figure (0.3) is higher than the euro-area figure of the Eurosystem staff (0.2), and the count of 17 member states matters for the price that the first auctions give.

## 29. What price do the central banks assume now?

**Found.** The Eurosystem staff projections of 17 December 2026 (opened, first half read) raised the assumed ETS2 price for 2028 from €46.0 to €55.1 a tonne and keep the effect on euro-area inflation at 0.2 percentage point in 2028 and in 2029. The page did not show where the price comes from; the footnote was outside the part I read.

**Why it matters.** €55.1 is close to the low path of the tool (€57) and above the futures price of 18 December (€43.50). The projections close weeks before they are published, so the fall of the futures price in December is probably not in them. That is my reading, not something the page says.

**Changed.** Nothing. If the market path is renewed in January, compare it with this assumption.

## 30. How many countries sell in the first auctions?

**Found.** Sources differ by date, and none names the Netherlands.

- The calendar of 30 September 2026 held 293 million allowances for 2027: 140 million for the Social Climate Fund and about 153 million from the 13 member states that had fully transposed the rules (Argus and ClearBlue Markets, search results only).
- The Jacques Delors Institute (December 2026) counts 17 member states with a full transposition and 21 with a completed one; six have not transposed at all, among them the Czech Republic, Estonia, France, Hungary, Poland and Slovakia.
- The Commission's item of 16 December says more states are added in January 2027 (question 25).
- For the Netherlands, a webinar of the Dutch Emissions Authority of March 2025 says the national implementation was completed in March 2024 (search result only). That makes it likely that Dutch volumes are in, but I have no source that says so.

**Changed.** Nothing.

## 31. Do other Dutch studies give the same price effect?

**Found.** Yes. CE Delft's study for Energie-Nederland and three other trade bodies (August 2026, opened, first part read) uses PBL's middle path and comes to about €0.15 per m³ of gas and about €0.20 per litre of petrol; the high path gives about €0.32 per litre. It does not say whether VAT is in. It adds that the blending obligation for green gas, from 2027, raises the gas price by about €0.06 per m³ by 2030, and that the yearly energy cost of a home with a gas boiler rises by about 25% to 2030 from ETS2, energy tax, blending and grid tariffs together.

**Check (my sum).** The model gives 15.3 cents per m³ and 18.7 cents per litre of petrol at €86 without VAT. Both match CE Delft within 1.5 cents.

**Why it matters.** The carbon price is one of several things that raise the gas bill to 2030. The tool shows only the carbon price and says so; the blending obligation is a second, smaller surcharge that readers may mix up with it.

**Changed.** See question 34.

## 32. Does PBL give a price path beyond 2030 after all?

**Found.** Yes, in the Klimaat- en Energieverkenning 2026 (version of 26 November 2026; I read characters 0 to 200,000 and 300,000 to 400,000 of 577,450). Table 1.5 gives the ETS2 price it works with:

| Year | Price, euro a tonne | Range |
| --- | --- | --- |
| 2030 | 86 | 57 to 135 |
| 2035 | 139 | 57 to 202 |
| 2040 | 223 | 57 to 303 |

The lower end is the level at which the price mechanism starts to work; PBL calls a price far below it unlikely. The upper end for 2040 comes from modelling by the European Commission that fits climate neutrality in 2050.

**Check against the tool (my sums).**

- Middle path: the tool gives €139 in 2035 (86 × 1.1⁵ = 138.5). That is PBL's figure exactly. The 10% a year is no longer only my assumption up to 2035.
- Low path: €57 flat in both.
- High path: the tool gives €217 in 2035, PBL's upper end is €202. The tool is €15 too high there. A rise of 8.4% a year from €135 gives €202.

**Changed.** Version 3.8 sets the high path to reach €202 in 2035 and names this source in the tool. The years 2031 to 2034 are filled in.

## 33. What else does the national outlook say?

**Found**, same document.

- ETS2 raises the gas price by €0.15 per m³ in 2030 (price level 2025); the variable gas price goes from €1.23 in 2025 to €1.39 in 2030 while the wholesale price falls from €0.32 to €0.22.
- At €86 [57 to 135] a tonne the pump price rises by about 16 [10 to 25] cents a litre in 2030.
- Dutch emissions under ETS2 were about 55.1 Mt in 2025 (provisional) and are 41.6 Mt [36.7 to 45.1] in 2030 in the base path; 12.9 Mt of that in buildings and 21.1 Mt in domestic mobility.
- The Netherlands has put inland shipping under ETS2; fuel for fishing is exempt. Greenhouse growers who opt in pay at most €42.50 a tonne from 2028.
- About half a million households are in energy poverty and about one million are at risk.

**Check (my sum).** The model gives 15.3 cents per m³ at €86 without VAT: the same. For petrol it gives 18.7 cents without VAT against PBL's 16; PBL's figure is one number for petrol and diesel together and the excerpt does not say how it is built.

## 34. What other surcharges hit the gas price in the same years?

**Found.** All from search results, none opened; the official tax document refused to load.

- **Blending obligation for green gas.** The Senate adopted the law on 8 December 2026; it starts on 1 January 2027. The government counts on at most 1.5 cents per m³ in 2027 and at most 9 cents from 2031, without VAT. Eneco charges 1.49 cents in 2027.
- **Energy tax on gas.** €0.60066 per m³ in 2026 and €0.61628 in 2027, without VAT.

**Why it matters (my sums).** In 2030 the carbon price in the middle path is 15.3 cents per m³ without VAT, about a quarter of the energy tax and well above the blending surcharge. The tool counts only the carbon price.

**Changed.** Version 3.8 names the blending obligation in the method section, with TNO's figures.

## 35. Is the Netherlands ready for the auctions, and where does it stand on a delay?

**Found.** Second part of the Jacques Delors Institute paper (characters 100,000 to 200,000 read).

- The Netherlands is one of 17 member states with a full transposition, and one of the 13 that could already auction on 30 September 2026. Spain, Finland, Portugal and Luxembourg were expected to follow by the end of the year.
- Six states have not transposed: Czechia, Estonia, France, Hungary, Poland and Slovakia. Romania has transposed with entry into force in 2031.
- The first quarter of 2027 should bring about 102 million allowances to auction, Social Climate Fund included; with every state on board it would have been 135 to 140 million.
- The Netherlands opposes changes to ETS2. It signed the letter of eight "Friends of the ETS" and pushed back against a start in 2030, with Germany, Finland, Portugal, Spain, Denmark and Sweden.
- Timetable: trilogues from January 2027, a political agreement aimed for in the first quarter, the Commission's updated impact assessment of ETS2 due in October 2027, start on 1 January 2028.

**Changed.** Nothing in the tool. This settles the open point on Dutch volumes as far as a secondary source can.

## 36. Where does the central bank's price come from?

**Found.** Second half of the Eurosystem staff projections (opened). Because ETS2 allowances have no meaningful trading yet, the staff take the 2028 price from the European Commission's Autumn 2026 economic forecast: €55.1 a tonne. For 2029 they assume €62, the level that would trigger extra allowances from the reserve. The cut-off for these assumptions was 27 November 2026.

**Why it matters.** The central bank does not use the futures price at all and calls the trading not meaningful. That supports how the tool treats the market path: a snapshot of a thin market, shown beside the three scenarios and not instead of them. It also explains why €55.1 and the futures price of 18 December (€43.50) differ: other source, earlier date.

**Changed.** Version 3.8 has that sentence.

## 37. What does the Bertelsmann study say about Dutch regions?

**Found.** Tables A9 and A10 of the study (second half read).

- At €60 a tonne the gas price for Dutch households rises by 8.1%, at €180 by 24.2%.
- The extra heating cost per home with fossil heating is €60 to €81 a year in most of the 40 regions at €60 a tonne. Two regions stand out: Alkmaar en omgeving (€128) and Noordoost-Noord-Brabant (€104).
- In most regions 85 to 95% of homes heat with fossil fuel; Flevoland has 62%.

**Check (my sums).** 8.1% matches the tool: €60 gives 10.7 cents per m³ without VAT, which is 8.1% of the gas price of €1.31 the tool uses. The euro amounts are lower than the tool's: 928 m³ at €60 gives €99 a year without VAT against the study's €60 to €81. The study models a synthetic population and may use a lower gas use per home; the part I read does not give it.

**Changed.** Nothing.

## 38. How many Dutch households does the carbon price push into energy or transport poverty?

**Found.** CE Delft, "Effect ETS2 op kwetsbare groepen", June 2025, for the Ministry of Social Affairs and Employment (opened, first half read). It is the analysis behind the Dutch Social Climate Plan.

- Price assumed, from the European Commission: €30 a tonne in 2027, €50 in 2028, €55 in 2029 and €60 from 2030 to 2032. That gives 13 cents per m³ of gas, 14 cents per litre of petrol and 17 cents per litre of diesel in 2030.
- Energy poverty: about 455,600 households now; about 395,500 in 2030 without ETS2 and about 420,300 with it. ETS2 adds roughly 24,000 households.
- Transport: 422,000 low-income households with a fossil car now and about 403,000 in 2030. Of those about 179,000 (111,000 to 247,000) become more vulnerable, about 152,000 more than without ETS2.
- About 80,000 micro-enterprises face higher fuel costs.

**Check (my sums).** At €60 the tool gives 10.7 cents per m³, 13.1 cents per litre of petrol and 14.8 per litre of diesel without VAT. CE Delft's 13, 14 and 17 are higher, between the tool's figures with and without VAT; the part I read does not say what is in them. The study predates the delay to 2028, so its 2027 price no longer applies.

**Why it matters.** The plan's measures were sized on €60 a tonne in 2030. The tool's middle path is €86 and the national outlook now uses €86 too.

## 39. What do market analysts expect?

**Found.** Three sources, all with an interest in the market or in a policy outcome.

- **ClearBlue Markets, 25 November 2026 (opened).** ETS2 adds 7 to 22 cents per litre before VAT; at €60 a tonne 14 to 16 cents. 31% of the 2027 auction volume comes in the first quarter. States against a delay hold 38.6% of the EU population, states asking for one 29.8%. ClearBlue sees downward pressure on the price in 2027 and in a partial start, a temporary delay as a real possibility and an indefinite one as an outlier.
- **Transport & Environment, "Making ETS2 work", December 2025 (opened).** Collects forecasts: Veyt below €40 in 2027 under the reformed reserve; BloombergNEF €63 at the start, about €100 by 2030 and €126 by 2031; ClearBlue about €103 by 2030 and about €214 by 2035. France's carbon tax on road fuel is €44.6 a tonne and Germany's corridor for 2026 is €55 to €65.
- **European Commission, Autumn 2026 Economic Forecast (search result only).** Assumes €55 a tonne in 2028: the average of €49 from a Commission estimate and €61, the trigger level of the reserve in current prices.

**Check.** The tool's three scenarios for 2030 (57, 86, 135) bracket the analysts' central figures for 2030 (about €100 to €103). ClearBlue's €214 for 2035 is above PBL's upper end of €202 (question 32) and close to the tool's present high path of €217.

**Changed.** Version 3.8 says in the method section that one market analyst is above the high path in 2035.

## 40. Does TNO's forecast of the energy bill give the same amounts?

**Found.** TNO, "Prognose energierekening huishoudens 2026-2031", September 2026 (opened again for this question; characters 0 to 100,000 of 103,991 read). Amounts are in prices of 2026.

| Group | Homes in 2028 | Gas use 2026 → 2031 | ETS2 cost 2028, 2029, 2030, 2031 | Green gas cost 2027 → 2031 |
| --- | --- | --- | --- | --- |
| All households | 7.9 million | 880 → 704 m³ | €105, €110, €114, €122 | €15 → €66 |
| Gas boiler | 5.5 million | 1,135 → 1,075 m³ | €144, €157, €169, €186 | €20 → €101 |
| Hybrid heat pump | 0.7 million | 531 m³ | €69, €76, €84, €92 | €10 → €50 |
| Electric heat pump | 1.3 million | 0 | 0 | 0 |
| District heating | 0.6 million | 0 | €0, €92, €101, €111 | €0 → €45 |

Per m³ TNO uses €0.13, €0.14, €0.16 and €0.17 for 2028 to 2031, without VAT, and for green gas €0.02 in 2027 rising to €0.09 in 2031.

**Check (my sums).** The price per m³ agrees: the tool's middle path gives 12.6, 13.9, 15.3 and 16.9 cents without VAT for the same years, within one cent of TNO.

**Correction.** An earlier version of this note said the yearly amounts for a home with a gas boiler matched the tool within €4. That was a coincidence and I withdraw it. TNO's €144 is 1,110 m³ × €0.13 without VAT. The tool's €142 is 928 m³ with VAT. The two differences cancel. On TNO's gas use the tool gives €174 with VAT for 2028.

**Why it matters.**

- The price per m³ is confirmed by a second national institute.
- TNO's home with a gas boiler uses 1,135 m³ in 2026; the tool's "average home heated with gas" uses 928 m³ (CBS, January 2026). The CBS figure is for a different group and I have not checked how each is measured, but the gap is about 20% and the tool's label invites the comparison. The label or the number needs another look.
- District heating: TNO shows an ETS2 cost from 2029, through the tariff that follows the gas price. That fits question 41.

## 41. What does the carbon price do to homes on district heating?

**Found.** Trinomics and Blueterra for the Ministry of Economic Affairs and Climate, "ETS2 en de bijmengverplichting groen gas: impact op warmtenetten", 19 June 2026 (opened, first two thirds read).

- Central price for 2028: €59 a tonne, the inflation-adjusted trigger level; €30 and €100 as sensitivities.
- The maximum variable heat tariff follows the gas price. It rises by €3.41 per GJ from ETS2 and by €4.02 per GJ with the blending obligation.
- The blending obligation adds about €0.02 per m³ of gas in 2028 and about €0.09 by 2031.
- About 85% of heat supply does not use the fuels that ETS2 prices; for those networks the higher maximum tariff is extra margin.

**My sum.** At the report's 33 GJ per small consumer, €3.41 per GJ is about €113 a year.

**Why it matters.** The tool tells people on district heating nothing. Their bill can rise too, through the maximum tariff, although their home burns no gas. That deserves a sentence in the method section; a field for district heating would need more than this one report.

## 42. Older papers that explain the forecasts

**Found.**

- **Jacques Delors Institute, "Delivering the ETS2", November 2025 (opened, most read).** The Commission's own figure of 2021 was €48 a tonne in 2030, or about 11 cents per litre of petrol and 13 of diesel. The Netherlands has about 4.2% of the emissions under ETS2. The delay cut the Social Climate Fund from €65 to €54.6 billion.
- **TNO, fact sheet on energy poverty (search result only).** 511,000 households in energy poverty and one million vulnerable to it.
- **Veyt, September 2025 (search result only).** About €85 in 2027, €147 in 2030 and €211 in 2034, before the reform of the reserve and the delay.
- **Homaio (search result only).** A base case of €222 in 2030 and a low-emissions case of €112; a firm that sells carbon allowances to investors.
- **European Commission, Autumn 2026 forecast.** The first 100,000 of 884,323 characters hold nothing on ETS2; the passage on the price is further on and I have it only from a search excerpt.

**Changed.** Nothing.

## 43. More reports read in the same round

- **TNO and CBS, "Energiearmoede in Nederland 2019-2025", 23 July 2026 (opened, most read).** Energy-poor households: 785,000 in 2019, 306,000 in 2023, 502,000 in 2024 and an estimated 503,000 in 2025 (6.0%). Households at risk: 959,000 in 2025. Energy-poor households spend 11.5% of their income on energy, all households 4.8%. The part I read does not mention ETS2.
- **European Parliamentary Research Service, briefing on ETS2, version of September 2026 (opened).** Cap of 1,036 million allowances for 2027, falling by 5.1% a year and by 5.38% from 2028. Forecasts for 2030: Veyt slightly above €60 with the changes to the reserve and the delay, BloombergNEF €149, Vertis €112 to €259; an updated BloombergNEF figure of €78 by 2028. At least 21 member states had notified transposition by July 2026. The updated cap for 2028 is due by 30 June 2027.
- **Bruegel, "Making the best of the new EU Social Climate Fund", 3 April 2025 (opened).** At €60 a tonne a gas boiler costs about €162 more a year and a coal boiler about €350. Higher-income countries get too little from the fund to cover even the lowest income decile.
- **Dutch government, Klimaat- en Energienota 2026 (opened, first fifth read).** One mention of ETS2 in that part; €193 million reserved for the Noodfonds Energie.

**Check (my sum).** Bruegel's €162 at €60 a tonne equals about 1,500 m³ of gas without VAT, a European average boiler rather than a Dutch home.

## 44. What does a hybrid heat pump save, in m³ and in euros?

**Found.**

- Milieu Centraal's page on the hybrid heat pump (changed 12 November 2026, opened again on 25 December): 60 to 70% of the gas used for heating. The copy I read held no m³, no kWh and no euros; its tables did not come through.
- The sheet of ASN Bank with Milieu Centraal's figures of March 2025 (question 20): a net saving of €510 a year, a cost of €6,200 and a subsidy of €2,125 for a terraced house with moderate insulation.
- TNO's forecast (question 40): households with a hybrid heat pump use 531 m³, households with a gas boiler 1,135 m³.
- RVO, "ISDE: wat wijzigt er vanaf 2027?" (checked by RVO on 21 December 2026, opened): air-to-water heat pumps get €120 per kW from 2027, down from €225. Worked example for a smart 4 kW unit with label A+++: €1,025 + 4 × €120 + €250 + €200 = €1,955. Applications open on 5 January 2027. A unit bought on or before 31 December 2026 keeps the 2026 rate.
- Other figures, from search results only: Vereniging Eigen Huis about €470 a year for a terraced house; Rabobank 720 m³ at a use of 1,200 m³ and a saving of 60%.

**My sums.** 1 − 531 ÷ 1,135 = 53%. 53% of 1,011 m³ = 536 m³. 536 × €1.42 − €510 = €251 of extra electricity. €6,200 − €1,955 = €4,245.

**Weak points.** TNO's two groups are different homes, so the ratio is not a measured saving. Milieu Centraal's €510 is for a home with moderate insulation, the other examples for a home without. The page heading above RVO's example says "after proposed changes", though the page cites the publication of 27 November 2026.

**Changed.** Version 4.0 has the hybrid heat pump as a fifth example, with these three numbers and the caveat in the method text.

## 45. What support can a household get?

**Found.**

- Salaris Vanmorgen, 17 December 2026 (opened, stored copy of 18 December), on a letter to parliament of the housing ministry that I did not open: the European Commission approved the Dutch Social Climate Plan. €720 million comes from the European fund; with 25% national co-financing about €960 million. Five measures: Energiehuis (€247 million), Nationaal Warmtefonds (€270 million), phasing out labels E, F and G in rented homes from 2029 (no money asked), fixteams for micro-entrepreneurs (€27 million), and the subsidy on used electric cars (€157 million). €18 million is for running the plan. Energiehuis, fixteams and the car subsidy are expected to start in the first half of 2027.
- These amounts are the European share. The government's news item of 16 December (question 21) gives larger amounts for the same measures, which I read as including the national share. I have not seen a table that says so.
- Elektrischeauto.nl, 17 December 2026 (opened): the draft regulation of 5 November 2026 gives €6,000 at an income of €13,300 to €28,800 and €4,000 from €28,800 to €37,400, for 2027. The amounts fall by €100 a year to 2030. The old car must have emission class 0 to 4 and be scrapped; the electric car must come from a recognised dealer, with an original list price of €12,000 to €60,000. Total budget €209.6 million. The scheme is not open and the conditions are not final.
- The Commission's page on the plan (question 22): loans for home renovation of up to €10,000.
- From a search result only: an answer to parliamentary questions says borrowers of the Nationaal Warmtefonds with an income up to €60,000 pay 0% interest. The tool does not use this.

**Changed.** Version 4.0 has a block "Steun en regelingen" with six cards. It gives the state of 25 December 2026 and says that amounts and conditions can change.

## 46. What can a renter do?

**Found.**

- The Hague's page on the "initiatiefrecht" (changed 24 September 2026, opened): a renter of a private landlord may ask for roof, wall, window and floor insulation, or a new boiler in place of one older than ten years. The renter must accept a higher rent, in proportion to the cost. A landlord may not simply refuse; the renter can go to court.
- From search results only: an answer to parliamentary questions says the right also holds for renters of housing corporations; a bill to widen it was in consultation in 2026.
- Aedes, the association of housing corporations (page of 8 November 2024, updated 20 February 2026, opened): energy costs of renters will rise, most of all for low incomes and poorly insulated homes. The page still gives 2027 as the start of ETS2.
- Block heating: an answer to parliamentary questions (search result only) says the variable costs are settled through the service charges.

**Changed.** The choice "Your situation" has routes for rented homes and block heating. The sum is the same; the text says who decides on measures and where the cost shows up.

## 47. What can the tool say to homes on district heating?

**Found.** Nothing new since questions 40 and 41. TNO gives €0 for 2028 and €92, €101 and €111 for 2029 to 2031, in prices of 2026. I have not checked whether these include VAT.

**Changed.** The route "district heating" sets gas to zero and shows TNO's three amounts beside the total. They do not follow the chosen price path, and the text says they are not in the total.

## 48. Is 53% too low for a hybrid heat pump?

**Found.**

- Solar Magazine, 16 June 2026 (opened, stored copy), on the Installatiemonitor 3.0 of RVO, Netbeheer Nederland and Techniek Nederland, carried out by BDH: in more than 6,000 homes, users of a hybrid heat pump use 78% less gas for heating. The article's example home uses 1,000 m³ for heating and 200 m³ for hot water with a boiler; yearly cost falls from about €1,440 to about €1,033, a saving of €407. The homes are larger than average (about 175 m² against 120 m²), all owner-occupied, and 93% have solar panels. I did not open the report itself.
- Solar Magazine, 26 November 2024 (opened), on a study of W/E Adviseurs for RVO: 70% on average against a gas boiler. The article does not say whether that is heating gas or all gas, and gives no m³ or kWh.

**My sum.** 78% of 1,000 m³ is 780 m³, or 65% of the example home's 1,200 m³. The tool takes 53% of all gas.

**Why it matters.** The tool's gas saving is lower than these measurements, so its payback time for the hybrid heat pump is on the long side. The measured homes are not typical, and the €407 in the article is below Milieu Centraal's €510, so I did not raise the number.

**Changed.** Version 4.0.1 names the measurements in the method text and says the tool is on the cautious side. Question 49 corrects this.

## 49. What does a hybrid heat pump use and save, measured?

**Found.**

- Installatiemonitor 3.0, BDH for RVO, 15 June 2026 (opened, text read; the figures are pictures I did not see). Worked example: gas from 1,200 to 420 m³, 2,017 kWh of extra electricity, yearly cost from €1,440 to €1,028, a saving of €412. The summary of the same report says €1,033 and €407. Rule of thumb in appendix G: 2.6 kWh for each m³ saved. Prices used: €1.20 per m³ and €0.26 per kWh, VAT included. The seasonal efficiency of the hybrid units is 3.4.
- The earlier round, January 2022 (opened): 755 m³ saved and 1,583 kWh extra, so 2.1 kWh per m³. That was a smaller group and another method.
- CBS table 85592NED (changed 8 December 2026, opened): electricity in January 2026 €0.1497 delivery plus €0.11085 energy tax, €0.26 together. In November 2026, provisional, €0.28.
- Limits named in the report: homes of about 175 m² against 120 m² on average, owner-occupied, few apartments, 93 to 95% with solar panels.

**Correction.** Question 48 and version 4.0.1 said the tool was on the cautious side. That was wrong for the money. The tool counted a net saving of €451 a year; the measurements give €407 to €412 for a home that uses more gas. The electricity derived from Milieu Centraal's €510 was too low: €251 for 536 m³, where 2.6 kWh per m³ gives €362.

**Changed.** Version 4.1 uses 65% and 2.6 kWh per m³. For the terraced house: 657 m³, €444 of electricity, a net saving of €417 a year. Payback 10.2 years without the carbon price; 8.5, 7.9 and 7.0 years in the low, middle and high path of 2030.

## 50. Do TNO's amounts include VAT?

**Found.** No. TNO's report (opened again) has VAT as a separate row in every table. It does not say so in words, but the sum fits: for a home with a gas boiler in 2026, 21% of the other rows together (€1,976) is the €415 in the VAT row.

**Changed.** The tool showed €92, €101 and €111 for district heating beside a total with VAT. It now shows €111, €122 and €134.

## 51. Who borrows without interest?

**Found.** Consumentenbond, page on the Nationaal Warmtefonds (opened; interest rates of 19 November 2026): 0% when the combined taxable income is below €60,000, up to €29,000. Above that, 4.57 to 5.02%. People who cannot carry the monthly cost can borrow up to €10,000 at 0%, with no repayment in the first five years. The search result of the same page gave €28,000; I used the page itself.

**Changed.** The card gives the income limit and both maximums.

## 52. What does the green gas obligation add?

**Found.**

- The Senate adopted the law on 8 December 2026 (government news item, opened): about 1% green gas in 2027, about 5% from 2031. The item gives no prices.
- TNO's tables (opened): €32, €47, €69 and €101 a year for 2028 to 2031 for a home with a gas boiler, before VAT. Divided by its gas use: 2.9, 4.3, 6.4 and 9.4 cents per m³.
- The government's maximum (Welingelichte Kringen, 6 December 2026, opened): 1.5 cents in 2027 and 9 cents from 2031, before VAT. The government expects less.

**My sum.** The terraced house pays about €79 in 2030 with VAT, next to €187 for the carbon price on gas in the middle path.

**Changed.** The tool shows the surcharge on a line of its own and leaves it out of the total.

## 53. Are the fuel factors still current?

**Found.** No. On 1 January 2027 I opened the list of CO2emissiefactoren.nl again, with the history of each row. The factors in the tool were those of 1 January 2023. The list changed on 1 January 2025, and the lists for 2026 and 2027 hold the same values.

| kg CO2 per litre, tank to wheel | List of 2023 | List of 2025, 2026 and 2027 |
| --- | --- | --- |
| Petrol E10 | 2.176 | 2.139 |
| Diesel B7 | 2.468 | 2.462 |
| Petrol, fossil | 2.414 | 2.374 |
| Diesel, fossil | 2.652 | 2.646 |

**Correction.** Questions 5 and 10 use the old values. At €65 a tonne, before VAT, the model now gives 13.9 cents per litre of petrol and 16.0 cents of diesel for the blend, and 15.4 and 17.2 cents on the fossil basis. Fully fossil still costs about 11% more for petrol and 7% more for diesel.

**Why it matters.** The example household pays €31.27 a month in the middle path of 2030, not €31.54. The largest difference from PBL's petrol table goes from just within 6% to 6.05%. The German diesel figure is 0.201 cent away. Both publications came out after the list changed (22 December 2025 and 11 May 2026), so the old factors are no reason to keep the old limits. I widened them just enough: from 6% to 6.1%, and from 0.2 to 0.21 cent.

**Changed.** Version 4.3 uses the four new factors.

## Still open

- A second source for the futures price of 18 December 2026, and a confirmed reason for its fall (question 24).
- Whether the Council or the Parliament adds an ETS2 delay to the review in 2027, and whether the auction of 18 January 2027 goes ahead; the date is official (questions 23 and 25).
- The Commission's updated impact assessment of ETS2, due in October 2027 (question 35).
- Why the Bertelsmann study gives a lower yearly amount per Dutch home than the tool (question 37).
- Why CBS and TNO differ by about 20% on the gas use of a home with gas; version 3.9 shows both (question 40).
- A survey of how well Dutch households know ETS2; only German surveys found (question 26).
- Whether the Publiek Energiefonds is part of the approved Social Climate Plan; two summaries do not name it (questions 21 and 22), the plan itself is not read.
- PBL's price path beyond 2035 by year; the national outlook gives 2030, 2035 and 2040 (question 32).
- The blend that suppliers will sell in 2028, and how much of it they can prove.
- Whether Dutch suppliers will show the carbon cost as a separate line on the bill.
- Whether the Netherlands has fully transposed the ETS2 directive. The briefing says at least 21 member states had notified measures by July 2026 and does not name them.
- Measurements of a hybrid heat pump by home type; the averages are for larger homes than the terraced house (question 49).
- The final regulation for the subsidy on a used electric car, and its opening date (question 45).

"""Makes en/index.html, the English page, from index.html, the Dutch page.

The two pages share one set of logic: this script only swaps the text. A Dutch sentence that changes
without its English twin stops the script, on purpose.

Run after every change of index.html:  python tools/make_english.py
"""
import hashlib, json, re
from pathlib import Path

LOCK = Path(__file__).with_name('make_english.lock')


BULLETS = [
    'The carbon price is officially called ETS2. Suppliers of gas and fuel buy emission allowances and pass the cost on in their price.',
    'Cost is your use × the emissions per unit × the carbon price. The tool uses 1.779 kg of CO2 per m³ of natural gas, 2.139 kg per litre of petrol and 2.462 kg per litre of diesel. The factor for natural gas also follows from the fuel list of RVO: 31.65 MJ per m³ × 56.2 kg of CO2 per GJ.',
    'For petrol and diesel that is the blend at the pump (E10 and B7), in which the bio part does not count. PBL assumes 8 to 10% biofuel for 2030, so the surcharge can turn out a little lower.',
    'Biofuel counts as zero only when the supplier itself proves the bio share and its sustainability. If it cannot, the fuel counts as fossil. According to the explanatory note to the Dutch regulation, the emissions authority estimates that about half of the deliveries to road transport and inland shipping pass through a chain in which that proof is missing.',
    'So also try ‘Fully fossil’ under ‘Fuel counts as’. Petrol then costs about 11% more and diesel 7%: 2.374 and 2.646 kg of CO2 per litre. German figures count this way: up to 15.6 cents per litre of petrol at €65 per tonne, before VAT.',
    'Three price paths come from PBL, the Dutch environmental assessment agency: €57, €86 and €135 per tonne in 2030, in euros of 2025. Low stays flat; middle and high rise by 10% a year until 2030.',
    'For 2028 and 2029 the tool counts that 10% back. For 2035 PBL gives €139 per tonne in its Climate and Energy Outlook 2026, with a range of €57 to €202. The tool fills in the years between 2030 and 2035 itself with a fixed rise a year: 10% in the middle path and 8.4% in the high path.',
    'The fourth path is the futures price for delivery in December 2028: €43.50 per tonne on 18 December 2026, rounded to €44 in the tool. On 4 December it was €67 and on 11 December €59. The source gives no reason for the fall, and little is traded in this market. The tool holds the price flat for all years, and that is an assumption too.',
    'Above about €56 per tonne extra allowances come to market, 40 million at a time, to dampen the price. The Council of the EU took that decision on 9 October 2026; the reserve stays in place after 2030. It is not a hard ceiling.',
    'Analysts differ widely. For 2030 they name prices from slightly above €60 to €149 per tonne, and one forecast runs to €259. The three paths of PBL sit inside that range.',
    'For 2035 one market analyst expects about €214 per tonne. That is above the upper end of PBL and so above the high path of this tool.',
    'The European Central Bank and the European Commission use €55 per tonne for 2028. They do not use the futures price, because there is too little trading yet.',
    'The start in 2028 is law, but it is contested. Poland, Hungary, Slovakia and Czechia asked in November 2026 for a delay to 2030. Eight countries, the Netherlands and Germany among them, want to keep 2028. The environment ministers reached no deal on 11 December 2026. Without a new decision 1 January 2028 stands.',
    'The first auctions of allowances are planned for January 2027. Then a price from a real auction will exist, next to today’s thin futures market. Czechia asked on 21 December 2026 to postpone those auctions.',
    'For comparison: according to PBL the excise duty on petrol already equals €360 per tonne of CO2, and the energy tax on natural gas €338. The carbon price comes on top.',
    'TNO’s forecast of the energy bill uses 13 cents per m³ of gas in 2028 and 17 cents in 2031, before VAT. The middle path of this tool gives the same amounts within one cent.',
    'Apart from the carbon price, gas gets dearer through the blending obligation for green gas: according to TNO 2 cents per m³ in 2027, rising to 9 cents in 2031, before VAT. The tool shows that amount separately below the result and does not count it in the total. After 2031 the tool keeps the amount of 2031.',
    'On district heating? Then you burn no gas yourself, but the maximum heat tariff follows the gas price. TNO counts on €92 in 2029, €101 in 2030 and €111 in 2031 before VAT; the tool adds 21% VAT. Choose district heating under ‘Your situation’ to see that; the amount is not part of the total.',
    'Do you have a fixed gas contract? According to the regulator ACM a supplier may not raise a fixed price during the contract because the carbon price starts. The price is then in the rate of your next contract.',
    'Before VAT the tool gives the amounts of PBL’s report for gas, and stays within 6.1% for petrol. The carbon price also carries 21% VAT.',
    'The average home with gas uses 928 m³ a year with an energy bill of €1,993 (CBS, January 2026). The gas price of €1.31 per m³ is supply plus energy tax from the same figures, divided by that use.',
    'Statistics Netherlands (CBS) counted an average of 790 m³ of gas per home in 2025: apartment 550, terraced 770, corner house 890, semi-detached 1,010 and detached 1,260 m³ (provisional figures). These include homes without gas, so a home with gas uses more on average. Your own yearly statement is the best number.',
    'The examples hold two averages. The “average home with gas” uses 928 m³ (CBS, January 2026). The “household with a gas boiler” uses 1,135 m³ with an energy bill of €2,390 (TNO, 2026). The groups and the way of measuring differ. Fill in your own use if you know it.',
    'For the hybrid heat pump the tool uses RVO’s Installatiemonitor 3.0 (2026). In its worked example gas use falls from 1,200 to 420 m³, so by 65%, and each m³ saved takes 2.6 kWh of electricity. The tool uses €0.26 per kWh. The cost is €6,200 less €1,955 subsidy in 2027 for a smart 4 kW unit. The measured homes are larger than average and nearly all have solar panels. If your unit saves 53% rather than 65%, the payback without the carbon price takes over two years longer.',
    'The payback time is the cost divided by the saving a year, without interest. With the carbon price, the surcharge of the chosen year is added to your gas price. The comparison does that for each price path separately.',
    'No general compensation is decided. The Netherlands spends about €960 million to 2032 on targeted help: energy coaches and fixers, interest-free loans and a subsidy on a second-hand electric car for low incomes.',
    'The plan of February 2026 also held a Publiek Energiefonds, with temporary support for low incomes with high energy costs. The news item on the approval of December 2026 does not name that fund.',
    'Do you rent, or do you have block heating? The carbon price works the same way: it is in the price of the gas. With block heating you pay it through the service charges. According to Aedes, the association of housing corporations, energy costs for renters will rise.',
]

# (Dutch, English). Each Dutch string must occur exactly once in the source, unless a count is given.
PAIRS = [
    ('<html lang="nl"', '<html lang="en"'),
    ('<title>CO2-prijscheck 2028</title>', '<title>Carbon price check 2028</title>'),
    ('content="Rekenhulp: wat kost de Europese CO2-prijs op aardgas, benzine en diesel (ETS2) jouw huishouden vanaf 2028? Vier prijspaden, 2028 tot en met 2035."',
     'content="Calculator: what will the European carbon price on natural gas, petrol and diesel (ETS2) cost a Dutch household from 2028? Four price paths, 2028 to 2035."'),
    ('<h1>CO2-prijscheck 2028</h1>', '<h1>Carbon price check 2028</h1>'),
    ('<p>Vanaf 2028 komt er een Europese CO2-prijs op aardgas, benzine en diesel. Vul je verbruik in en zie wat dat je huishouden kost, nu en in de jaren erna.</p>',
     '<p>From 2028 a European carbon price applies to natural gas, petrol and diesel. Enter what you use and see what it costs your household, now and in the years after. The figures are for the Netherlands.</p>'),
    ('<a href="en/">English version</a>', '<a href="../">Nederlandse versie</a>'),
    ('Extra kosten voor jouw huishouden', 'Extra cost for your household'),
    ('<span>Aardgas per maand</span>', '<span>Natural gas a month</span>'),
    ('<span id="l-auto">Benzine per maand</span>', '<span id="l-auto">Petrol a month</span>'),
    ('<p class="k">Samen per jaar</p>', '<p class="k">Total a year</p>'),
    ('Gasdeel, bovenop je energierekening', 'Gas part, on top of your energy bill'),
    ('<p class="k">Opslag per m³ gas</p>', '<p class="k">Surcharge per m³ of gas</p>'),
    ('<p class="k" id="l-pl">Opslag per liter benzine</p>', '<p class="k" id="l-pl">Surcharge per litre of petrol</p>'),
    ('<h3>Je woning</h3>', '<h3>Your home</h3>'),
    ('for="woning">Voorbeeldwoning</label>', 'for="woning">Example home</label>'),
    ('>Nieuw klein appartement<', '>New small apartment<'),
    ('>Oud klein rijtjeshuis<', '>Old small terraced house<'),
    ('>Oude grote vrijstaande woning<', '>Old large detached house<'),
    ('>Gemiddelde woning met gas<', '>Average home with gas<'), ('>Huishouden met cv-ketel (TNO)<', '>Household, gas boiler (TNO)<'),
    ('>Eigen verbruik<', '>Own use<'),
    ('<label for="gas">Gasverbruik per jaar (m³)<br><span class="note">gemiddeld in 2025: appartement 550, tussenwoning 770, vrijstaand 1.260</span></label>', '<label for="gas">Gas use a year (m³)<br><span class="note">average in 2025: apartment 550, terraced 770, detached 1,260</span></label>'),
    ('Energierekening per jaar (€)<br><span class="note">gas en stroom samen; mag leeg</span>', 'Energy bill a year (€)<br><span class="note">gas and electricity together; may stay empty</span>'),
    ('<h3>Je auto</h3>', '<h3>Your car</h3>'),
    ('for="brandstof">Auto rijdt op</label>', 'for="brandstof">Car runs on</label>'),
    ('<option value="benzine" selected>Benzine</option>', '<option value="benzine" selected>Petrol</option>'),
    ('>Stroom, of geen auto<', '>Electricity, or no car<'),
    ('<label for="km">Kilometers per jaar</label>', '<label for="km">Kilometres a year</label>'),
    ('<label for="verbruik">Verbruik (liter per 100 km)</label><input id="verbruik" inputmode="decimal" value="6,5">', '<label for="verbruik">Fuel use (litres per 100 km)</label><input id="verbruik" inputmode="decimal" value="6.5">'),
    ('Brandstof telt als<br><span class="note">bio telt alleen als nul met bewijs van de leverancier</span>', 'Fuel counts as<br><span class="note">bio counts as zero only with proof from the supplier</span>'),
    ('>Mengsel (pomp)<', '>Blend (pump)<'),
    ('>Volledig fossiel<', '>Fully fossil<'),
    ('<h3>De CO2-prijs</h3>', '<h3>The carbon price</h3>'),
    ('for="scen">Prijspad</label>', 'for="scen">Price path</label>'),
    ('>Laag (planbureau)<', '>Low (PBL)<'),
    ('>Midden (planbureau)<', '>Middle (PBL)<'),
    ('>Hoog (planbureau)<', '>High (PBL)<'),
    ('<option value="markt">Termijnmarkt</option>', '<option value="markt">Futures market</option>'),
    ('<option value="eigen">Eigen prijs</option>', '<option value="eigen">Own price</option>'),
    ('<label for="jaar">Jaar</label>', '<label for="jaar">Year</label>'),
    ('Start van de CO2-prijs<br><span class="note">in de wet: 2028; uitstel is gevraagd, niet besloten</span>', 'Start of the carbon price<br><span class="note">in the law: 2028; a delay is asked, not decided</span>'),
    ('>2028, zoals in de wet<', '>2028, as in the law<'),
    ('>2029, een jaar later<', '>2029, one year later<'),
    ('>2030, zoals vier landen vragen<', '>2030, as four countries ask<'),
    ('<label for="prijs">CO2-prijs (€ per ton)</label>', '<label for="prijs">Carbon price (€ per tonne)</label>'),
    ('Compensatie die je verwacht per jaar (€)<br><span class="note">er is geen algemene compensatie besloten</span>', 'Compensation you expect a year (€)<br><span class="note">no general compensation is decided</span>'),
    (' Reken 21% btw mee</label>', ' Include 21% VAT</label>'),
    ('Ingevuld met voorbeelden van het Planbureau voor de Leefomgeving: een oud klein rijtjeshuis en 13.000 km per jaar. Je jaarverbruik van gas staat op je jaarafrekening.',
     'Filled in with examples of PBL, the Dutch environmental assessment agency: an old small terraced house and 13,000 km a year. Your yearly gas use is on your annual statement.'),
    ('<h2>Vier prijspaden, 2028 tot en met 2035</h2>', '<h2>Four price paths, 2028 to 2035</h2>'),
    ('De CO2-prijs ontstaat op een Europese markt en staat dus niet vast. De grafiek toont de prijs per ton in vier prijspaden. De tabel toont wat elk pad jouw huishouden per jaar kost. Je keuze is gemarkeerd.',
     'The carbon price is set on a European market, so it is not fixed. The chart shows the price per tonne in four price paths. The table shows what each path costs your household a year. Your choice is marked.'),
    ('aria-label="CO2-prijs per ton per jaar in vier prijspaden"', 'aria-label="Carbon price per tonne a year in four price paths"'),
    ('aria-label="Kosten per jaar en prijspad"', 'aria-label="Cost a year by price path"'),
    ('<h2>Wat een maatregel scheelt</h2>', '<h2>What a measure saves</h2>'),
    ('Isolatie, een warmtepomp of een elektrische auto besparen gas of brandstof. Minder verbruik betekent ook minder CO2-prijs, en dus een kortere terugverdientijd.',
     'Insulation, a heat pump or an electric car save gas or fuel. Less use also means less carbon price, and so a shorter payback time.'),
    ('Voorbeeld van een maatregel<br><span class="note">isolatie: tussenwoning zonder isolatie</span>', 'Example of a measure<br><span class="note">insulation: terraced house, not insulated</span>'),
    ('>Eigen getallen<', '>Own numbers<'),
    ('>Spouwmuurisolatie<', '>Cavity wall insulation<'),
    ('>Vloerisolatie<', '>Floor insulation<'),
    ('>Isolatie van een schuin dak<', '>Insulation of a pitched roof<'),
    ('>HR++ glas (was enkel glas)<', '>HR++ glass (was single glass)<'),
    ('Gas dat je bespaart per jaar (m³)<br><span class="note">voorbeeld; neem het getal uit je energieadvies</span>', 'Gas you save a year (m³)<br><span class="note">example; take the number from your energy advice</span>'),
    ('Kosten van de maatregel, na subsidie (€)</label><input id="kosten" inputmode="numeric" value="" placeholder="bijvoorbeeld 4000">', 'Cost of the measure, after subsidy (€)</label><input id="kosten" inputmode="numeric" value="" placeholder="for example 4000">'),
    ('Je gasprijs (€ per m³)<br><span class="note">ingevuld: gemiddelde van januari 2026; kijk in je contract</span></label><input id="gasprijs" inputmode="decimal" value="1,31">',
     'Your gas price (€ per m³)<br><span class="note">filled in: average of January 2026; check your contract</span></label><input id="gasprijs" inputmode="decimal" value="1.31">'),
    (' De auto wordt elektrisch</label>', ' The car becomes electric</label>'),
    ('>Kopieer samenvatting<', '>Copy summary<'),
    ('>Deel via WhatsApp<', '>Share on WhatsApp<'),
    ('>Kopieer link met deze invoer<', '>Copy link with these inputs<'),
    ('>Afdrukken<', '>Print<'),
    ('>Voorbeeld herstellen<', '>Restore the example<'),
    ('aria-label="Samenvatting"', 'aria-label="Summary"'),
    ('<h2>Zo rekent de hulp</h2>', '<h2>How the tool counts</h2>'),
    ('Een indicatie, geen financieel advies. De echte prijs hangt af van de markt. Wie elektrisch rijdt en zonder gas verwarmt, betaalt deze CO2-prijs niet. Wat je invult, blijft alleen in deze browser bewaard.',
     'An indication, not financial advice. The real price depends on the market. A household that drives electric and heats without gas does not pay this carbon price. What you enter stays in this browser only.'),
    ('Gemaakt door Tjebbe Lodeizen. Broncode, data en toelichting staan in de repository bij deze pagina.', 'Made by Tjebbe Lodeizen. Source code, data and notes are in the repository of this page.'),
    ('<h2>Bronnen</h2>', '<h2>Sources</h2>'),
    ('Cijfers van het PBL en het CBS zijn hergebruikt onder de licentie CC BY 4.0. Het PBL en het CBS onderschrijven deze rekenhulp niet.', 'Figures of PBL and CBS are reused under the CC BY 4.0 licence. PBL and CBS do not endorse this tool.'),
    # script
    ("datum: '18 december 2026'", "datum: '18 December 2026'"),
    ("SCN = {laag: 'Laag', midden: 'Midden', hoog: 'Hoog', markt: 'Markt'}", "SCN = {laag: 'Low', midden: 'Middle', hoog: 'High', markt: 'Market'}"),
    ("FUEL = {benzine: 'benzine', diesel: 'diesel'}", "FUEL = {benzine: 'petrol', diesel: 'diesel'}"),
    ("'Termijnmarkt, ' + MARKT.datum", "'Futures, ' + MARKT.datum"),
    ("new Intl.NumberFormat('nl-NL'", "new Intl.NumberFormat('en-IE'", 5),
    ("toLocaleDateString('nl-NL'", "toLocaleDateString('en-GB'"),
    ("+ ' cent';", "+ ' cents';"),
    ("+ ' jaar';", "+ ' years';"),
    ("SCN[o.k] || 'Eigen'));", "SCN[o.k] || 'Own'));"),
    (": 'Brandstof';", ": 'Fuel';"),
    ("`bij ${eur.format(x.price)} per ton CO2.`", "`at ${eur.format(x.price)} per tonne of CO2.`"),
    ("`in ${x.year}, bij de termijnprijs van ${MARKT.datum} (${eur.format(x.price)} per ton CO2).`", "`in ${x.year}, at the futures price of ${MARKT.datum} (${eur.format(x.price)} per tonne of CO2).`"),
    ("`in ${x.year}, in het scenario ${SCN[x.scen].toLowerCase()} (${eur.format(x.price)} per ton CO2).`", "`in ${x.year}, in the ${SCN[x.scen].toLowerCase()} path (${eur.format(x.price)} per tonne of CO2).`"),
    ("'per maand. Vul een CO2-prijs in om de kosten te zien.'", "'a month. Enter a carbon price to see the cost.'"),
    ("`per maand in ${x.year}. Je rekent met een start in ${x.start}, dus in dit jaar geldt de CO2-prijs nog niet.`", "`a month in ${x.year}. You count with a start in ${x.start}, so the carbon price does not apply yet in this year.`"),
    ("'per maand. Zonder gas en zonder benzine of diesel betaal je deze CO2-prijs niet.'", "'a month. Without gas and without petrol or diesel you do not pay this carbon price.'"),
    ("`per maand extra ${where} Dat is ${eur.format(c.tot)} per jaar, ${x.vat ? 'inclusief' : 'zonder'} btw.`", "`a month extra ${where} That is ${eur.format(c.tot)} a year, ${x.vat ? 'including' : 'without'} VAT.`"),
    ("`Na ${eur.format(x.comp)} compensatie per jaar blijft ${eur2.format(Math.max(0, c.tot - x.comp) / 12)} per maand over.`", "`After ${eur.format(x.comp)} compensation a year, ${eur2.format(Math.max(0, c.tot - x.comp) / 12)} a month remains.`"),
    ("txt('l-auto', Fn + ' per maand'); txt('l-pl', 'Opslag per liter ' + (fn || 'brandstof'));", "txt('l-auto', Fn + ' a month'); txt('l-pl', 'Surcharge per litre of ' + (fn || 'fuel'));"),
    ("'Vul een CO2-prijs in, of kies een prijspad.'", "'Enter a carbon price, or choose a price path.'"),
    ("`Je rekent met een start in ${x.start}. In de wet staat 1 januari 2028; uitstel is gevraagd, niet besloten.`", "`You count with a start in ${x.start}. The law says 1 January 2028; a delay is asked, not decided.`"),
    ("'Vul het verbruik van de auto in, in liter per 100 km.'", "'Enter the fuel use of the car, in litres per 100 km.'"),
    ("'Een verbruik boven 15 liter per 100 km is ongewoon. Controleer het getal.'", "'A fuel use above 15 litres per 100 km is unusual. Check the number.'"),
    ("'Een gasverbruik boven 6.000 m³ per jaar is ongewoon voor één woning. Controleer het getal.'", "'A gas use above 6,000 m³ a year is unusual for one home. Check the number.'"),
    ("'Het planbureau geeft prijzen voor 2030 en 2035. De jaren ertussen vult de hulp zelf in.'", "'PBL gives prices for 2030 and 2035. The tool fills in the years between itself.'"),
    ("'De termijnprijs geldt voor december 2028 en beweegt sterk: van € 67 naar € 43,50 in twee weken. De hulp houdt hem voor alle jaren gelijk.'", "'The futures price is for December 2028 and moves sharply: from €67 to €43.50 in two weeks. The tool holds it flat for all years.'"),
    ("'Vul eerst een CO2-prijs in.'", "'Enter a carbon price first.'"),
    ("`In ${x.year} geldt de CO2-prijs nog niet bij een start in ${x.start}. Kies een later jaar.`", "`In ${x.year} the carbon price does not apply yet with a start in ${x.start}. Choose a later year.`"),
    ("'Je betaalt deze CO2-prijs niet, dus er valt hier niets te besparen.'", "'You do not pay this carbon price, so there is nothing to save here.'"),
    ("'Vul een gasbesparing in of vink de elektrische auto aan.'", "'Enter a gas saving or tick the electric car.'"),
    ("`Dit scheelt ${eur.format(r.saved)} per jaar aan CO2-prijs, bovenop wat je al bespaart op gas${x.ev && x.liters > 0 ? ' en brandstof' : ''}. Er blijft ${eur2.format(r.after.tot / 12)} per maand over.`",
     "`This saves ${eur.format(r.saved)} a year in carbon price, on top of what you already save on gas${x.ev && x.liters > 0 ? ' and fuel' : ''}. ${eur2.format(r.after.tot / 12)} a month remains.`"),
    ("'Vul de kosten van de maatregel in om de terugverdientijd van de gasbesparing te zien.'", "'Enter the cost of the measure to see the payback time of the gas saving.'"),
    ("`Terugverdientijd van de gasbesparing: ${jr(r.pb)} zonder CO2-prijs en ${jr(r.pbc)} met CO2-prijs. Dat is ${jr(r.pb - r.pbc)} korter.`", "`Payback time of the gas saving: ${jr(r.pb)} without the carbon price and ${jr(r.pbc)} with it. That is ${jr(r.pb - r.pbc)} shorter.`"),
    ("['Jaar', 'CO2-prijs per ton', ...cols.map(k => SCN[k] || 'Eigen prijs'), 'Jouw keuze']", "['Year', 'Carbon price per tonne', ...cols.map(k => SCN[k] || 'Own price'), 'Your choice']"),
    ("mk('th', 'Samen')", "mk('th', 'Total')"),
    ("`eigen prijs van ${eur.format(x.price)} per ton`", "`own price of ${eur.format(x.price)} per tonne`"),
    ("`termijnprijs van ${MARKT.datum}, ${eur.format(x.price)} per ton, gerekend voor ${x.year}`", "`futures price of ${MARKT.datum}, ${eur.format(x.price)} per tonne, counted for ${x.year}`"),
    ("`scenario ${SCN[x.scen].toLowerCase()} in ${x.year}, ${eur.format(x.price)} per ton`", "`${SCN[x.scen].toLowerCase()} path in ${x.year}, ${eur.format(x.price)} per tonne`"),
    ("'CO2-prijscheck 2028, samenvatting van ' + d", "'Carbon price check 2028, summary of ' + d"),
    ("`Gasverbruik: ${n0.format(x.gas)} m³ per jaar`", "`Gas use: ${n0.format(x.gas)} m³ a year`"),
    ("`Auto: ${fn}, ${n0.format(x.km)} km per jaar, ${n2.format(x.use)} liter per 100 km (${n0.format(x.liters)} liter per jaar)${x.fossil ? ', gerekend als volledig fossiele brandstof' : ''}` : 'Auto: elektrisch of geen auto'",
     "`Car: ${fn}, ${n0.format(x.km)} km a year, ${n2.format(x.use)} litres per 100 km (${n0.format(x.liters)} litres a year)${x.fossil ? ', counted as fully fossil fuel' : ''}` : 'Car: electric or no car'"),
    ("`CO2-prijs: ${how}${x.vat ? ', inclusief 21% btw' : ', zonder btw'}`", "`Carbon price: ${how}${x.vat ? ', including 21% VAT' : ', without VAT'}`"),
    ("`Extra kosten per maand: ${eur2.format(c.tot / 12)}`, `- aardgas: ${eur2.format(c.g / 12)}`, `- ${fn || 'brandstof'}: ${eur2.format(c.a / 12)}`,", "`Extra cost a month: ${eur2.format(c.tot / 12)}`, `- natural gas: ${eur2.format(c.g / 12)}`, `- ${fn || 'fuel'}: ${eur2.format(c.a / 12)}`,"),
    ("`Extra kosten per jaar: ${eur.format(c.tot)}`", "`Extra cost a year: ${eur.format(c.tot)}`"),
    ("`Het gasdeel is ${n1.format(c.g / x.bill * 100)}% bovenop een energierekening van ${eur.format(x.bill)} per jaar.`", "`The gas part is ${n1.format(c.g / x.bill * 100)}% on top of an energy bill of ${eur.format(x.bill)} a year.`"),
    ("`Na ${eur.format(x.comp)} compensatie per jaar: ${eur2.format(Math.max(0, c.tot - x.comp) / 12)} per maand.`", "`After ${eur.format(x.comp)} compensation a year: ${eur2.format(Math.max(0, c.tot - x.comp) / 12)} a month.`"),
    ("`Aanname: de CO2-prijs start in ${x.start}, niet in 2028. Uitstel is gevraagd, niet besloten.`", "`Assumption: the carbon price starts in ${x.start}, not in 2028. A delay is asked, not decided.`"),
    ("`Samen over ${x.start} tot en met 2035:`", "`Total over ${x.start} to 2035:`"),
    ("`- eigen prijs: ${eur.format(r.sum.eigen)}`", "`- own price: ${eur.format(r.sum.eigen)}`"),
    ("`Maatregel: ${n0.format(x.besp)} m³ gas minder per jaar${x.ev && x.liters > 0 ? ' en een elektrische auto' : ''}. Dat scheelt ${eur.format(r.saved)} per jaar aan CO2-prijs.`",
     "`Measure: ${n0.format(x.besp)} m³ of gas less a year${x.ev && x.liters > 0 ? ' and an electric car' : ''}. That saves ${eur.format(r.saved)} a year in carbon price.`"),
    ("`Terugverdientijd van de gasbesparing: ${jr(r.pb)} zonder CO2-prijs, ${jr(r.pbc)} met CO2-prijs.`", "`Payback time of the gas saving: ${jr(r.pb)} without the carbon price, ${jr(r.pbc)} with it.`"),
    ("'Dit is een indicatie, geen advies. De CO2-prijs ontstaat op een Europese markt en geldt vanaf 2028. Tussen 2030 en 2035 zijn de jaren ingevuld. Bronnen: Planbureau voor de Leefomgeving (2026), CBS (2026) en de termijnmarkt van ' + MARKT.datum + '.'",
     "'This is an indication, not advice. The carbon price is set on a European market and applies from 2028. Between 2030 and 2035 the years are filled in. Sources: PBL (2026), CBS (2026) and the futures market of ' + MARKT.datum + '.'"),
    ("'Kopiëren lukte niet vanzelf. De tekst is geselecteerd: kopieer hem met de hand.'", "'Copying did not work by itself. The text is selected: copy it by hand.'"),
    ("'Het voorbeeld staat er weer.'", "'The example is back.'"),
    ("'Gekopieerd. De tekst staat ook hieronder.'", "'Copied. The text is also below.'"),
    ("'Link gekopieerd. De link bevat de getallen die je hebt ingevuld.'", "'Link copied. The link holds the numbers you entered.'"),
    # version 4.2
    ('<h2 class="vh">Jouw gegevens</h2>', '<h2 class="vh">Your details</h2>'),
    # version 4.1
    ('De isolatievoorbeelden komen van Milieu Centraal (maart 2025). De besparing is omgerekend van euro naar m³ met de gasprijs van € 1,42 uit die bron. De kosten zijn na subsidie bij twee of meer isolatiemaatregelen; bij één is de subsidie de helft. De hybride warmtepomp rekent met metingen van RVO: 65% van jouw gasverbruik minder, en 2,6 kWh stroom voor elke bespaarde m³.',
     'The insulation examples come from Milieu Centraal (March 2025). The saving is converted from euros to m³ at the gas price of €1.42 in that source. The costs are after subsidy with two or more insulation measures; with one, the subsidy is half. The hybrid heat pump uses measurements of RVO: 65% less of your gas use, and 2.6 kWh of electricity for each m³ saved.'),
    ('Terugverdientijd in jaren, met de CO2-prijs van het gekozen jaar in elk prijspad. De isolatievoorbeelden gelden voor een tussenwoning zonder isolatie; de warmtepomp rekent met jouw gasverbruik. Tel de besparingen niet op: na isolatie bespaart een warmtepomp minder.',
     'Payback time in years, with the carbon price of the chosen year in each price path. The insulation examples are for a terraced house without insulation; the heat pump uses your own gas use. Do not add the savings up: after insulation a heat pump saves less.'),
    ('<h3>Advies en kleine klussen</h3><p>Via het Energiehuis komen er energiecoaches en fixers voor kwetsbare huishoudens. De start is verwacht in de eerste helft van 2027.</p>',
     '<h3>Advice and small jobs</h3><p>Through the Energiehuis there will be energy coaches and fixers for vulnerable households. The start is expected in the first half of 2027.</p>'),
    ('<h3>Lenen zonder rente</h3><p>Heb je een eigen woning en is het verzamelinkomen van jou en je partner lager dan € 60.000? Dan leen je bij het Nationaal Warmtefonds zonder rente, tot € 29.000. Daarboven betaal je wel rente. Kun je de maandlast niet dragen, dan is er een lening tot € 10.000 die je de eerste vijf jaar niet aflost.</p>',
     '<h3>Borrowing without interest</h3><p>Do you own your home, and is the combined taxable income of you and your partner below €60,000? Then you borrow from the Nationaal Warmtefonds without interest, up to €29,000. Above that income you do pay interest. If you cannot carry the monthly cost, there is a loan of up to €10,000 without repayment in the first five years.</p>'),
    ('<h3>Subsidie op isolatie en warmtepomp</h3><p>De subsidie ISDE loopt door in 2027; aanvragen kan vanaf 5 januari. Bij twee of meer isolatiemaatregelen verdubbelt het bedrag. Voor een warmtepomp met buitenunit daalt het bedrag van € 225 naar € 120 per kW.</p>',
     '<h3>Subsidy on insulation and heat pumps</h3><p>The ISDE subsidy continues in 2027; you can apply from 5 January. With two or more insulation measures the amount doubles. For a heat pump with an outdoor unit the amount falls from €225 to €120 per kW.</p>'),
    ('<h3>Tweedehands elektrische auto</h3><p>Volgens het concept krijg je € 6.000 bij een inkomen van € 13.300 tot € 28.800, en € 4.000 tot € 37.400. Je laat dan een oude benzine- of dieselauto slopen die minstens een jaar op je naam staat. De regeling is nog niet open.</p>',
     '<h3>Second-hand electric car</h3><p>According to the draft you get €6,000 with an income of €13,300 to €28,800, and €4,000 up to €37,400. You then scrap an old petrol or diesel car that has been in your name for at least a year. The scheme is not open yet.</p>'),
    ('<h3>Als je huurt</h3><p>Huurwoningen met energielabel E, F of G worden vanaf 2029 uitgefaseerd. Je mag je verhuurder zelf om isolatie vragen; dat heet het initiatiefrecht. De huur kan daardoor stijgen, in verhouding tot de kosten.</p>',
     '<h3>If you rent</h3><p>Rented homes with energy label E, F or G are phased out from 2029. You may ask your landlord for insulation yourself; this is called the right of initiative. The rent can rise as a result, in proportion to the cost.</p>'),
    ('<h3>Het geld erachter</h3><p>Het Sociaal Klimaatplan is ongeveer € 960 miljoen voor 2026 tot en met 2032. Daarvan komt € 720 miljoen uit het Europese fonds dat met de opbrengst van de CO2-prijs wordt gevuld.</p>',
     '<h3>The money behind it</h3><p>The Dutch Social Climate Plan is about €960 million for 2026 to 2032. Of that, €720 million comes from the European fund that is filled with the revenue of the carbon price.</p>'),
    ('`Los van de CO2-prijs komt er een opslag voor groen gas: ongeveer ${eur.format(gg)} per jaar in ${x.year}. Die zit niet in het bedrag hierboven.`',
     '`Apart from the carbon price there is a surcharge for green gas: about ${eur.format(gg)} a year in ${x.year}. It is not in the amount above.`'),
    # version 4.0
    ('<h3>Je situatie</h3>', '<h3>Your situation</h3>'),
    ('for="sit">Wonen en verwarmen</label>', 'for="sit">Home and heating</label>'),
    ('>Koopwoning met cv-ketel<', '>Owned home, gas boiler<'),
    ('>Huurwoning met cv-ketel<', '>Rented home, gas boiler<'),
    ('>Blokverwarming op gas<', '>Block heating on gas<'),
    ('>Stadsverwarming (warmtenet)<', '>District heating (heat network)<'),
    ('>Zonder gas (elektrisch)<', '>No gas (electric)<'),
    ('aria-label="Onderdelen van de pagina"', 'aria-label="Parts of the page"'),
    ('<a href="#paden">Prijzen</a><a href="#maatregelen">Maatregelen</a><a href="#steun">Steun</a><a href="#uitleg">Uitleg</a>',
     '<a href="#paden">Prices</a><a href="#maatregelen">Measures</a><a href="#steun">Support</a><a href="#uitleg">Method</a>'),
    ('<option value="hybride">Hybride warmtepomp</option>', '<option value="hybride">Hybrid heat pump</option>'),
    ('<h3 class="sub">Maatregelen naast elkaar</h3>', '<h3 class="sub">Measures side by side</h3>'),
    ('aria-label="Maatregelen vergeleken"', 'aria-label="Measures compared"'),
    ('<h2>Steun en regelingen</h2>', '<h2>Support and schemes</h2>'),
    ('Een bedrag voor alle huishoudens is niet besloten. Wel is er gerichte hulp. Stand van 26 december 2026; bedragen en voorwaarden kunnen nog wijzigen.',
     'No payment for all households is decided. There is targeted help in the Netherlands. As of 26 December 2026; amounts and conditions can still change.'),
    ('<p>De hulp vermenigvuldigt je verbruik met de uitstoot per m³ of liter en met de CO2-prijs per ton. Daar komt 21% btw bij.</p>',
     '<p>The tool multiplies your use by the emissions per m³ or litre and by the carbon price per tonne. 21% VAT comes on top.</p>'),
    ('<p>De prijs staat niet vast. Daarom zie je vier prijspaden: drie van het Planbureau voor de Leefomgeving en de prijs op de termijnmarkt.</p>',
     '<p>The price is not fixed. So you see four price paths: three of PBL, the Dutch environmental assessment agency, and the price on the futures market.</p>'),
    ('<p>Elk getal heeft een bron. De volledige uitleg staat hieronder.</p>', '<p>Every number has a source. The full explanation is below.</p>'),
    ('<summary>Alle aannames en rekenregels</summary>', '<summary>All assumptions and rules</summary>'),
    ('<summary>Toon alle bronnen</summary>', '<summary>Show all sources</summary>'),
    ("huur: 'Je huurt. De CO2-prijs betaal je via je eigen gasrekening. Isolatie of een warmtepomp regelt de verhuurder; je mag daar zelf om vragen.'",
     "huur: 'You rent. You pay the carbon price through your own gas bill. Insulation or a heat pump is up to the landlord; you may ask for it yourself.'"),
    ("blok: 'Bij blokverwarming koopt de verhuurder of de VvE het gas in. De CO2-prijs komt dan in je servicekosten. Vul hierboven jouw deel van het gasverbruik in; dat staat op de afrekening.'",
     "blok: 'With block heating the landlord or the owners’ association buys the gas. The carbon price then lands in your service charges. Enter your share of the gas use above; it is on the statement.'"),
    ("net: 'Je verbrandt zelf geen gas, maar het maximale warmtetarief volgt de gasprijs. Met de cijfers van TNO is dat voor een gemiddeld huishouden op een warmtenet € 111 in 2029, € 122 in 2030 en € 134 in 2031, inclusief btw. Dat bedrag zit niet in het totaal hierboven.'",
     "net: 'You burn no gas yourself, but the maximum heat tariff follows the gas price. With TNO’s figures that is €111 in 2029, €122 in 2030 and €134 in 2031 for an average household on a heat network, including VAT. That amount is not in the total above.'"),
    ("elek: 'Je verwarmt zonder gas. Voor je woning betaal je deze CO2-prijs niet.'", "elek: 'You heat without gas. For your home you do not pay this carbon price.'"),
    ("'Je huurt of hebt blokverwarming: over deze maatregelen beslist de verhuurder of de VvE.'", "'You rent or have block heating: the landlord or the owners’ association decides on these measures.'"),
    ("'Zonder gasverbruik valt er met deze maatregelen niets te besparen op de CO2-prijs.'", "'Without gas use these measures save nothing on the carbon price.'"),
    ("'Vul je gasprijs in om de maatregelen te vergelijken.'", "'Enter your gas price to compare the measures.'"),
    ("['Maatregel', 'Gas minder per jaar', 'Kosten na subsidie', 'Zonder CO2-prijs', ...r.P3.map(k => SCN[k])]", "['Measure', 'Gas saved a year', 'Cost after subsidy', 'Without carbon price', ...r.P3.map(k => SCN[k])]"),
    ("o.k === 'eigen' ? 'Jouw maatregel'", "o.k === 'eigen' ? 'Your measure'"),
    ("`Elektrisch rijden scheelt jou in ${x.year} aan CO2-prijs op brandstof: ${eur.format(r.evs[0])} in het lage pad, ${eur.format(r.evs[1])} in het middenpad en ${eur.format(r.evs[2])} in het hoge pad, per jaar. De aanschaf en de stroom zijn niet meegerekend.`",
     "`Driving electric saves you in ${x.year} in carbon price on fuel: ${eur.format(r.evs[0])} in the low path, ${eur.format(r.evs[1])} in the middle path and ${eur.format(r.evs[2])} in the high path, a year. The purchase and the electricity are not counted.`"),
    ("`Situatie: ${$('sit').selectedOptions[0].textContent}`", "`Situation: ${$('sit').selectedOptions[0].textContent}`"),
    ("`Snelst terugverdiend in het middenpad: ${best.k === 'eigen' ? 'jouw maatregel' : $('vb').querySelector(`[value=${best.k}]`).textContent.toLowerCase()}, ${jr(best.p[1])}.`",
     "`Fastest payback in the middle path: ${best.k === 'eigen' ? 'your measure' : $('vb').querySelector(`[value=${best.k}]`).textContent.toLowerCase()}, ${jr(best.p[1])}.`"),
    ("'Stadsverwarming, met de cijfers van TNO en btw: € 111 in 2029, € 122 in 2030 en € 134 in 2031. Dat zit niet in de bedragen hierboven.'", "'District heating, with TNO’s figures and VAT: €111 in 2029, €122 in 2030 and €134 in 2031. That is not in the amounts above.'"),
]

# Applied inside the list of sources only: the titles of the sources stay as they are.
SOURCE_WORDS = [
    ('Planbureau voor de Leefomgeving', 'PBL Netherlands Environmental Assessment Agency'), ('minister van Klimaat en Groene Groei', 'Minister of Climate and Green Growth'),
    ('Europese Commissie', 'European Commission'), ('staatssecretaris van Sociale Zaken en Werkgelegenheid', 'State Secretary of Social Affairs and Employment'),
    ('onderzoeksdienst van het Europees Parlement', 'European Parliamentary Research Service'), ('overgenomen door', 'as carried by'), ('zonder datum', 'no date'), ('gecontroleerd op', 'checked on'), ('BDH voor RVO, Netbeheer Nederland en Techniek Nederland', 'BDH for RVO, Netbeheer Nederland and Techniek Nederland'), ('rente van 19', 'interest rate of 19'), ('gewijzigd op 8', 'changed on 8'), ('gemeente Den Haag', 'municipality of The Hague'), ('gewijzigd op 24', 'changed on 24'),
    ('met cijfers van', 'with figures of'), ('Europese Centrale Bank', 'European Central Bank'), (', versie van 26 november 2026', ', version of 26 November 2026'), ('>Klimaat- en Energieverkenning 2026<', '>Climate and Energy Outlook 2026 (in Dutch)<'), ('Transport &amp; Environment, december 2025', 'Transport &amp; Environment, December 2025'), ('>Energieverbruik particuliere woningen; woningtype en regio\'s<', '>Energy use of private homes by type and region (in Dutch)<'), (', CBS, gewijzigd op 31 augustus 2026', ', CBS, changed on 31 August 2026'), ('Rijksoverheid', 'Dutch government'), (', 7, 14 en 21 december', ', 7, 14 and 21 December'),
    ('>Toelichting bij de wijziging van de Regeling handel in emissierechten<', '>Explanatory note to the change of the Dutch emissions trading regulation (in Dutch)<'),
    ('>Kamerbrief over het Sociaal Klimaatplan<', '>Letter to parliament on the Social Climate Plan (in Dutch)<'),
    ('>Kamerbrief over het uitstel van ETS2 en vijf voorstellen van de Europese Commissie<', '>Letter to parliament on the delay of ETS2 and five proposals of the European Commission (in Dutch)<'),
    ('>Persbericht van de Raad van de EU over de marktstabiliteitsreserve<', '>Press release of the Council of the EU on the market stability reserve<'),
]
MONTHS = {'januari': 'January', 'februari': 'February', 'maart': 'March', 'mei': 'May', 'juni': 'June', 'augustus': 'August', 'september': 'September', 'oktober': 'October', 'november': 'November', 'december': 'December'}


def block(src, heading):
    """The first <ul>...</ul> after a heading: (start, end, text)."""
    i = src.index(heading); a = src.index('<ul>', i); b = src.index('</ul>', a) + 5
    return a, b, src[a:b]


# the lines that only the web page has: link preview, canonical address and the font file one folder up
WEB_HEAD = [
    ('content="Wat kost de Europese CO2-prijs jouw huishouden?"', 'content="What will the EU carbon price cost your household?"'),
    ('content="Vul je gas en kilometers in en zie de kosten per maand vanaf 2028, in vier prijspaden."', 'content="Enter your gas use and mileage and see the monthly cost from 2028, in four price paths."'),
    ('og:url" content="https://tjebbel.github.io/co2-prijscheck-2028/"', 'og:url" content="https://tjebbel.github.io/co2-prijscheck-2028/en/"'),
    ('preview-nl.png', 'preview-en.png'),
    ('content="CO2-prijscheck 2028: een oud rijtjeshuis met benzineauto betaalt in 2030 16 tot 50 euro per maand extra"', 'content="Carbon price check 2028: an old terraced house with a petrol car pays 16 to 50 euros a month extra in 2030"'),
    ('rel="canonical" href="https://tjebbel.github.io/co2-prijscheck-2028/"', 'rel="canonical" href="https://tjebbel.github.io/co2-prijscheck-2028/en/"'),
    ("url('assets/figtree.woff2')", "url('../assets/figtree.woff2')"),
]


def web_head(src):
    for nl_s, en_s in WEB_HEAD:
        assert src.count(nl_s) == 1, nl_s
        src = src.replace(nl_s, en_s)
    return src


def translate(src: str) -> str:
    # 1. the method bullets: replaced as a block, guarded by a fingerprint of the Dutch text
    a, b, nl = block(src, '<h2>Zo rekent de hulp</h2>')
    assert nl.count('<li>') == len(BULLETS), (nl.count('<li>'), len(BULLETS))
    digest = hashlib.sha1(nl.encode('utf-8')).hexdigest()
    lock = json.loads(LOCK.read_text()) if LOCK.exists() else {}
    if lock.get('bullets') not in (None, digest):
        raise SystemExit('The Dutch method bullets changed. Update BULLETS in tools/make_english.py, then delete tools/make_english.lock.')
    LOCK.write_text(json.dumps({'bullets': digest}))
    src = src[:a] + '<ul>\n' + '\n'.join(f'      <li>{t}</li>' for t in BULLETS) + '\n    </ul>' + src[b:]
    # 2. the sources: descriptors and dates only
    a, b, ul = block(src, '<h2>Bronnen</h2>')
    for nl_w, en_w in [w for w in SOURCE_WORDS if w[0].startswith('>')]:   # four titles that get an English description
        assert ul.count(nl_w) == 1, nl_w
        ul = ul.replace(nl_w, en_w)
    words = [w for w in SOURCE_WORDS if not w[0].startswith('>')]
    seen = set()
    def tail(m):   # the text after a link: publisher and date
        t = m.group(1)
        for nl_w, en_w in words:
            if nl_w in t: seen.add(nl_w); t = t.replace(nl_w, en_w)
        return '</a>' + re.sub(r'(\d{1,2} |, )(' + '|'.join(MONTHS) + r') (\d{4})', lambda k: k.group(1) + MONTHS[k.group(2)] + ' ' + k.group(3), t)
    ul = re.sub(r'</a>([^<]*)', tail, ul)
    assert seen == {w[0] for w in words}, {w[0] for w in words} - seen
    src = src[:a] + ul + src[b:]
    # 3. the version line, whatever the version number is
    src, n = re.subn(r'Versie (\d+\.\d+), gelezen op 19, 24, 25 en 26 december 2026 en 1 januari 2027\. De verplichting voor leveranciers begint op 1 januari 2028 \(Verordening \(EU\) 2026/667\)\.',
                     r'Version \1, read on 19, 24, 25 and 26 December 2026 and 1 January 2027. The duty for suppliers starts on 1 January 2028 (Regulation (EU) 2026/667).', src)
    assert n == 1
    if 'assets/figtree.woff2' in src:
        src = web_head(src)
    # 4. everything else, one string at a time
    assert src.count('<p class="src">Bron: ') == 6
    src = src.replace('<p class="src">Bron: ', '<p class="src">Source: ')
    for pair in PAIRS:
        nl_s, en_s, want = pair if len(pair) == 3 else (*pair, 1)
        assert src.count(nl_s) == want, (nl_s[:80], src.count(nl_s), want)
        src = src.replace(nl_s, en_s)
    return src


DUTCH = re.compile(r'\b(het|een|voor|niet|jouw|je|maand|jaar|prijs|kosten|woning|verbruik|brandstof|benzine|aardgas|samen|eigen|bij|naar|ook|wordt|zijn|deze|dat|met|zonder|uit)\b', re.I)


def leftovers(en: str) -> list[str]:
    """Dutch words still on the English page, outside the titles of sources, ids and option values."""
    a, b, _ = block(en, '<h2>Sources</h2>')
    text = en[:a] + en[b:]
    text = re.sub(r'<style>.*?</style>', ' ', text, flags=re.S)
    script = re.search(r'<script>\n\{.*?</script>', text, flags=re.S).group(0)
    strings = re.findall(r"'([^'\n]*)'|`([^`]*)`", script)
    shown = ' '.join(s for pair in strings for s in pair if ' ' in s)
    shown = re.sub(r'\$\{[^}]*\}', ' ', shown)
    markup = re.sub(r'<script.*?</script>', ' ', text, flags=re.S)
    markup = re.sub(r'<[^>]+>', ' ', markup)
    return sorted({m.group(0).lower() for m in DUTCH.finditer(markup + ' ' + shown)})


if __name__ == '__main__':
    root = Path(__file__).resolve().parents[1]
    en = translate((root / 'index.html').read_text(encoding='utf-8'))
    left = leftovers(en)
    if left:
        raise SystemExit(f'Dutch words left on the English page: {left}')
    (root / 'en').mkdir(exist_ok=True)
    (root / 'en' / 'index.html').write_text(en, encoding='utf-8')
    print('en/index.html written,', len(en), 'characters')

"""Reference model behind the CO2-prijscheck 2028.

The web page (index.html) runs the same sums in JavaScript. This script is the
readable version of the model, and it writes the data files in data/ that the
Tableau dashboard and the Notion page use.

Run:  python model/co2_model.py
Test: python tests/test_model.py
"""
from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

# kg CO2 per unit, tank-to-wheel. Source: CO2emissiefactoren.nl (see docs/sources.md).
EMISSION_FACTORS = {
    "gas": {"kg_co2_per_unit": 1.779, "unit": "m3", "label": "Natural gas"},
    "petrol": {"kg_co2_per_unit": 2.176, "unit": "litre", "label": "Petrol (E10 blend)"},
    "diesel": {"kg_co2_per_unit": 2.468, "unit": "litre", "label": "Diesel (B7 blend)"},
}

# Fossil-only factors from the same list. Under the ETS2 monitoring rules the bio part of a blend counts as zero
# only when the supplier itself proves the biomass fraction and its sustainability; otherwise the fuel counts as fossil.
FOSSIL_FACTORS = {"petrol": 2.414, "diesel": 2.652}

# Dec-2028 future for ETS2 allowances, euro per tonne, weekly closes as listed by Advantag.
# read_as: "page" = I opened the page, "search result" = seen in a search result only.
MARKET_HISTORY = [
    ("2026-10-23", 70.00, "search result"), ("2026-10-30", 71.00, "search result"), ("2026-11-06", 69.85, "search result"),
    ("2026-11-13", 69.85, "search result"), ("2026-11-20", 69.85, "search result"), ("2026-11-27", 69.20, "page"),
    ("2026-12-04", 67.00, "page"), ("2026-12-11", 59.00, "page"), ("2026-12-18", 43.50, "page"),
]

VAT = 0.21
YEARS = list(range(2028, 2036))
ANCHOR_YEAR = 2030

# Price in the anchor year (euro per tonne CO2) and yearly growth.
# low / middle / high: PBL (2026), prices of 2025. market: the latest price in MARKET_HISTORY, rounded to whole euros by price().
SCENARIOS = {
    "low": {"price_2030": 57, "growth": 0.0, "label": "Low (PBL)"},
    "middle": {"price_2030": 86, "growth": 0.10, "label": "Middle (PBL)"},
    "high": {"price_2030": 135, "growth": 0.10, "growth_after": 0.084, "label": "High (PBL)"},
    "market": {"price_2030": MARKET_HISTORY[-1][1], "growth": 0.0, "label": "Futures market, 18 Dec 2026"},
}

# Example homes. First three: PBL (2026), table 4.2. Average: CBS, January 2026.
HOUSEHOLDS = {
    "apartment": {"label_en": "New small apartment", "label_nl": "Nieuw klein appartement", "gas_m3": 556, "energy_bill_eur": 1400, "source": "PBL 2026, table 4.2"},
    "terraced": {"label_en": "Old small terraced house", "label_nl": "Oud klein rijtjeshuis", "gas_m3": 1011, "energy_bill_eur": 2150, "source": "PBL 2026, table 4.2"},
    "detached": {"label_en": "Old large detached house", "label_nl": "Oude grote vrijstaande woning", "gas_m3": 1870, "energy_bill_eur": 3480, "source": "PBL 2026, table 4.2"},
    "average": {"label_en": "Average home heated with gas", "label_nl": "Gemiddelde woning met gas", "gas_m3": 928, "energy_bill_eur": 1993, "source": "CBS, energy bill January 2026"},
    "boiler": {"label_en": "Household with a gas boiler (TNO)", "label_nl": "Huishouden met cv-ketel (TNO)", "gas_m3": 1135, "energy_bill_eur": 2390, "source": "TNO, energy bill forecast 2026-2031"},
}

# Car profiles. Kilometres: PBL (2026), table 4.5. 6.5 l/100 km is the midpoint of PBL's 5.5 to 7.5.
CARS = {
    "none": {"label_en": "No car, or electric", "fuel": None, "km": 0, "l_per_100km": 0.0},
    "petrol_6000": {"label_en": "Petrol, 6,000 km a year", "fuel": "petrol", "km": 6000, "l_per_100km": 6.5},
    "petrol_13000": {"label_en": "Petrol, 13,000 km a year", "fuel": "petrol", "km": 13000, "l_per_100km": 6.5},
    "petrol_20000": {"label_en": "Petrol, 20,000 km a year", "fuel": "petrol", "km": 20000, "l_per_100km": 6.5},
}


def price(scenario: str, year: int) -> int:
    """CO2 price in euro per tonne, rounded to whole euros like the web page."""
    s = SCENARIOS[scenario]
    growth = s.get("growth_after", s["growth"]) if year > ANCHOR_YEAR else s["growth"]
    value = s["price_2030"] * (1 + growth) ** (year - ANCHOR_YEAR)
    return int(value + 0.5)


def price_basis(scenario: str, year: int) -> str:
    if scenario == "market":
        return "futures price, held flat (assumption)"
    if scenario == "low":
        return "PBL 2030 value, flat"
    if year == ANCHOR_YEAR:
        return "PBL 2030 value"
    if year < ANCHOR_YEAR:
        return "PBL growth rule, counted back"
    return "PBL 2035 value" if year == 2035 else "filled in between PBL's 2030 and 2035 values"


def cost(units: float, fuel: str, co2_price: float, vat: bool, fuel_basis: str = "blend") -> float:
    """Yearly ETS2 cost in euro for a yearly use in m3 or litres.

    fuel_basis "blend" counts the bio part of petrol and diesel as zero; "fossil" counts the whole litre.
    """
    factor = EMISSION_FACTORS[fuel]["kg_co2_per_unit"]
    if fuel_basis == "fossil" and fuel in FOSSIL_FACTORS:
        factor = FOSSIL_FACTORS[fuel]
    return units * factor * co2_price / 1000 * (1 + VAT if vat else 1)


# Example measures for a terraced house without insulation: (m3 of gas saved a year, cost after subsidy in euro).
# Milieu Centraal, March 2025, as shown on a sheet of ASN Bank. The source gives euro a year at 1.42 euro per m3;
# the m3 are that amount divided by 1.42. Cost is after the subsidy for two or more measures.
MEASURES = {"cavity_wall": (176, 400), "floor": (85, 1530), "pitched_roof": (324, 3800), "hr_glass": (239, 3400),
            "hybrid_heat_pump": (657, 4245)}
MEASURE_LABELS = {"cavity_wall": "Cavity wall insulation", "floor": "Floor insulation", "pitched_roof": "Insulation of a pitched roof",
                  "hr_glass": "HR++ glass in place of single glass", "hybrid_heat_pump": "Hybrid heat pump"}

# Hybrid heat pump. Since version 4.1 it rests on measurements: Installatiemonitor 3.0 (BDH for RVO, June 2026).
# - gas saved: 65% of the household's gas. The report's worked example goes from 1,200 to 420 m3 a year.
# - extra electricity: 2.6 kWh for each m3 of gas saved (report, section 5.5 and appendix G), at 0.26 euro per kWh.
# - cost: 6,200 euro (Milieu Centraal, March 2025) less 1,955 euro ISDE subsidy in 2027 for a smart 4 kW unit with label A+++ (RVO).
HYBRID_GAS_SHARE = 0.65
HYBRID_KWH_PER_M3 = 2.6
ELECTRICITY_PRICE = 0.26  # euro per kWh, VAT included; CBS January 2026: 0.1497 delivery + 0.11085 energy tax
EXTRA_ELECTRICITY_EUR = {"hybrid_heat_pump": round(MEASURES["hybrid_heat_pump"][0] * HYBRID_KWH_PER_M3 * ELECTRICITY_PRICE)}

# Surcharge for the green gas blending obligation, euro per m3 before VAT: TNO's yearly cost for a home with a gas boiler
# divided by its gas use (32/1,110, 47/1,095, 69/1,075 and 101/1,075). Shown apart from the carbon price, never added to it.
GREEN_GAS_EUR_PER_M3 = {2028: 0.0288, 2029: 0.0429, 2030: 0.0642, 2031: 0.0940}


def total_cost(gas_m3: float, litres_a_year: float, scenario: str, vat: bool = True, start_year: int = 2028, fuel: str = "petrol") -> float:
    """Cost in euro over all years in YEARS, with nothing charged before start_year (a what-if for a delayed start)."""
    return sum(cost(gas_m3, "gas", price(scenario, y), vat) + cost(litres_a_year, fuel, price(scenario, y), vat)
               for y in YEARS if y >= start_year)


def litres(car: str) -> float:
    c = CARS[car]
    return c["km"] * c["l_per_100km"] / 100


def payback_years(investment: float, gas_saved_m3: float, gas_price: float, co2_price: float = 0.0, vat: bool = True,
                  extra_cost_a_year: float = 0.0) -> float:
    """Simple payback of a gas-saving measure, with the ETS2 surcharge added to the gas price.

    extra_cost_a_year is a yearly cost that the measure adds, such as the electricity of a hybrid heat pump.
    """
    surcharge = cost(1, "gas", co2_price, vat)
    return investment / (gas_saved_m3 * (gas_price + surcharge) - extra_cost_a_year)


GAS_PRICE = 1.31  # euro per m3, CBS, January 2026: supply plus energy tax divided by 928 m3


def measure_rows(year: int = ANCHOR_YEAR, gas_price: float = GAS_PRICE) -> list[list]:
    """Payback of each example measure without the carbon price and in the three PBL paths, for one year."""
    rows = []
    for key, (saved, invest) in MEASURES.items():
        extra = EXTRA_ELECTRICITY_EUR.get(key, 0)
        rows.append([key, MEASURE_LABELS[key], saved, invest, extra, "none", "Without carbon price", year, 0,
                     round(payback_years(invest, saved, gas_price, 0, True, extra), 1)])
        for sk in ("low", "middle", "high"):
            p = price(sk, year)
            rows.append([key, MEASURE_LABELS[key], saved, invest, extra, sk, SCENARIOS[sk]["label"], year, p,
                         round(payback_years(invest, saved, gas_price, p, True, extra), 1)])
    return rows


def write(name: str, header: list[str], rows: list[list]) -> None:
    DATA.mkdir(exist_ok=True)
    with open(DATA / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def build() -> dict[str, int]:
    paths = [[k, s["label"], y, price(k, y), price_basis(k, y)] for k, s in SCENARIOS.items() for y in YEARS]
    write("price_paths.csv", ["scenario", "scenario_label", "year", "co2_price_eur_per_tonne", "basis"], paths)

    factors = [[k, f["label"], f["unit"], f["kg_co2_per_unit"]] for k, f in EMISSION_FACTORS.items()]
    write("emission_factors.csv", ["fuel", "label", "unit", "kg_co2_per_unit"], factors)

    homes = [[k, h["label_en"], h["label_nl"], h["gas_m3"], h["energy_bill_eur"], h["source"]] for k, h in HOUSEHOLDS.items()]
    write("example_households.csv", ["household", "label_en", "label_nl", "gas_m3_per_year", "energy_bill_eur_per_year", "source"], homes)

    long_rows = []
    for hk, h in HOUSEHOLDS.items():
        for ck, c in CARS.items():
            for sk, s in SCENARIOS.items():
                for y in YEARS:
                    p = price(sk, y)
                    for vat in (False, True):
                        parts = [("gas", "Natural gas", h["gas_m3"], "gas")]
                        parts.append(("fuel", "Car fuel", litres(ck), c["fuel"]))
                        for comp, comp_label, units, fuel in parts:
                            euro = cost(units, fuel, p, vat) if fuel else 0.0
                            long_rows.append([hk, h["label_en"], h["gas_m3"], h["energy_bill_eur"], ck, c["label_en"], c["km"], round(litres(ck), 1),
                                              sk, s["label"], y, p, price_basis(sk, y), comp, comp_label, "incl. VAT" if vat else "excl. VAT",
                                              round(euro, 2), round(euro / 12, 2)])
    write("household_costs_long.csv",
          ["household", "household_label", "gas_m3_per_year", "energy_bill_eur_per_year", "car", "car_label", "km_per_year", "litres_per_year",
           "scenario", "scenario_label", "year", "co2_price_eur_per_tonne", "price_basis", "component", "component_label", "vat",
           "cost_eur_per_year", "cost_eur_per_month"], long_rows)
    write("market_price_history.csv", ["date", "eua2_dec2028_eur_per_tonne", "read_as", "source"],
          [[d, f"{p:.2f}", how, "Advantag, weekly carbon market news"] for d, p, how in MARKET_HISTORY])

    basis_rows = []
    for fuel in ("petrol", "diesel"):
        for basis in ("blend", "fossil"):
            factor = FOSSIL_FACTORS[fuel] if basis == "fossil" else EMISSION_FACTORS[fuel]["kg_co2_per_unit"]
            for sk, s in SCENARIOS.items():
                p = price(sk, ANCHOR_YEAR)
                basis_rows.append([fuel, basis, factor, sk, s["label"], ANCHOR_YEAR, p,
                                   round(cost(1, fuel, p, False, basis) * 100, 1), round(cost(1, fuel, p, True, basis) * 100, 1)])
    write("fuel_basis_sensitivity.csv", ["fuel", "fuel_basis", "kg_co2_per_litre", "scenario", "scenario_label", "year", "co2_price_eur_per_tonne",
                                         "cents_per_litre_excl_vat", "cents_per_litre_incl_vat"], basis_rows)

    measures = measure_rows()
    write("measure_payback.csv", ["measure", "measure_label", "gas_saved_m3_per_year", "cost_after_subsidy_eur", "extra_electricity_eur_per_year",
                                  "scenario", "scenario_label", "year", "co2_price_eur_per_tonne", "payback_years"], measures)

    return {"measure_payback.csv": len(measures), "market_price_history.csv": len(MARKET_HISTORY), "fuel_basis_sensitivity.csv": len(basis_rows), "price_paths.csv": len(paths), "emission_factors.csv": len(factors), "example_households.csv": len(homes), "household_costs_long.csv": len(long_rows)}


if __name__ == "__main__":
    for name, n in build().items():
        print(f"{name}: {n} rows")

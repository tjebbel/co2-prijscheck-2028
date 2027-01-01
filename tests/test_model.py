"""Checks the model against the published PBL tables. Run: python tests/test_model.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "model"))
import co2_model as m  # noqa: E402


def test_price_paths():
    assert [m.price("low", y) for y in m.YEARS] == [57] * 8
    assert [m.price("middle", y) for y in m.YEARS] == [71, 78, 86, 95, 104, 114, 126, 139]
    assert [m.price("high", y) for y in m.YEARS] == [112, 123, 135, 146, 159, 172, 186, 202]
    # PBL, Klimaat- en Energieverkenning 2026, table 1.5: 139 [57-202] in 2035
    assert (m.price("low", 2035), m.price("middle", 2035), m.price("high", 2035)) == (57, 139, 202)
    assert [m.price("market", y) for y in m.YEARS] == [44] * 8  # 43.50 on 18 December 2026, rounded


def test_gas_matches_pbl_table_4_2():
    # PBL 2026, table 4.2: extra cost per year at 57 / 86 / 135 euro per tonne, without VAT.
    pbl = {"apartment": (57, 85, 134), "terraced": (103, 155, 243), "detached": (191, 286, 449)}
    for home, expected in pbl.items():
        got = [m.cost(m.HOUSEHOLDS[home]["gas_m3"], "gas", p, vat=False) for p in (57, 86, 135)]
        assert all(abs(g - e) <= 1.5 for g, e in zip(got, expected)), (home, got, expected)


def test_petrol_close_to_pbl_table_4_5():
    # PBL 2026, table 4.5: ranges for 5.5 to 7.5 litres per 100 km, rounded by PBL.
    pbl = {6000: ((40, 60, 100), (55, 80, 130)), 13000: ((90, 140, 210), (120, 180, 280)), 20000: ((140, 210, 330), (180, 270, 430))}
    for km, (low, high) in pbl.items():
        for use, expected in ((5.5, low), (7.5, high)):
            got = [m.cost(km * use / 100, "petrol", p, vat=False) for p in (57, 86, 135)]
            assert all(abs(g - e) <= max(3, 0.061 * e) for g, e in zip(got, expected)), (km, use, got, expected)


def test_default_household():
    # Old small terraced house, petrol car, 13,000 km at 6.5 l/100 km, middle scenario 2030, with VAT.
    gas = m.cost(1011, "gas", 86, vat=True)
    fuel = m.cost(m.litres("petrol_13000"), "petrol", 86, vat=True)
    assert round((gas + fuel) / 12, 2) == 31.27
    assert round(gas + fuel) == 375


def test_payback():
    plain = m.payback_years(4000, 500, 1.30)
    with_co2 = m.payback_years(4000, 500, 1.30, co2_price=100, vat=True)
    assert round(plain, 1) == 6.2 and round(with_co2, 1) == 5.3


def test_gas_factor_matches_rvo_list():
    # RVO fuel list, January 2026: 31.65 MJ per m3 and 56.2 kg CO2 per GJ.
    assert round(31.65 * 56.2 / 1000, 3) == m.EMISSION_FACTORS["gas"]["kg_co2_per_unit"]


def test_german_cross_check():
    # en2x, 22 December 2025: up to 15.6 ct per litre of petrol and 17.4 ct of diesel at 65 euro per tonne, before VAT.
    blend = m.cost(1, "petrol", 65, vat=False) * 100
    fossil_petrol = 65 * m.FOSSIL_FACTORS["petrol"] / 10
    fossil_diesel = 65 * m.FOSSIL_FACTORS["diesel"] / 10
    assert round(blend, 1) == 13.9 and abs(fossil_petrol - 15.6) < 0.21 and abs(fossil_diesel - 17.4) < 0.21


def test_tno_cross_check():
    # TNO, Prognose energierekening huishoudens 2026-2031 (September 2026), table A.1:
    # ETS2 per m3 of gas before VAT, in prices of 2026. The middle path is in prices of 2025.
    tno = {2028: 0.13, 2029: 0.14, 2030: 0.16, 2031: 0.17}
    for year, eur in tno.items():
        mine = m.cost(1, "gas", m.price("middle", year), vat=False)
        assert abs(mine - eur) < 0.01, (year, mine, eur)


def test_delayed_start():
    # The example household in the middle path: 2028 to 2035, and the same with a start in 2030.
    litres = m.litres("petrol_13000")
    assert round(m.total_cost(1011, litres, "middle")) == 3547
    assert round(m.total_cost(1011, litres, "middle", start_year=2030)) == 2897


def test_measures():
    # Euro a year in the source, at 1.42 euro per m3, gives the m3 in MEASURES.
    for key, euro in {"cavity_wall": 250, "floor": 120, "pitched_roof": 460, "hr_glass": 340}.items():
        assert m.MEASURES[key][0] == round(euro / 1.42), key
    saved, cost_eur = m.MEASURES["cavity_wall"]
    assert round(m.payback_years(cost_eur, saved, 1.31, 0), 1) == 1.7


def test_hybrid_heat_pump():
    saved, cost_eur = m.MEASURES["hybrid_heat_pump"]
    extra = m.EXTRA_ELECTRICITY_EUR["hybrid_heat_pump"]
    # The page's default home, 1,011 m3, with the measured share and electricity use.
    assert saved == round(1011 * m.HYBRID_GAS_SHARE) and extra == 444 and cost_eur == 6200 - 1955
    assert m.HYBRID_GAS_SHARE == 1 - 420 / 1200
    # The report's own example: 780 m3 saved, gas at 1.20 and electricity at 0.26 euro, saves 412 euro a year. Within 5 euro.
    assert abs(780 * 1.20 - 780 * m.HYBRID_KWH_PER_M3 * 0.26 - 412) < 5
    # The same payback times as the page shows for the default home in 2030.
    rows = {r[5]: r[9] for r in m.measure_rows() if r[0] == "hybrid_heat_pump"}
    assert rows == {"none": 10.2, "low": 8.5, "middle": 7.9, "high": 7.0}, rows
    cavity = {r[5]: r[9] for r in m.measure_rows() if r[0] == "cavity_wall"}
    assert cavity == {"none": 1.7, "low": 1.6, "middle": 1.5, "high": 1.4}, cavity


def test_green_gas():
    # TNO's cost and gas use for a home with a gas boiler, September 2026.
    for year, eur, m3 in ((2028, 32, 1110), (2029, 47, 1095), (2030, 69, 1075), (2031, 101, 1075)):
        assert m.GREEN_GAS_EUR_PER_M3[year] == round(eur / m3, 4), year


def test_fuel_basis():
    # A fully fossil litre costs about 11% more for petrol and 7% more for diesel than the blend.
    for fuel, extra in (("petrol", 0.109), ("diesel", 0.075)):
        ratio = m.cost(1, fuel, 86, True, "fossil") / m.cost(1, fuel, 86, True)
        assert abs(ratio - 1 - extra) < 0.002, (fuel, ratio)
    assert m.cost(100, "gas", 86, True, "fossil") == m.cost(100, "gas", 86, True)


def test_market_history():
    dates = [d for d, _, _ in m.MARKET_HISTORY]
    assert dates == sorted(dates) and m.SCENARIOS["market"]["price_2030"] == m.MARKET_HISTORY[-1][1] == 43.5


def test_data_files():
    counts = m.build()
    assert counts["price_paths.csv"] == 32 and counts["household_costs_long.csv"] == 5 * 4 * 4 * 8 * 2 * 2
    assert counts["market_price_history.csv"] == 9 and counts["fuel_basis_sensitivity.csv"] == 16
    assert counts["measure_payback.csv"] == 5 * 4


if __name__ == "__main__":
    tests = [v for k, v in sorted(globals().items()) if k.startswith("test_")]
    for t in tests:
        t()
        print("ok", t.__name__)
    print(f"{len(tests)} tests passed")

"""
Solar Rooftop Calculator
Author: Sumant Kumar (https://github.com/sumant-kumar-eee)
License: MIT

Estimates rooftop solar plant size, roof area, number of panels,
expected generation, approximate cost, government subsidy estimate
(PM Surya Ghar pattern for residential systems in India), annual
savings, and payback period from the monthly electricity consumption.

Typical assumptions (adjustable):
- 1 kWp generates about 4 units (kWh) per day in most of India
- 1 kWp needs about 10 sq. metres (approx. 100 sq. ft) roof area
- Panel wattage 540 Wp (modern mono PERC / TOPCon modules)
- System cost about Rs 60,000 per kWp for small residential plants

Note: Estimates only. Actual generation, cost and subsidy depend
on location, DISCOM rules, and current government scheme terms.
"""

import math

UNITS_PER_KWP_PER_DAY = 4.0
AREA_PER_KWP_SQM = 10.0
PANEL_WATTAGE = 540
COST_PER_KWP = 60000  # rupees


def required_capacity_kwp(monthly_units):
    """Plant size (kWp) to generate the given monthly units."""
    daily_units = monthly_units / 30
    return daily_units / UNITS_PER_KWP_PER_DAY


def number_of_panels(capacity_kwp, panel_wattage=PANEL_WATTAGE):
    return math.ceil(capacity_kwp * 1000 / panel_wattage)


def roof_area_sqm(capacity_kwp):
    return capacity_kwp * AREA_PER_KWP_SQM


def annual_generation_kwh(capacity_kwp):
    return capacity_kwp * UNITS_PER_KWP_PER_DAY * 365


def subsidy_estimate(capacity_kwp):
    """PM Surya Ghar style residential subsidy estimate (rupees).

    Rs 30,000 for 1 kW, Rs 60,000 for 2 kW, Rs 78,000 for 3 kW
    and above (capped). Verify current scheme terms before use.
    """
    if capacity_kwp <= 1:
        return 30000 * capacity_kwp
    if capacity_kwp <= 2:
        return 30000 + 30000 * (capacity_kwp - 1)
    return 78000


def payback_years(net_cost, annual_savings):
    if annual_savings <= 0:
        return float("inf")
    return net_cost / annual_savings


def main():
    print("=== Solar Rooftop Calculator ===")
    monthly_units = float(input("Monthly electricity consumption (units/kWh): "))
    tariff = float(input("Electricity tariff (Rs per unit) [7]: ") or 7)

    capacity = required_capacity_kwp(monthly_units)
    panels = number_of_panels(capacity)
    area = roof_area_sqm(capacity)
    annual_units = annual_generation_kwh(capacity)
    gross_cost = capacity * COST_PER_KWP
    subsidy = subsidy_estimate(capacity)
    net_cost = gross_cost - subsidy
    annual_savings = annual_units * tariff
    payback = payback_years(net_cost, annual_savings)

    print(f"\nRecommended plant size : {capacity:.2f} kWp")
    print(f"Number of {PANEL_WATTAGE}Wp panels : {panels}")
    print(f"Roof area required     : {area:.1f} sq.m "
          f"({area * 10.764:.0f} sq.ft)")
    print(f"Annual generation      : {annual_units:.0f} units")
    print(f"Gross cost (approx.)   : Rs {gross_cost:,.0f}")
    print(f"Subsidy estimate       : Rs {subsidy:,.0f}")
    print(f"Net cost               : Rs {net_cost:,.0f}")
    print(f"Annual savings         : Rs {annual_savings:,.0f}")
    print(f"Payback period         : {payback:.1f} years")
    print("Panels typically last 25 years, so lifetime savings "
          "are much higher than the payback period suggests.")


if __name__ == "__main__":
    main()

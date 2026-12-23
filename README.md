# Solar Rooftop Calculator

A rooftop solar calculator for homes and facilities in India, by **Sumant Kumar**, Electrical Engineer with solar plant internship experience at **BSPGCL**. Enter your monthly electricity consumption and get the recommended plant size, roof area, number of panels, expected generation, cost, subsidy estimate, savings, and payback period.

## How It Works

Typical assumptions used (adjustable in the code):

- 1 kWp generates about **4 units (kWh) per day** in most of India
- 1 kWp needs about **10 sq. metres (approx. 100 sq. ft)** of shadow-free roof area
- Panel wattage **540 Wp** (modern mono PERC / TOPCon modules)
- System cost about **Rs 60,000 per kWp** for small residential plants
- Subsidy estimated on the **PM Surya Ghar** pattern: Rs 30,000 for 1 kW, Rs 60,000 for 2 kW, Rs 78,000 for 3 kW and above (capped)

Formulas:

```
Required capacity (kWp) = (Monthly units / 30) / 4
Annual generation       = Capacity x 4 x 365 units
Payback period          = Net cost after subsidy / Annual savings
```

## How to Run

Requires Python 3. No external packages are needed.

```bash
python solar_rooftop_calculator.py
```

Example: a home consuming 360 units/month at Rs 7/unit needs about a 3 kWp plant (6 panels of 540 Wp, about 30 sq.m roof), generating roughly 4,380 units/year, with a payback of roughly 4 years after subsidy — while panels typically last 25 years.

## Before Installing Rooftop Solar

- Check shadow-free roof area and roof strength
- Confirm sanctioned load and net-metering rules with your DISCOM
- Use MNRE-approved panels/inverters and a registered vendor for subsidy eligibility
- Ensure proper earthing, lightning protection, and DC/AC protection devices
- Verify current subsidy scheme terms — they change from time to time

> Note: This tool gives estimates for planning only. Actual generation depends on location, tilt, orientation, shading, and weather. Get a site survey before finalising.

## About the Author

**Sumant Kumar** — Electrical Engineer, Bihar, India. See also my [Solar Power Plant Monitoring](https://github.com/sumant-kumar-eee/solar-power-plant-monitoring) and [Electrical Maintenance Toolkit](https://github.com/sumant-kumar-eee/electrical-maintenance-toolkit).

- GitHub: https://github.com/sumant-kumar-eee
- LinkedIn: https://www.linkedin.com/in/sumant-kumar-8698633a0/

## License

Open source under the [MIT License](LICENSE).

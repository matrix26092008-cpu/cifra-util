---
tema: calc-coste-carga-coche-electrico-en-us
titulo: What it costs to charge an electric vehicle over a set distance
h1: EV Charging Cost Calculator: Cost for Any Number of Miles
titulo_seo: EV Charging Cost Calculator: Cost per Mile and Trip
descripcion: Work out the cost of charging an electric vehicle for a set number of miles, from its kWh per 100 miles, your price per kWh and any charging losses.
entradilla: Enter the miles, your vehicle's kWh per 100 miles and the price you pay per kWh. The calculator shows grid energy, total cost and cost per mile.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Electricity prices differ from one utility to the next, and so does what a vehicle draws from the wall. That is why this calculator leaves the price to you: you type in what your own plan or charging network bills, and the page turns it into a cost for the miles you plan to drive.

### Inputs

- **Miles** driven.
- **Efficiency**, in kWh per 100 miles, as listed for the vehicle.
- **Price per kWh**, in dollars. Nothing is pre-filled, so use your own rate.
- **Charging losses**, as a percentage. Optional, since some energy is lost as heat between the outlet and the battery.

### The math

Grid energy = miles / 100 × kWh per 100 miles × (1 + losses / 100). Cost = grid energy × price per kWh. The result panel also lists cost per 100 miles, cost per mile and the energy that actually reaches the battery.

### Example: 100 miles

At 27 kWh per 100 miles with no losses, 100 miles uses **27 kWh** from the grid. With a price of about a tenth of a dollar per kWh entered, that works out to $2.89 for the 100 miles, or roughly $0.03 a mile.

### Example: a year of driving

Suppose 12,000 miles, 28 kWh per 100 miles, $0.16 per kWh and 10% losses. Grid energy is 3,696 kWh, of which 3,360 kWh reaches the battery. The total is **$591.36**, which equals $4.93 per 100 miles and about $0.05 a mile.

### Edge cases and quick checks

| Miles | kWh per 100 mi | Losses | Grid kWh | Cost |
|---|---|---|---|---|
| 1,000 | 32 | 0% | 320 | $42.40 |
| 250 | 30 | 0% | 75 | $0.00 |
| 500 | 25 | 100% | 250 | $50.00 |
| 0 | 27 | 0% | 0 | $0.00 |

The 250-mile row still draws 75 kWh; its price per kWh is set to zero, so only the bill vanishes. In the 500-mile row, losses of 100% double the grid energy to 250 kWh, with 125 kWh stored in the battery. The 1,000-mile trip works out to $4.24 per 100 miles.

### What the calculator leaves out

A single flat price is assumed, so if you split charging between home and public stations, run each case separately. Weather, speed and terrain change real-world efficiency and are not modeled, so enter an average you have measured yourself where you can.

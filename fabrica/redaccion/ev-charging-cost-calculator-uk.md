---
tema: calc-coste-carga-coche-electrico-en-gb
titulo: Working out the cost of charging an electric car per mile
h1: EV Charging Cost Calculator UK: Cost of Charging Your Car
titulo_seo: EV Charging Cost Calculator UK: Home Charging Cost
descripcion: Calculate what it costs to charge an electric car for a number of miles, using its kWh per 100 miles, your pence-per-kWh tariff and any charging losses.
entradilla: Put in your mileage, the car's consumption and the price per kWh from your tariff, and see the energy drawn from the grid and the cost in pounds.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

Whether you charge on a home tariff or at a public point, the sum underneath is the same: how much energy the car needs, multiplied by what each unit costs you. This calculator does that sum for any distance you choose and can add the energy lost along the way.

### Four boxes to fill in

1. **Miles** you expect to drive.
2. **Consumption** in kWh per 100 miles.
3. **Price per kWh** in pounds, taken from your own bill or the charger's display. There is no default.
4. **Charging losses** as a percentage, if you want them included.

### Behind the figures

Grid energy is miles / 100 × consumption × (1 + losses / 100), and the cost is that energy times your price per kWh. Alongside the total you will see the cost per 100 miles, the cost per mile and the kWh that end up in the battery.

### A simple home-charging case

Drive 100 miles in a car using 28 kWh per 100 miles, pay £0.25 per kWh and ignore losses. The grid supplies **28 kWh** and the cost is **£7.00**, which is £0.07 per mile.

### Scaling it up to a year

Take 8,000 miles at 29 kWh per 100 miles, £0.27 per kWh and 10% losses. The grid supplies 2,552 kWh, of which 2,320 kWh is stored in the battery. The cost comes to **£689.04**, or £8.61 per 100 miles, which is about £0.09 a mile.

### Odd inputs worth knowing about

- A price of £0 gives a cost of £0.00, though the energy is still counted: 300 miles at 30 kWh per 100 miles is 90 kWh.
- Zero miles means zero energy and zero cost.
- With 500 miles, 25 kWh per 100 miles, £0.20 per kWh and losses of 100%, the grid supplies 250 kWh, the battery receives 125 kWh and the bill is £50.00. That is £10.00 per 100 miles.

### Limits

Only one tariff is used per calculation, so a mix of off-peak home charging and public rapid chargers needs separate runs. Cold weather, motorway speeds and hills raise real consumption and are not modelled; use a figure you have recorded yourself rather than a brochure number where possible.

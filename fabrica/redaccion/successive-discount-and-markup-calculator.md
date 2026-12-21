---
tema: calc-descuento-y-recargo-precio-en-us
titulo: Stacked discounts and markups: why 20% plus 10% is not 30%
h1: Successive Discount and Markup Calculator (Up to 4 Steps)
titulo_seo: Successive Discount and Markup Calculator for Prices
descripcion: Chain up to four percentage discounts or markups on a price and compare the real final price with the common mistake of adding the percentages together.
entradilla: Stack a markup and a markdown, or two markdowns, and see the real final price, every intermediate step and how far off a simple sum of percentages would be.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

The easiest mistake with stacked percentages is adding them. Each step works on the price left by the previous one, so the final result almost never equals the sum. The Bureau of Labor Statistics makes the same point about price indexes: a change over a long period is not equal to the sum of the changes along the way.

### What you provide

A **starting price**, then up to four steps. Mark each step as a discount or a markup and give its percentage. Sales tax is not part of the calculation.

### The method

For every step, the running price is multiplied:

- by (1 − p/100) for a discount,
- by (1 + p/100) for a markup.

The total change is then (final price / starting price − 1) × 100. This mirrors the BLS description of percent change: subtract the earlier value from the later one, divide by the earlier value and multiply by 100.

### A four-step case

Begin with 100. Add 12.7 percent, then 17.6 percent, then 17.1 percent, and finish with a 3 percent discount. The final price is **150.54**, an increase of 50.54 percent. The sum of the percentages is 44.4, which would suggest 144.40. That shortcut understates the price by more than 6.

### Shorter chains

- **Two discounts.** A 200 item marked down 20 percent and then 10 percent costs 144, a drop of 56 or 28 percent. The sum, 30 percent, would claim 140.
- **Up then down.** A 100 item raised 10 percent and cut 10 percent ends at 99, a net drop of 1 percent, even though the percentages add up to 0.
- **Down then up.** An 80 item reduced 25 percent and then increased 5 percent comes to 63, which is 21.25 percent below the start. The sum would give 20 percent and 64.
- **One step only.** A 49.99 item with a 15 percent markup becomes 57.49, an increase of 7.50. With a single step there is no difference from adding.

### Two curiosities

A 100 percent discount takes any price to 0; for 59.90 the change is -100 percent. And a 50 percent discount followed by a 100 percent markup on 1,000 brings you back to exactly 1,000, although the percentages add to 50 and would point to 1,500.

### Limits

The calculator works with numbers only. It does not know about sales tax, shipping, coupons that apply to a pre-sale price or any store's rules about stacking offers. Compare the figure here with what the register actually charges.

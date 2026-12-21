---
tema: calc-inflacion-ipc-en-us
titulo: Adjusting dollars for inflation with the BLS CPI-U
h1: Inflation Calculator: Adjust Dollars With the CPI-U
titulo_seo: Inflation Calculator: Dollar Value Over Time with CPI-U
descripcion: Adjust a dollar amount between two months with the BLS CPI-U (all items, U.S. city average, 1982-84 = 100) and see the updated value and percent change.
entradilla: Enter a dollar amount and two months. The calculator applies the monthly CPI-U and returns the adjusted amount, both index values and the percent change.
periodo_datos: 2026-11
redactado_por: IA (Claude Sonnet, Anthropic)
fecha: 2026-12-21
---

How much is a dollar from one date worth in another month? The answer depends on how consumer prices have moved in between. This tool uses the **CPI-U**, the Consumer Price Index for All Urban Consumers published by the Bureau of Labor Statistics, specifically the all-items U.S. city average, not seasonally adjusted, with 1982-84 as the base of 100.

### Inputs

Enter an **amount**, a **start month** and an **end month**. Choosing an end month earlier than the start works too; it tells you what the amount corresponds to back then.

### The calculation

1. Updated amount = amount × CPI-U (end month) / CPI-U (start month)
2. Percent change = (CPI-U end / CPI-U start − 1) × 100

The two index values appear with the result, so you can verify it with any calculator.

### Example: January 2020 to November 2026

The index rises from 257.97 to 336.04. A thousand dollars becomes **$1,302.63**, an increase of 30.26%.

### A single year

From November 2024 to November 2025 the index goes from 315.49 to 324.12. A $100 amount is $102.74 after the move, or 2.74% more.

### Two years, and a slip backward

- $1,000 from October 2024 to October 2026: index 315.66 to 337.51, giving $1,069.21 (6.92%).
- $200 from September 2025 to November 2025: the index eases from 324.80 to 324.12, so the result is $199.58, a change of -0.21%. Prices over a short window can fall as well as rise.

### Long spans and the identical-month case

- $1,234.56 from January 2000 to November 2026: 168.80 to 336.04, giving $2,457.71 (99.08%).
- $500 from November 2026 back to June 2010: 336.04 down to 217.97, giving $324.31 (-35.14%).
- $750 from June 2023 to June 2023: the index is 305.11 at both ends and the amount is unchanged.

### Caveats

The percent figure is cumulative for the whole period, not an annual rate. The CPI-U measures an average urban basket, so your household's costs may have moved differently. Because the series is not seasonally adjusted, comparing nearby months can reflect seasonal swings rather than a lasting trend.

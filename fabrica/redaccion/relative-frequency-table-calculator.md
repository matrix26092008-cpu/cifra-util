---
tema: calc-tabla-frecuencias-us
titulo: Turn a raw list into a relative frequency table
h1: Relative frequency table calculator with cumulative columns
titulo_seo: Relative Frequency Table Calculator with Bar Graph
descripcion: Paste a list of numbers or words and get frequency, relative frequency and cumulative columns with a bar graph, plus a worked example of ten values.
entradilla: Enter your data as a list. Each distinct value gets its count, its share of the total and the running totals, shown alongside a bar graph.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

A long list of observations is hard to read. A frequency table compresses it into one row per distinct value, and the relative column shows how big each group is compared with the whole.

### The columns

- **f**, frequency: how many times a value appears.
- **h = f / n**, relative frequency: that count divided by the size of the list.
- **F**, cumulative frequency: the sum of f up to and including that value.
- **H = F / n**, cumulative relative frequency.

### Ten values, four rows

Take the list 2, 3, 1, 2, 4, 2, 3, 2, 1, 3. Here n = 10 and there are 4 distinct values.

| Value | f | h | F | H |
|---|---|---|---|---|
| 1 | 2 | 0.2 | 2 | 0.2 |
| 2 | 4 | 0.4 | 6 | 0.6 |
| 3 | 3 | 0.3 | 9 | 0.9 |
| 4 | 1 | 0.1 | 10 | 1 |

The most common value is 2, with a relative frequency of 0.4, or 40%. The F column says that 9 of the observations are 3 or lower.

Two checks catch most errors: the f column should add to n, and the last entry of H should be 1.

### Words work too

With red, blue, red, green, red, the calculator counts 3 distinct answers. Red appears 3 times out of 5, so its relative frequency is 0.6, which is 60%.

Be careful with cumulative columns for categories like colors. Because they have no natural order, "up to blue" carries no real meaning, so read only f and h.

### Why compare shares

Counts depend on how much data you collected. Relative frequencies let you set two lists of different length side by side. A list of 8 different numbers gives each a share of 12.50%, while a list of four identical 7s gives a single row with 100%.

### Limits

Every distinct value becomes its own row, so data with many decimals, such as measurements, produce long tables with counts of one. In that case, group the values into class intervals yourself before summarizing. Spelling matters for text entries: check that the same answer is typed the same way each time. Rounded shares may not add to exactly 1 on paper even though the underlying counts are correct, and a small sample makes any percentage a shaky guide to a larger population.

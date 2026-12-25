---
tema: calc-cuartiles-rango-intercuartilico-us
titulo: Q1, median, Q3 and IQR: why methods disagree
h1: Quartile calculator with interquartile range and box plot
titulo_seo: Quartile Calculator: IQR, Median and Box Plot Online Free
descripcion: Paste a data list to find Q1, the median, Q3 and the interquartile range, compare three quartile methods and see the box plot for your numbers.
entradilla: Your textbook and your calculator may give different quartiles for the same list, so pick the rule your class uses.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---
### What the range measures

The interquartile range is Q3 − Q1: the width of the middle half of the data. Because it ignores both tails, one extreme score barely affects it, unlike the ordinary range.

### Three rules, one data set

Take the ten values 1, 3, 6, 7, 10, 12, 14, 15, 22 and 120. The median is 11 under each option, but the quartiles depend on the rule.

- **Halves method:** split the sorted list and take the median of each half. Q1 = 6, Q3 = 15, IQR = 9.
- **(n+1)·p positions:** locate a fractional position and interpolate between neighbors. Q1 = 5.25, Q3 = 16.75, IQR = 11.5.
- **n·p positions:** round the position up, or average two values when it is a whole number. Here it matches the halves method, with an IQR of 9.

None of these is a mistake. They are different conventions, so name the one you used when you turn in your work.

### A short list shows it even better

For 1, 2, 3, 4, 5, the n·p rule gives quartiles of 2 and 4, an IQR of 2. The halves method leaves the middle value out of both halves and returns 1.5 and 4.5, for an IQR of 3.

### Reading the box plot

The box runs from Q1 to Q3, the line inside marks the median, and the ends show the smallest and largest values. In the first data set, 120 stretches one side far beyond the box, a visual hint that it deserves a second look. The plot alone does not tell you whether it is a typing error or a real observation.

### What to keep in mind

The list needs at least four numbers, and it can hold up to five hundred. Order does not matter, since sorting happens automatically: 8, 1, 7, 2, 6, 3, 5, 4 works as typed and has a median of 4.5. If all entries are identical, as in 7, 7, 7, 7, the IQR is 0. The calculator works from raw values only, not from grouped frequency tables, and it does not apply any outlier cutoff for you.

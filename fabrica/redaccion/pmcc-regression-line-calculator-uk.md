---
tema: calc-regresion-lineal-gb
titulo: Least squares line and PMCC for A level statistics
h1: PMCC and regression line calculator for A level statistics
titulo_seo: PMCC and Regression Line Calculator for A Level Stats
descripcion: Calculate the least squares regression line y = a + bx, Pearson's product moment correlation coefficient and an estimate of y, with interpretation tips.
entradilla: Enter paired observations to obtain the gradient, the intercept, the PMCC and an estimate, then check how sensible that estimate really is.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-25
---

At A level you are expected to get regression coefficients from technology and, more importantly, to say what they mean in context. This page does the arithmetic so that you can practise the interpretation.

### What is reported

The line takes the form y = a + bx. Its gradient is b = Sxy/Sxx and its intercept is a = ȳ − b x̄, which forces the line through the mean point. The product moment correlation coefficient is r = Sxy/√(Sxx Syy) and always lies between −1 and 1.

### A deliberately curved data set

Enter (1, 1), (2, 4), (3, 9) and (4, 16), which are square numbers. The calculator returns y = −5 + 5x, with r about 0.98 and r² about 0.97. Those figures look superb, yet the relationship is not linear at all.

Now ask for an estimate at x = 5. The line says 20, while the pattern of squares gives 25. Two lessons follow: a high PMCC does not certify that a straight line is the right model, and estimating beyond the observed values can go badly wrong.

### Phrasing an interpretation

- **Gradient:** the estimated change in y for each one-unit increase in x, stated with the names and units of your variables.
- **Intercept:** the predicted y when x is zero. Ask whether zero makes sense; here a negative value for a square would be nonsense.
- **PMCC:** describe direction and strength of linear association only.

### Which way round?

Use this line to estimate y from x, where x is the explanatory variable. Swapping the columns gives a different line, not a rearrangement of the same one, unless the points are perfectly collinear.

### When the answer is missing

If all the x values are equal there is no gradient to find. If all the y values match, as with (1, 5), (2, 5) and (3, 5), the line is flat and the correlation has no defined value. The tool does not carry out hypothesis tests on r, draw a scatter diagram or flag outliers, so inspect your data yourself. Coded data must also be decoded by hand before you quote a final equation.

---
tema: calc-ecuacion-exponencial-gb
titulo: Bringing the unknown down from the power with logarithms
h1: Exponential equations calculator: solve a·b^(kx) + c = d with logs
titulo_seo: Exponential Equations Calculator: Solve Using Logarithms
descripcion: Solve a·b^(kx) + c = d with logarithms: isolate the power, take natural logs and get x, or see at once why an A level equation has no real solution at all.
entradilla: When x sits in the index, ordinary rearranging stops short. This page isolates the power first and then uses logs to free the unknown.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-26
---

A level students meet equations where the letter you want is an exponent. You cannot divide it out or take an ordinary root, yet a logarithm turns that index into a plain multiplier, and from there the algebra is familiar.

### Two moves before the logs

Start with a·b^(kx) + c = d. Subtract c from both sides, then divide by a. The power now stands alone and equals a single number, which we call q:

- q = (d − c) ÷ a
- b^(kx) = q
- x = ln q ÷ (k × ln b), provided q is greater than zero

Choose your own positive base or the number e, roughly 2.72. In the second case ln b is simply 1, so the bottom of the fraction shrinks to k.

### A run through with real values

Take a = 5, b = 10, k = 2, c = 0 and d = 50,000. Dividing by 5 gives q = 10,000, a tidy power of ten: 10 raised to 4. So the whole index, kx, must be 4, and halving it gives **x = 2**. Substituting back, 5 times 10 to the power 4 returns 50,000.

Numbers are rarely so kind. For 2 raised to x equalling 10, no whole power works: 3 is too small and 4 too big. Logs give **x = 3.32** to two decimal places.

A base between zero and one behaves differently. With a = 2, b = 0.5 and d = 16 you need a half raised to x to make 8, and the answer is negative: x = −3.

### When nothing fits

A positive base raised to any real power stays positive. If q turns out to be zero or negative, there is no real x to report. Try a = 2, b = 5, c = 10 and d = 4: the division gives −3, and the calculator says so instead of inventing a value. The same happens when c and d are equal, because q is then zero.

Note that a negative a is not a problem in itself. With a = −2, b = 3, k = −1, c = 20 and d = 2, the two negatives cancel, q is 9 and x = −2.

### What stays outside

The tool handles one power term only. Equations with the unknown in two different exponents, or those that turn into a quadratic in b^x, need working of their own. Answers are rounded decimals, so if an exam question asks for an exact form, leave your result written as a quotient of logarithms.

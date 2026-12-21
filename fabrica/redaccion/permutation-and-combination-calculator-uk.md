---
tema: calc-combinatoria-uk
titulo: Systematic counting for GCSE and A level, without long lists
h1: Permutation and Combination Calculator for GCSE and A Level
titulo_seo: Permutations and Combinations Calculator for UK Students
descripcion: Work out factorials, arrangements and nCr, with or without repetition. Follow revision-friendly examples and check which counting rule your question needs.
entradilla: Choose a counting method, type in n and k, and check your arrangements or selections in seconds.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet 5.6)
fecha: 2026-12-21
---

At GCSE you are expected to list outcomes systematically and to use the product rule. At A level the notation n! and nCr appears. This calculator covers both stages and is meant for checking your working rather than replacing it.

### Start with the product rule

If one decision can be made in several ways and a second decision follows, you multiply the number of options. Picking a captain and then a vice-captain from a squad is exactly that: the second choice has one person fewer. Carry this on for k places and you reach the arrangements formula, n!/(n − k)!.

Repeating is allowed in other questions. A two-symbol choice made 8 times, such as heads or tails, gives 2^8 = 256 sequences, because no option is used up.

### Then decide whether order counts

A selection ignores order. To get it, take the ordered count and divide by the k! ways of shuffling the chosen items. That is nCr = n!/(k!·(n − k)!). Choosing 2 books from 5 gives 10 possible pairs.

### A harder case: repeats in a selection

Suppose a shop sells 4 kinds of doughnut and you buy 3, with any kind allowed more than once. The box looks the same however you packed it, yet repeats are permitted. Use combinations with repetition:

(n + k − 1)!/(k!·(n − 1)!)

With n = 4 and k = 3 the total is 20. It is a useful exercise to confirm this by listing: all one kind, two alike plus one different, and three different kinds.

### Using the results page

The screen shows your answer, the factorial expression written out and how many digits the number has. A table underneath sets all five methods against each other for the same inputs. If a mark scheme disagrees with you, look for its figure in that table; it often reveals which assumption went astray.

### What it cannot do

Only non-negative whole numbers are accepted. Selections and arrangements without repeats need k no larger than n, while the repeating versions need n of at least 1. Extremely large values are refused and very long answers appear in standard form. Questions with conditions, for instance vowels that must stay next to each other, need your own reasoning first. Treat the fixed block as a single item, count, and then multiply by the ways of ordering inside the block.

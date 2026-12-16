---
tema: calc-tae-desde-tin
titulo: De TIN a TAE: el coste real de un préstamo
h1: Calculadora de TAE desde el TIN: el coste real del préstamo
titulo_seo: Calculadora de TAE desde TIN: coste real del préstamo
descripcion: Calcula la TAE de un préstamo a partir del TIN, la frecuencia de pago y las comisiones iniciales, y descubre el coste real frente al interés nominal.
entradilla: Indica importe, años, TIN, comisiones iniciales y pagos al año para obtener la cuota y la TAE, que refleja el coste real de la financiación.
periodo_datos: no_aplica
redactado_por: IA (Claude Sonnet, Anthropic) a partir del encargo de la estación 5
fecha: 2026-12-16
---

Dos préstamos con el mismo TIN pueden costar cantidades distintas. El TIN es el tipo de interés nominal, pero no recoge cuántas veces al año se pagan los intereses ni las comisiones iniciales. La TAE, o tasa anual equivalente, sí lo hace, y por eso sirve para comparar ofertas. Esta calculadora la obtiene a partir del TIN.

### Cómo se calcula

Se parte de un préstamo con cuotas iguales por el sistema francés. El tipo por periodo es el TIN dividido entre el número de pagos al año, y el número de cuotas es el de años por esos pagos. Después:

- **Sin comisiones**, la TAE es uno más el tipo por periodo, elevado al número de pagos al año, menos uno.
- **Con comisiones**, la TAE es la tasa que iguala lo que recibes, descontadas las comisiones, con el valor actual de todas las cuotas. Como no tiene fórmula cerrada, se resuelve por bisección numérica.

El método sigue las hipótesis del Banco de España: primer pago un periodo después de la firma y gastos abonados al firmar, según su Circular 5/2012.

### Ejemplos resueltos

Un préstamo de 1000 € a 1 año con un TIN del 12 % y 12 pagos al año, sin comisiones, tiene una cuota de 88,85 € y una TAE del 12,68 %: pagar cada mes encarece algo el coste anual respecto al 12 % nominal.

Con comisiones se nota más. Un préstamo de 10.000 € a 5 años, con TIN del 6 %, 300 € de comisiones y pagos mensuales tiene una cuota de 193,33 € y una TAE del 7,52 %. Y con un TIN del 0 % y 50 € de comisiones sobre 1000 € a 1 año, la TAE es del 10,01 %: aunque no haya intereses, las comisiones tienen un coste.

### Límites

- Supone cuotas iguales y tipo fijo; no sirve para tipos variables ni para préstamos con carencia.
- Solo recoge las comisiones que escribas; los seguros u otros gastos vinculados no se añaden.
- Con un solo pago al año y sin comisiones, la TAE coincide con el TIN.
- El valor oficial es el que figura en la ficha informativa que te entregue la entidad; esta cifra es una simulación orientativa.

Compara siempre la TAE de varias ofertas, pero fíjate también en el importe total que pagarás.

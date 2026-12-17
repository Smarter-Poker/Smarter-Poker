# ¿Cómo calculo el valor de una apuesta que puede ser pagada?

[Artículos de herramientas](README.md) · [Todas las guías](../../README.md) · [Índice de funciones de la A a la Z](../../topics.md)

Una apuesta puede ganar de dos maneras. El rival se retira, o el rival paga y tú ganas en el showdown. La [calculadora de valor esperado en varias calles](https://smarter.poker/tools/multi-street-ev-calculator) pondera cada rama. Un ejemplo resuelto muestra el método.

## Una sola apuesta, paso a paso

El bote es 100 y apuestas 50. Estimas que el rival se retira el 40 por ciento de las veces. Cuando paga, ganas el showdown el 30 por ciento de las veces, y no hay más apuestas.

- Se retira, 40 por ciento: ganas los 100 que ya están en el bote.
- Paga y ganas, 18 por ciento: ganas los 100 más los 50 del rival.
- Paga y pierdes, 42 por ciento: pierdes tus 50.

Multiplica y suma: 40 más 27 menos 21 da 46. La apuesta gana 46 en promedio.

## Agregar una calle

Cada calle extra vuelve a dividir una rama. Si el 60 por ciento de las manos llega al turn y la mitad de esas llega al river, el 30 por ciento recorre ese camino completo. Pondera cada resultado final por el producto de todas las probabilidades del camino, y cuenta cada ficha que pagaste para llegar ahí.

## Compara con la alternativa

Una cifra positiva no cierra la pregunta. Compara la apuesta con pasar. Si pasar gana el bote de 100 el 45 por ciento de las veces en el showdown, vale 45, y la ventaja de la apuesta es una ficha.

El resultado es tan bueno como las estimaciones. Cambia la frecuencia de retirada diez puntos y mira si la decisión cambia.

## Lecturas relacionadas

- [¿Cuánta equity necesito para igualar una apuesta?](pot-odds-calculator.md)
- [¿Con qué frecuencia gana as-rey contra una pareja de mano?](poker-odds-calculator.md)
- [Calcular un precio en la mesa](../../manual/calculating-a-price-at-the-table.md#multi-street-expected-value) en el manual para jugadores y organizadores
- [Todas las herramientas de Smarter.Poker](https://smarter.poker/tools)

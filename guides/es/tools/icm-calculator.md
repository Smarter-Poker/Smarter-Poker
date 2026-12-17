# ¿Cuánto vale mi stack de torneo en dinero de premios?

[Artículos de herramientas](README.md) · [Todas las guías](../../README.md) · [Índice de funciones de la A a la Z](../../topics.md)

Las fichas no se pueden cobrar, así que el valor de un stack es la parte del pozo de premios que se espera que gane. El modelo de fichas independientes, o ICM, es la estimación estándar. La [calculadora de ICM](https://smarter.poker/tools/icm-calculator) lo aplica a cualquier conjunto de stacks y premios.

## Un ejemplo resuelto

Tres jugadores tienen 5,000, 3,000 y 2,000 fichas. Los premios son 50, 30 y 20.

El modelo toma la probabilidad de ganar de cada jugador como su proporción de fichas: 50, 30 y 20 por ciento. Para los demás puestos quita al ganador y repite el cálculo entre el resto.

| Stack | Proporción de fichas | Valor según el modelo |
| --- | --- | --- |
| 5,000 | 50 por ciento | 38.4 |
| 3,000 | 30 por ciento | 32.8 |
| 2,000 | 20 por ciento | 28.9 |

Los valores suman el pozo de premios.

## Lo que muestra la tabla

El líder tiene la mitad de las fichas y el 38 por ciento del dinero. El stack corto tiene una quinta parte de las fichas y el 29 por ciento del dinero. Cada ficha vale menos a medida que crece un stack, porque ningún stack puede ganar más que el primer premio.

De ahí se sigue que duplicar un stack no duplica su valor. Esta es la razón para jugar más cerrado cerca de los saltos de pago.

## Límites del modelo

El modelo solo mira los tamaños de stack. Ignora la posición, el tamaño de las ciegas y las diferencias de habilidad. Los stacks muy cortos que están por poner la ciega grande quedan valorados un poco por encima de lo real. Usa el resultado como una estimación sólida para deals y decisiones ajustadas.

## Lecturas relacionadas

- [¿Vale la pena inscribirse tarde en un torneo?](late-reg-calculator.md)
- [¿Cuántas vueltas puede sobrevivir mi stack?](m-ratio-calculator.md)
- [Entender las estructuras y los pagos de torneos](../../manual/understanding-tournament-structures-and-payouts.md#independent-chip-model) en el manual para jugadores y organizadores
- [Todas las herramientas de Smarter.Poker](https://smarter.poker/tools)

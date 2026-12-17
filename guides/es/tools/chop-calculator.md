# ¿Cuál es una forma justa de hacer un deal en un torneo?

[Artículos de herramientas](README.md) · [Todas las guías](../../README.md) · [Índice de funciones de la A a la Z](../../topics.md)

Quedan tres jugadores, es tarde y alguien propone un deal. Hay dos métodos de uso común y dan respuestas distintas. La [calculadora de deals](https://smarter.poker/tools/chop-calculator) muestra ambos.

## El ejemplo

Quedan premios de 600, 300 y 100, 1,000 en total. Los jugadores tienen el 50, 30 y 20 por ciento de las fichas.

## Reparto por fichas (chip chop)

A cada jugador se le garantiza el tercer puesto, que es 100. Los otros 700 se dividen según la proporción de fichas: 350, 210 y 140. Los totales son 450, 310 y 240.

## Modelo de fichas independientes

Este método estima la probabilidad de cada jugador de terminar en cada puesto a partir de los tamaños de stack, y luego valora el stack según los premios. Para los mismos stacks da cerca de 418, 325 y 257.

## Por qué difieren

El chip chop trata cada ficha como si valiera lo mismo. En un torneo no es así. El líder no puede ganar más que el primer premio por muchas fichas que tenga, y el stack corto ya tiene garantizado el tercero. El modelo toma esto en cuenta, así que le da menos al líder y más al stack corto. Aquí la diferencia es de 32 para el líder.

| Método | Líder | Medio | Corto |
| --- | --- | --- | --- |
| Chip chop | 450 | 310 | 240 |
| Modelo | 418 | 325 | 257 |

## Cómo cerrar el deal

Todos los jugadores que quedan deben estar de acuerdo. Cualquiera puede negarse, y el juego continúa. Algunos grupos apartan un monto pequeño para seguir jugándolo. Anoten las cifras acordadas antes de mover las fichas. Consulta la [calculadora de ICM](https://smarter.poker/tools/icm-calculator) para ver el modelo por sí solo.

## Lecturas relacionadas

- [¿Cómo llevo el reloj de un torneo en una partida casera?](home-game-director.md)
- [¿Cuántas fichas de póker necesito para una partida casera?](home-game-kit.md)
- [Dirigir una partida casera](../../manual/directing-a-home-game.md#chop-calculator) en el manual para jugadores y organizadores
- [Todas las herramientas de Smarter.Poker](https://smarter.poker/tools)

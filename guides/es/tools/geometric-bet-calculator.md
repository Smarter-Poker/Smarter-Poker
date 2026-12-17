# ¿Qué tamaño de apuesta mete todas las fichas para el river?

[Artículos de herramientas](README.md) · [Todas las guías](../../README.md) · [Índice de funciones de la A a la Z](../../topics.md)

Tienes una mano muy fuerte con dos calles por jugar y quieres todo el stack en el centro sin una apuesta final desproporcionada. La [calculadora de apuesta geométrica](https://smarter.poker/tools/geometric-bet-calculator) encuentra una fracción del bote que, repetida en cada calle, usa el stack exactamente.

## Un ejemplo de dos calles

El bote es 100 y cada jugador tiene 300 detrás. Apostar cerca del 82 por ciento del bote dos veces lo consigue. La primera apuesta es 82 en 100. Después del call el bote es 265. La segunda apuesta es 218, que de nuevo es el 82 por ciento del bote y no deja nada detrás.

## Un ejemplo de tres calles

Con 100 en el bote y 1,300 detrás, la respuesta es un bote completo cada vez: 100, luego 300, luego 900. Esas tres apuestas suman 1,300.

## De dónde sale el número

Cada apuesta pagada multiplica el bote por uno más dos veces la fracción apostada. El bote final es el bote inicial más ambos stacks. La herramienta busca la fracción que hace coincidir esas cifras en el número de calles elegido.

## Cuándo apartarse de él

Las fracciones iguales hacen crecer el bote lo más rápido posible cuando todas las apuestas se pagan. Eso conviene a rangos formados por manos muy fuertes y faroles. Con manos que quieren un call de manos más débiles, un tamaño menor puede ganar más. El tamaño geométrico es un punto de referencia. Compara con él el tamaño que tenías pensado y pregúntate por qué difieren.

## Lecturas relacionadas

- [¿Cómo calculo el valor de una apuesta que puede ser pagada?](multi-street-ev-calculator.md)
- [¿Cuánta equity necesito para igualar una apuesta?](pot-odds-calculator.md)
- [Calcular un precio en la mesa](../../manual/calculating-a-price-at-the-table.md#geometric-sizing) en el manual para jugadores y organizadores
- [Todas las herramientas de Smarter.Poker](https://smarter.poker/tools)

# ¿Qué tan seguro puedo estar de mi win rate?

[Artículos de herramientas](README.md) · [Todas las guías](../../README.md) · [Índice de funciones de la A a la Z](../../topics.md)

Un win rate medido sobre una muestra es una estimación. La tasa real está en algún punto de un rango a su alrededor. La [calculadora de confianza del win rate](https://smarter.poker/tools/winrate-confidence-calculator) da ese rango.

## Un ejemplo resuelto

Un jugador ha ganado 5 ciegas grandes cada 100 manos en 50,000 manos, con una desviación estándar de 90 cada 100.

El error estándar es la desviación estándar dividida entre la raíz cuadrada del número de bloques de 100 manos. Hay 500 bloques. La raíz cuadrada es cerca de 22.4, así que el error estándar es cerca de 4.

Un intervalo del 95 por ciento es aproximadamente dos errores estándar a cada lado. La tasa real está entre cerca de menos 3 y más 13.

Después de 50,000 manos, este jugador no puede descartar ser un pequeño perdedor.

## Cómo se estrecha el rango

Cuadruplicar la muestra reduce el rango a la mitad. Con 200,000 manos y las mismas cifras, el intervalo va de cerca de 1 a 9. Estar seguro de que una tasa es positiva requiere muchas más manos de las que la mayoría de los jugadores supone.

## Cómo leerlo con sensatez

- El centro del rango sigue siendo la mejor estimación individual.
- Un rango que incluye el cero no significa que seas un jugador perdedor. Significa que la muestra no puede resolver la pregunta.
- Los jugadores en vivo a 30 manos por hora necesitan años para llegar a muestras que los jugadores online alcanzan en meses.

## Dónde se fuerza el modelo

El cálculo supone que cada mano sale de las mismas condiciones. Los cambios de límites, de rivales y de tu propio juego rompen ese supuesto. Usa los resultados más recientes de un solo tipo de juego cuando sea posible.

Consulta la [calculadora de varianza](https://smarter.poker/tools/variance-calculator) para la versión de la misma idea que mira hacia adelante.

## Lecturas relacionadas

- [¿Cuántos buy-ins debe tener un bankroll?](bankroll-calculator.md)
- [¿Qué registros debe llevar un jugador de póker para los impuestos?](poker-tax-calculator.md)
- [Planificar y revisar una sesión](../../manual/planning-and-reviewing-a-session.md#win-rate-confidence) en el manual para jugadores y organizadores
- [Todas las herramientas de Smarter.Poker](https://smarter.poker/tools)

# ¿Cómo convierto un historial de manos sin cambiar el bote?

[Artículos de herramientas](README.md) · [Todas las guías](../../README.md) · [Índice de funciones de la A a la Z](../../topics.md)

Una mano convertida que muestra el bote equivocado es peor que no tener mano, ya que cualquier consejo basado en ella está mal. El [conversor de manos](https://smarter.poker/tools/hand-converter) cambia el formato de un historial de manos para compartirlo. Una sola comprobación detecta la mayoría de los errores.

## Subir en o subir a

Las ciegas son 1 y 2. Un jugador abre a 6. La siguiente línea dice "raises 12". Los formatos no coinciden en lo que eso significa.

- Sube a 12: el bote es 1 más 2 más 6 más 12, o 21.
- Sube en 12, a 18: el bote es 1 más 2 más 6 más 18, o 27.

Una diferencia de 6 fichas antes del flop se convierte en una diferencia mucho mayor para el river, porque cada apuesta posterior se dimensiona a partir del bote.

## Una comprobación en tres pasos

1. Suma el bote a mano en el flop y compáralo con la versión convertida.
2. Confirma que el botón y las ciegas están en los jugadores correctos. Un asiento desplazado cambia todas las etiquetas de posición.
3. Compara el stack final de cada jugador con el original.

## Antes de compartir

Quita los nombres de usuario si la mano va a un lugar público. Indica el juego, los límites y los tamaños de stack en ciegas grandes, ya que los lectores los necesitan para decir algo útil. Si conoces tus cartas y no el resultado, dilo. Los consejos son mejores cuando no están influidos por el desenlace.

Convierte primero una sola mano. Cuando pase la comprobación, convierte el resto de la sesión.

## Lecturas relacionadas

- [¿Cómo inserto una calculadora de póker en un artículo?](embeds.md)
- [¿De qué tamaño debe ser un 3-bet?](3bet-calculator.md)
- [Decisiones preflop y de formato](../../manual/preflop-and-format-decisions.md#hand-converter) en el manual para jugadores y organizadores
- [Todas las herramientas de Smarter.Poker](https://smarter.poker/tools)

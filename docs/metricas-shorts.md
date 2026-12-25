# Métricas y post-mortem de Shorts

## Variables mínimas

- Retención a 3 segundos.
- Porcentaje de finalización.
- Loops por vista.
- Comentarios verificables por cada 1.000 vistas.
- Suscriptores por cada 1.000 vistas.
- Abandonos por segundo.

## Umbrales iniciales

Son hipótesis de partida y deben recalibrarse con los primeros datos:

- Retención a 3 s: objetivo 65%; si la mediana de tres Shorts baja de 55%, reescribir los hooks.
- Finalización: objetivo 45%.
- Loops por vista: objetivo 12%.
- Comentarios verificables por 1.000 vistas: objetivo 4.
- Suscriptores por 1.000 vistas: objetivo 1,5.

## Ventanas

Registrar datos a las 24 horas, 72 horas y 7 días.

## Post-mortem

Cada Short debe producir una sola hipótesis falsable, por ejemplo:

> “El hook empezaba con una negación y la retención cayó durante los primeros tres segundos.”

No escribir informes genéricos. La hipótesis debe cambiar una sola variable en el siguiente experimento.

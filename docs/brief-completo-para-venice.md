# Brief completo para revisión externa — Wizzard 404

## Instrucciones

Este documento resume el proyecto actual. Úsalo como contexto completo para auditar el sistema y proponer mejoras. No te limites a elogiarlo: busca fallos, contradicciones, costes ocultos y decisiones que puedan perjudicar la calidad.

## 1. Proyecto

**Nombre:** Wizzard 404

**Formato principal:** YouTube Shorts verticales de 20–60 segundos.

**Nicho:** monstruos y misterio dentro de Roblox.

**Objetivo:** construir una marca reconocible mediante criaturas originales, historias cortas, pistas visuales, finales sorprendentes y comentarios verificables.

## 2. Identidad visual

- Personaje estilo Roblox.
- Gorro de invierno azul oscuro: elemento principal de reconocimiento.
- Sudadera gris.
- Pantalones negros.
- Zapatillas blancas.
- Cara simple y sonriente.
- Estética general: Roblox + terror + misterio + glitch.
- Logo: cabeza del personaje con gorro azul.
- Banner: pasillo inquietante, niebla, luz fría, luz roja y texto WIZZARD 404.

Assets del repositorio:

- Logo: https://github.com/wizzadrds/wizzard-404/blob/main/assets/logo_personaje.webp
- Banner: https://github.com/wizzadrds/wizzard-404/blob/main/assets/banner_wizzard_404.webp
- Modelo Roblox: https://github.com/wizzadrds/wizzard-404
- Voz documentada: https://github.com/wizzadrds/wizzard-404/blob/main/docs/personaje-voz.md

## 3. Voz

**Voz seleccionada:** Joan — Deep Mystery & Warm.

- Español latinoamericano.
- Profunda, cálida y misteriosa.
- Debe usar pausas, énfasis y susurros de forma controlada.
- La voz no debe sonar excesivamente lenta ni teatral.

## 4. Dirección creativa

No queremos basar el canal en magia, fantasía épica ni leyendas famosas contadas literalmente.

La fórmula creativa es:

> objeto cotidiano + costumbre del pueblo + regla rompible + monstruo original de Roblox

El folclore local solo sirve como inspiración. La criatura debe poder entenderse aunque el espectador no conozca el pueblo.

Cada monstruo necesita:

1. Origen mundano.
2. Señal visual.
3. Una regla clara.
4. Un coste si se rompe.
5. Una excepción o debilidad.
6. Una frase de vecino.
7. Un loop final con un detalle cambiado.

Reglas adicionales:

- El monstruo no debe llamarse como una leyenda famosa.
- Debe tener un cuerpo construible con piezas de Roblox.
- No usar gore.
- No presentar rumores como hechos reales.
- No revelar datos sensibles de personas o lugares reales.
- Evitar repetir pueblo abandonado, casa embrujada y bosque nocturno como fondos por defecto.

## 5. Mecánicas obligatorias de Shorts

Cada Short debe incluir tres pistas visuales:

1. Una pista que contradiga la regla.
2. Una pista escondida durante pocos fotogramas.
3. Una pista distinta en el loop final.

Los comentarios deben pedir una respuesta comprobable:

- Contar algo.
- Elegir entre dos opciones.
- Nombrar al monstruo.
- Detectar qué cambió.
- Señalar una contradicción.

Nunca depender solo de “comenta si te gustó”.

## 6. Pipeline multiagente actual

1. **Scout:** tendencias, competencia y saturación del canal.
2. **Generadores divergentes:**
   - monstruo del pueblo,
   - premisa imposible,
   - objeto maldito,
   - mutador de patrones ganadores.
3. **Gate duro:** IP, canon, coste, duración, comprensión y tratamiento responsable.
4. **Torneo pairwise:** compara ideas entre sí y contra referencias.
5. **Arquitecta narrativa:** beat sheet y presupuesto de palabras.
6. **Guionista/especificadora de voz:** un guion final y tres hooks.
7. **Críticos:** lógica, aburrimiento y previsibilidad.
8. **Editor de retención:** aplica como máximo cinco cambios.
9. **Dirección y producción:** storyboard, sonido, texto, assets, tareas y horas.
10. **QA binaria.**
11. **Aprobación humana:** aprobar, devolver o matar.
12. **Publicación y post-mortem:** métricas y memoria.

Arquitectura completa:
https://github.com/wizzadrds/wizzard-404/blob/main/docs/arquitectura-ias-shorts.md

Esquema de datos:
https://github.com/wizzadrds/wizzard-404/blob/main/schemas/short-idea.schema.json

## 7. Primeros monstruos propuestos

1. **El Perro sin Sombra**
   - Regla: no alimentes a un perro que no tiene sombra.
   - Señal: no proyecta sombra aunque haya luz.
   - Excepción: come de la mano, no del plato.

2. **La Silla Prestada**
   - Regla: ninguna silla prestada puede pasar la medianoche fuera.
   - Señal: la silla se mueve unos centímetros.
   - Excepción: se sienta si le pones un plato.

3. **El Que Debe**
   - Regla: paga antes de que anochezca o él cobra.
   - Señal: la libreta de fiado aparece abierta.
   - Excepción: acepta cualquier pago, incluso una piedra.

Se recomienda producir primero estos tres por su combinación de originalidad, retención y facilidad.

## 8. Lo que Venice debe evaluar

Audita todo el proyecto y responde:

1. ¿La identidad de monstruos basados en costumbres locales es realmente diferenciadora?
2. ¿La fórmula puede sostener 50 Shorts sin repetirse?
3. ¿Qué reglas del canon faltan?
4. ¿Qué monstruos son demasiado parecidos a tropos conocidos?
5. ¿El pipeline tiene demasiados agentes o pasos?
6. ¿Qué agentes deben fusionarse o desaparecer?
7. ¿Dónde están los cuellos de botella?
8. ¿Cómo mejorar el torneo de ideas?
9. ¿Cómo medir la originalidad sin falsos positivos?
10. ¿Qué datos debe guardar la memoria?
11. ¿Cómo debe funcionar el post-mortem?
12. ¿Cómo se deben diseñar los primeros cinco Shorts como temporada?
13. ¿Qué riesgos existen por usar elementos del pueblo?
14. ¿Cómo adaptar el terror para audiencia de Roblox sin hacerlo infantil o demasiado intenso?
15. ¿Qué cambios concretos aplicarías hoy?

Entrega:

A. Veredicto general.
B. Fallos críticos.
C. Cambios al canon.
D. Cambios al pipeline.
E. Cambios a la ficha de monstruo.
F. Mejor orden de producción.
G. Plan de los primeros cinco Shorts.
H. Recomendaciones de memoria y métricas.
I. Lista de decisiones que no debemos cambiar.
J. Propuesta v3 completa.

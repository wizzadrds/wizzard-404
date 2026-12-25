# Arquitectura v3 de IAs para Shorts de Wizzard 404

Sistema multiagente para Shorts de monstruos y misterio en Roblox. La v3 prioriza identidad, variedad, coste, publicación y aprendizaje.

## Fórmula creativa

**Objeto cotidiano + costumbre del pueblo + regla rompible + cuerpo de Roblox.**

El folclore local es inspiración, no una leyenda que se cuenta literalmente. Cada monstruo debe ser comprensible aunque el espectador no conozca el pueblo.

## Flujo v3

```mermaid
flowchart TD
    A["Humano: brief semanal"] --> B["Guardián de canon"]
    B --> C["Generadores divergentes"]
    C --> D["Tier 0: triaje barato"]
    D --> E["Gate duro"]
    E --> F["Tier 1: duelos contra 3 anclas"]
    F --> G["Tier 2: beat sheet + guion"]
    G --> H["Crítico triple + editor"]
    H --> I["Storyboard + sonido + publicador"]
    I --> J["QA binaria"]
    J --> K["Humano: aprobar / devolver / matar"]
    K --> L["Publicar"]
    L --> M["Métricas y post-mortem"]
    M --> B
```

Ningún agente lee la conversación completa. Cada uno recibe solo su contrato de entrada.

## Siete roles

### 1. Guardián de canon

Posee y actualiza las reglas del mundo. Puede bloquear una idea y escribir la lista de prohibiciones del episodio.

### 2. Scout

Investiga tendencias, competencia, saturación propia y referencias culturales. Devuelve un informe breve y una lista de cosas que no usar.

### 3. Generadores divergentes

Trabajan en paralelo:

- **Costumbre rota:** objeto universal + costumbre social + consecuencia monstruosa.
- **Costumbre muda:** una señal visual o sonora cotidiana que nadie explica.
- **Mutador:** transforma patrones ganadores sin copiar premisas, criaturas ni guiones.

Cada uno devuelve cuatro candidatos JSON. El mutador solo lee ganadores históricos, nunca las propuestas de los otros generadores.

### 4. Gate y torneo

- **Tier 0:** modelo barato reduce 12 candidatos a 4.
- **Gate duro:** bloquea IP, canon, coste, duración, legibilidad del fotograma 1 y tratamiento responsable.
- **Tier 1:** cada finalista se enfrenta a tres anclas fijas: una buena, una media y una mala. Pasa una sola idea.

### 5. Arquitecta-guionista y voz

Devuelve un beat sheet y un solo guion final:

- 90–110 palabras para un Short de 40 segundos.
- Tres hooks alternativos.
- Pista 1 antes del segundo 8 y antes de explicar la regla.
- Pausas, velocidad, énfasis y susurros para Joan.
- Resolución entendible sin narración.

### 6. Crítico-editor de retención

Usa tres lentes: lógica, aburrimiento y previsibilidad. Aplica como máximo cinco cambios y justifica cada cambio con problema, arreglo y ganancia esperada.

### 7. Dirección, producción y publicación

Combina storyboard, cámara, iluminación, sonido, assets, tareas de Roblox Studio, título, texto en pantalla y primer fotograma.

## Ficha obligatoria del monstruo

Un monstruo no entra al canon sin:

1. Origen mundano.
2. Fotograma 1 visible sin audio.
3. Señal y segundo exacto de aparición.
4. Regla única y rompible.
5. Coste visible.
6. Excepción ofrecible con un objeto concreto.
7. Frase de vecino.
8. Punto de ruptura.
9. Resolución sin narración.
10. Loop con encuadre idéntico al primer plano y un detalle cambiado.
11. Familia de regla.

Familias: reciprocidad, conteo, hora, nombre, umbral, imitación y silencio. No se pueden producir dos episodios seguidos de la misma familia ni repetir familia dentro de una ventana de cinco episodios.

## Formato obligatorio

- Duración: 20–60 segundos.
- 90–110 palabras como máximo para un Short de 40 segundos.
- Tres pistas visuales:
  1. contradice la regla;
  2. aparece pocos fotogramas;
  3. cambia en el loop.
- Texto en pantalla: máximo cinco palabras y distinto del título.
- Sin música con letra, gore ni “cuenta la leyenda”.
- Primer plano y último plano con el mismo encuadre.

## Puertas

1. **Gate temprano:** IP, canon, coste, duración, comprensión y referencias locales.
2. **QA final:** checklist binaria de diez puntos.
3. **Humano:** aprobar, devolver con una frase o matar. Tiene veto final.

## Reglas compartidas

- Nicho: monstruos y misterio en Roblox.
- El pueblo no tiene nombre público: se dice “mi pueblo”.
- Mapa fijo: tienda, plaza con reloj parado a las 2:00, callejón del tinaco y reja del cementerio como borde.
- Wizzard entra siempre desde la misma dirección y nunca corre.
- Un perro callejero fijo aparece al menos una vez por episodio como huevo de pascua.
- El monstruo no muestra la cara completa ni dice más de una frase.
- Prohibidos como fondo por defecto: pueblo abandonado, casa embrujada, bosque nocturno, cementerio nocturno y hospital.
- Personaje: gorro azul, sudadera gris, pantalón negro y zapatillas blancas.
- Voz: Joan — Deep Mystery & Warm.
- No copiar ideas, personajes, assets ni guiones.

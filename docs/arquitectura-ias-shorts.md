# Arquitectura v2 de IAs para Shorts de Wizzard 404

Sistema multiagente para Shorts de terror y misterio en Roblox. La versión 2 prioriza convergencia, coste, memoria y publicación.

## Flujo

```mermaid
flowchart TD
    A["Brief semanal humano"] --> B["Scout"]
    B --> C["Generadores divergentes"]
    C --> D["Gate duro: IP, canon, coste"]
    D --> E["Torneo pairwise"]
    E --> F["Beat sheet y presupuesto"]
    F --> G["Guion + tres hooks"]
    G --> H["Críticos especializados"]
    H --> I["Editor de retención"]
    I --> J["Dirección visual, sonido y texto"]
    J --> K["QA binaria"]
    K --> L["Aprobación humana"]
    L --> M["Publicación"]
    M --> N["Métricas y post-mortem"]
    N --> B
```

Regla operativa: cada agente recibe solo su contrato de entrada, no toda la conversación.

## Roles

### 1. Scout

Fusiona tendencias, competidores y saturación del propio canal. También genera un informe de lo que debe evitarse esa semana.

### 2. Generadores divergentes

Trabajan en paralelo con lentes distintas:

- **Premisa imposible:** reglas extrañas que rompen la realidad.
- **Objeto maldito:** un objeto, mapa o personaje con comportamiento inquietante.
- **Mutador de ganadores:** transforma patrones que ya funcionaron sin copiarlos.

Cada uno entrega cuatro ideas en JSON.

### 3. Gate duro

Es binario y barato. Puede bloquear una idea por:

- IP o licencia no resuelta.
- Contradicción con el canon.
- Más de tres horas estimadas de producción.
- Imposibilidad de contarla en 20–60 segundos.
- Regla incomprensible para la audiencia objetivo.

Devuelve únicamente: `pass`, `veto` y `reason`.

### 4. Torneo pairwise

Compara las ideas entre sí y contra una escalera de referencias reales del canal. No usa notas absolutas como criterio principal. Pasan las dos mejores.

### 5. Arquitecta narrativa

Devuelve un beat sheet con:

- Gancho.
- Presupuesto de palabras por beat.
- Pistas visuales.
- Escalada.
- Revelación.
- Mecánica de comentarios.
- Diseño de loop.

### 6. Guionista y especificadora de voz

Escribe un solo guion final y tres hooks alternativos. Especifica para Joan:

- Velocidad.
- Pausas.
- Énfasis.
- Susurros.
- Palabras que deben sonar naturales.

### 7. Críticos y editor de retención

Tres críticos trabajan en paralelo: lógica, aburrimiento y previsibilidad. El editor aplica como máximo cinco cambios y justifica cada uno.

### 8. Dirección y producción

Un solo rol combina:

- Storyboard.
- Cámara.
- Iluminación.
- Texto en pantalla.
- Sonido.
- Assets existentes.
- Tareas de Roblox Studio.
- Estimación de horas.

## Puertas de control

1. **Gate temprano:** IP, canon, coste, duración y comprensión.
2. **QA final:** checklist binaria. Un solo fallo bloquea la publicación.
3. **Humano:** aprobar, devolver con una frase o matar. Tiene poder de veto.

## Puntuación

La puntuación solo desempata. Los criterios son:

- Gancho: 20.
- Originalidad: 20.
- Misterio: 15.
- Retención: 15.
- Producción: 10.
- Comentarios: 10.
- Identidad Wizzard 404: 10.

El rendimiento se calibra mensualmente comparando las puntuaciones con métricas reales.

## Memoria mínima

La memoria debe ser estructurada, no prosa:

- Ideas usadas y rechazadas.
- Canon y reglas del mundo.
- Assets, licencias y horas de producción.
- Guiones y versiones.
- Publicaciones y métricas.
- Anti-library con ideas que fallaron y por qué.

Antes de aceptar una idea se compara contra las ideas anteriores para evitar duplicados.

## Formato de entrega

Todos los agentes deben devolver JSON con:

- `schema_version`
- `id`
- `premise`
- `rule`
- `beats`
- `word_budget`
- `estimated_hours`
- `assets_required`
- `assets_existing`
- `comment_mechanic`
- `on_screen_text`
- `title`
- `voice_spec`
- `ip`
- `verdicts`
- `status`

## Reglas compartidas

- Nicho: terror y misterio en Roblox.
- Personaje: gorro azul, sudadera gris, pantalón negro y zapatillas blancas.
- Voz: Joan — Deep Mystery & Warm.
- Formato: YouTube Shorts verticales de 20–60 segundos.
- Las pistas importantes deben poder entenderse visualmente.
- No copiar ideas, personajes, assets ni guiones de otros creadores.

# Arquitectura v2 de IAs para Shorts de Wizzard 404

Sistema multiagente para Shorts de monstruos y misterio en Roblox. La versión 2 prioriza convergencia, coste, memoria y publicación.

## Dirección creativa

El núcleo del canal son los **monstruos y criaturas**. Cada Short debe presentar una criatura con:

- Diseño visual reconocible.
- Regla o comportamiento propio.
- Misterio que el espectador pueda investigar.
- Pista visual escondida.
- Final sorprendente o en bucle.

La combinación distintiva será: **cosas típicas del pueblo, rumores locales y leyendas cotidianas convertidas en monstruos de Roblox**. No se copiará una leyenda concreta sin transformarla; se usará como punto de partida para crear una criatura original.

## Flujo

```mermaid
flowchart TD
    A["Brief: monstruo + elemento del pueblo"] --> B["Scout"]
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

Fusiona tendencias, competidores, saturación del canal y referencias culturales del pueblo. No convierte una costumbre real en una afirmación factual: la trata como inspiración creativa.

### 2. Generadores divergentes

Trabajan en paralelo con lentes distintas:

- **Monstruo del pueblo:** transforma un lugar, objeto, rumor o costumbre local en criatura.
- **Premisa imposible:** crea una regla monstruosa que rompe la realidad.
- **Objeto maldito:** parte de un objeto cotidiano y lo convierte en amenaza.
- **Mutador de ganadores:** transforma patrones que ya funcionaron sin copiarlos.

Cada uno entrega cuatro ideas en JSON.

### 3. Gate duro

Es binario y barato. Puede bloquear una idea por:

- IP o licencia no resuelta.
- Copia demasiado cercana de una leyenda, juego o creador.
- Contradicción con el canon.
- Más de tres horas estimadas de producción.
- Imposibilidad de contarla en 20–60 segundos.
- Regla incomprensible para la audiencia objetivo.
- Uso de personas o lugares reales de forma dañina o identificable sin necesidad.

Devuelve únicamente: `pass`, `veto` y `reason`.

### 4. Torneo pairwise

Compara las ideas entre sí y contra una escalera de referencias reales del canal. No usa notas absolutas como criterio principal. Pasan las dos mejores.

### 5. Arquitecta narrativa

Devuelve un beat sheet con:

- Gancho del monstruo.
- Regla de la criatura.
- Presupuesto de palabras por beat.
- Pistas visuales.
- Escalada.
- Revelación.
- Mecánica de comentarios.
- Diseño de loop.

### 6. Guionista y especificadora de voz

Escribe un solo guion final y tres hooks alternativos. Especifica para Joan velocidad, pausas, énfasis y susurros.

### 7. Críticos y editor de retención

Tres críticos trabajan en paralelo: lógica del monstruo, aburrimiento y previsibilidad. El editor aplica como máximo cinco cambios y justifica cada uno.

### 8. Dirección y producción

Combina storyboard, cámara, iluminación, texto, sonido, assets, tareas de Roblox Studio y estimación de horas.

## Puertas de control

1. **Gate temprano:** IP, canon, coste, duración, comprensión y tratamiento responsable de referencias locales.
2. **QA final:** checklist binaria. Un solo fallo bloquea la publicación.
3. **Humano:** aprobar, devolver con una frase o matar. Tiene poder de veto.

## Reglas compartidas

- Nicho: monstruos y misterio en Roblox.
- El monstruo debe tener una regla propia y una pista visual.
- El pueblo sirve como inspiración, no como copia literal.
- Personaje: gorro azul, sudadera gris, pantalón negro y zapatillas blancas.
- Voz: Joan — Deep Mystery & Warm.
- Formato: YouTube Shorts verticales de 20–60 segundos.
- No copiar ideas, personajes, assets ni guiones de otros creadores.

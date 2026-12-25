# Wizzard 404 — Multiagente MVP

Este MVP ejecuta el pipeline de Shorts y guarda la memoria en SQLite.

## Ejecutar en modo simulación

```bash
python automation/pipeline.py --brief automation/brief.example.json --dry-run
```

## Opción recomendada: Venice API

Venice usa una API compatible con OpenAI. Tiene un nivel gratuito con límites, por lo que no se debe asumir que es ilimitado.

Configura la clave sin escribirla en GitHub:

```bash
export VENICE_API_KEY="tu_clave_local"
export LLM_BASE_URL="https://api.venice.ai/api/v1"
export LLM_MODEL="default"
python automation/pipeline.py --brief automation/brief.example.json
```

## Alternativa local gratuita: Ollama

Instala Ollama y descarga un modelo local. No necesitas API key ni pagar por cada llamada:

```bash
ollama pull llama3.2:3b
ollama serve
python automation/pipeline.py --brief automation/brief.example.json
```

Para usar Ollama, configura `LLM_PROVIDER=ollama`, `LLM_BASE_URL=http://localhost:11434` y `LLM_MODEL=llama3.2:3b`.

## Proveedor compatible opcional

También puede usarse otro endpoint configurando `LLM_PROVIDER`, `LLM_BASE_URL`, `LLM_API_KEY` y `LLM_MODEL`. El sistema no publica automáticamente: deja los resultados para revisión humana.

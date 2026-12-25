# Wizzard 404 — Multiagente MVP

Este MVP ejecuta el pipeline de Shorts y guarda la memoria en SQLite.

## Ejecutar en modo simulación

```bash
python automation/pipeline.py --brief automation/brief.example.json --dry-run
```

## Opción gratuita recomendada: Ollama

Instala Ollama y descarga un modelo local. No necesitas API key ni pagar por cada llamada:

```bash
ollama pull llama3.2:3b
ollama serve
python automation/pipeline.py --brief automation/brief.example.json
```

El programa usa por defecto `http://localhost:11434`, el modelo `llama3.2:3b` y el proveedor `ollama`.

## Proveedor compatible opcional

También puede usarse otro endpoint configurando `LLM_PROVIDER`, `LLM_BASE_URL`, `LLM_API_KEY` y `LLM_MODEL`. El sistema no publica automáticamente: deja los resultados para revisión humana.

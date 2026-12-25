# Wizzard 404 — Multiagente MVP

Este MVP ejecuta el pipeline de Shorts y guarda la memoria en SQLite.

## Ejecutar en modo simulación

```bash
python automation/pipeline.py --brief automation/brief.example.json --dry-run
```

## Proveedor compatible

Configura `LLM_BASE_URL`, `LLM_API_KEY` y `LLM_MODEL` para usar un endpoint compatible con Chat Completions. El sistema no publica automáticamente: deja los resultados para revisión humana.

# Wizzard 404 — Multiagente MVP

Este MVP ejecuta el pipeline de Shorts y guarda la memoria en SQLite.

## Ejecutar en modo simulación

```bash
python automation/pipeline.py --brief automation/brief.example.json --dry-run
```

## Opción recomendada: Gemini API

Gemini ofrece un endpoint compatible con OpenAI. Google AI Studio permite crear una clave y el nivel gratuito tiene límites de cuota.

Configura la clave sin escribirla en GitHub:

```bash
set GEMINI_API_KEY=tu_clave_local
set LLM_API_KEY=%GEMINI_API_KEY%
set LLM_BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai
set LLM_MODEL=gemini-2.5-flash
python automation\\pipeline.py --brief automation\\brief.example.json
```

En PowerShell usa `$env:...` en lugar de `set`.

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

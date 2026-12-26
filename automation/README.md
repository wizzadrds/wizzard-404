# Wizzard 404 — Pipeline multiagente v2

El pipeline separa propuestas del LLM y decisiones deterministas de Python. Guarda
cada ejecución en SQLite y deja el resultado para revisión humana.

## Probar sin gastar API

Desde la raíz del repositorio:

```powershell
python automation\pipeline.py --brief automation\brief.example.json --dry-run
```

## Ejecutar con Gemini

Configura todas las variables en la misma ventana de PowerShell:

```powershell
$env:LLM_API_KEY = "TU_CLAVE_DE_GEMINI"
$env:LLM_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai"
$env:LLM_MODEL = "gemini-3.5-flash-lite"
$env:LLM_PROVIDER = "openai"
python automation\pipeline.py --brief automation\brief.example.json
```

El pipeline genera cinco propuestas independientes, rechaza las que incumplen el
canon, selecciona una sola, registra sus entidades, comprueba continuidad y léxico,
crea cuatro beats de 40 segundos, valida un guion de 95-105 palabras, ejecuta
guardián semántico, crítica y reescritura obligatoria, y pasa QA determinista
antes de crear la producción.

## Archivos principales

- `validators.py`: reglas duras que no se delegan al LLM.
- `scoring.py`: puntuación y selección de un único ganador.
- `qa_deterministic.py`: QA contable.
- `versions.py`: historial append-only de cada guion.
- `pipeline.py`: orquestación completa.

## Resultado

Cada ejecución crea:

```text
runs/<run_id>/result.json
```

Estados posibles: `pending_review` o `rejected`. `pending_review` exige revisión
humana antes de aprobar o producir el vídeo. Un Short rechazado no se publica.

## Alternativa local gratuita: Ollama

```powershell
ollama pull llama3.2:3b
ollama serve
$env:LLM_PROVIDER = "ollama"
$env:LLM_BASE_URL = "http://localhost:11434"
$env:LLM_MODEL = "llama3.2:3b"
python automation\pipeline.py --brief automation\brief.example.json
```

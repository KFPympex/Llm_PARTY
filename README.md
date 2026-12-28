# Llm_PARTY

Ejercicios en Python con modelos de lenguaje: en local con [Ollama](https://ollama.com) y en la nube con
[Groq](https://console.groq.com).

| Archivo | Qué hace | Necesita |
| -- | -- | -- |
| `groq/app1.1.py` | Pregunta a un profesor de probabilidad y estadística | `GROQ_API_KEY` |
| `aplicacion/00_holamundo/app2.py` | Describe la imagen `bd.png` | Ollama con `llava` |
| `01_jsjsj/app3.py` | Convierte texto en una consulta SQL y la ejecuta | Ollama y `DATABASE_URL` |
| `app.py` | Vacío | – |

## Instalación

```shell
python -m venv .venv
source .venv/bin/activate      # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env           # y completa lo que vayas a usar
python groq/app1.1.py
```

## Ollama

```shell
curl -fsSL https://ollama.com/install.sh | sh   # instalar (Linux)
ollama serve                                    # iniciar el servidor
ollama run tinyllama                            # chat; Ctrl+D para salir
ollama run llava                                # modelo que entiende imágenes
```

Consulta directa a la API:

```shell
curl http://localhost:11434/api/generate -d '{
  "model": "tinyllama",
  "prompt": "¿por qué el cielo es azul?",
  "stream": false
}'
```

## Seguridad

- Las claves van en `.env`, que Git ignora. Nunca en el código: este repositorio es público.
- `app3.py` ejecuta SQL escrito por un modelo. Muestra la consulta y pide confirmación; aun así, usa un usuario
  de base de datos de solo lectura.

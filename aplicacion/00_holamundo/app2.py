import base64
from pathlib import Path

import requests

# bd.png está en la raíz del repositorio
RUTA = Path(__file__).resolve().parents[2] / "bd.png"
URI = "http://localhost:11434/api/generate"

data = {
    "model": "llava",
    "prompt": "Explain this image to me",
    "images": [base64.b64encode(RUTA.read_bytes()).decode("utf-8")],
    "stream": False,
}

response = requests.post(URI, json=data, timeout=120)
response.raise_for_status()
print(response.json()["response"])

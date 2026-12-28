"""Convierte una petición en texto a SQL con Ollama y la ejecuta en una base de datos."""
import os
import re

import pandas as pd
import requests
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "tinyllama")


def generar_sql(descripcion: str) -> str:
    payload = {
        "model": OLLAMA_MODEL,
        "prompt": f"Write one SQL SELECT query for this request. Answer only with the SQL: {descripcion}",
        "stream": False,
    }
    response = requests.post(OLLAMA_URL, json=payload, timeout=120)
    response.raise_for_status()
    return limpiar_sql(response.json()["response"])


def limpiar_sql(respuesta: str) -> str:
    """Quita el formato Markdown y acepta solo una consulta SELECT.

    El SQL lo escribe un modelo: no se debe ejecutar sin revisarlo. Este filtro es una ayuda,
    la protección real es conectarse con un usuario de base de datos de solo lectura.
    """
    sql = re.sub(r"```(?:sql)?", "", respuesta, flags=re.IGNORECASE).strip().rstrip(";").strip()
    if not re.match(r"select\b", sql, re.IGNORECASE) or ";" in sql:
        raise ValueError(f"El modelo no devolvió una sola consulta SELECT: {sql!r}")
    return sql


def consultar(sql: str, db_url: str) -> pd.DataFrame:
    with create_engine(db_url).connect() as connection:
        return pd.read_sql_query(text(sql), connection)


if __name__ == "__main__":
    db_url = os.getenv("DATABASE_URL")
    if not db_url:
        raise SystemExit("Falta DATABASE_URL. Copia .env.example como .env y escribe la conexión.")

    consulta = generar_sql("Obtener todos los registros de la tabla usuarios donde la edad sea mayor a 30")
    print("SQL generado:", consulta)
    if input("¿Ejecutarlo? (s/n): ").strip().lower() == "s":
        print(consultar(consulta, db_url).head())

"""Carga del modelo: un joblib con el payload {"modelo", "variables", "version"} (B3)."""
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any

import joblib

from envios.config import RUTA_MODELO
from envios.data.features import VARIABLES

CLAVES_PAYLOAD = {"modelo", "variables", "version"}


class ModeloIncompatible(ValueError):
    """El fichero existe pero no corresponde con el codigo actual (HECHO)."""


@dataclass(frozen=True)
class ModeloCargado:
    """Modelo listo para predecir (HECHO)."""

    modelo: Any
    version: str


@lru_cache
def cargar_modelo(ruta: Path = RUTA_MODELO) -> ModeloCargado:
    """Carga el payload una sola vez y comprueba que es compatible."""
    # TODO B3:
    #   - el modelo se carga una sola vez y se reutiliza;
    #   - si el fichero no existe: FileNotFoundError que diga como generarlo
    #     ("uv run entrenar");
    #   - si el payload no es un dict con CLAVES_PAYLOAD, o sus variables no son
    #     exactamente VARIABLES: ModeloIncompatible;
    #   - devuelve ModeloCargado(modelo=..., version=...).
    ruta = Path(ruta)
    if not ruta.exists():
        raise FileNotFoundError(f"No existe el modelo en {ruta}. Generalo con: uv run entrenar")

    payload = joblib.load(ruta)
    if not isinstance(payload, dict) or set(payload) != CLAVES_PAYLOAD:
        raise ModeloIncompatible(f"El fichero {ruta} no tiene las claves {sorted(CLAVES_PAYLOAD)}")
    if list(payload["variables"]) != VARIABLES:
        raise ModeloIncompatible("Las variables del modelo no coinciden con VARIABLES")

    return ModeloCargado(modelo=payload["modelo"], version=payload["version"])

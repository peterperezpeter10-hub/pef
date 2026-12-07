"""Autenticacion con la cabecera X-API-Key (C2)."""
import secrets
from typing import Annotated

from fastapi import Header, HTTPException, status

from app.config import obtener_api_key

MENSAJE_NO_AUTORIZADO = "API key incorrecta o ausente"


def verificar_api_key(x_api_key: Annotated[str | None, Header()] = None) -> None:
    """401 si no hay clave configurada, si falta la cabecera o si no coincide."""
    # TODO C2: 401 con detail=MENSAJE_NO_AUTORIZADO en los tres casos.
    #   Compara de forma segura.
    api_key = obtener_api_key()
    if not api_key or not x_api_key or not secrets.compare_digest(x_api_key, api_key):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=MENSAJE_NO_AUTORIZADO,
        )

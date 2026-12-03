"""Dependencias de FastAPI: autenticación JWT e inyección de capas."""
import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from ..core.security import decodificar_token
from ..repositories import (
    tablero_repositorio,
    tarea_repositorio,
    usuario_repositorio,
)
from ..schemas.usuario import UsuarioOut
from ..services import TableroServicio, TareaServicio, UsuarioServicio

_bearer = HTTPBearer(auto_error=False)


# ------------------------------------------------------------------ servicios
def get_usuario_servicio() -> UsuarioServicio:
    return UsuarioServicio(usuario_repositorio)


def get_tablero_servicio() -> TableroServicio:
    return TableroServicio(tablero_repositorio)


def get_tarea_servicio() -> TareaServicio:
    return TareaServicio(tablero_repositorio, tarea_repositorio)


# --------------------------------------------------------------- autenticación
def get_usuario_actual(
    credenciales: HTTPAuthorizationCredentials | None = Depends(_bearer),
    servicio: UsuarioServicio = Depends(get_usuario_servicio),
) -> UsuarioOut:
    """Valida el Bearer token y devuelve el usuario de la petición."""
    if credenciales is None:
        raise HTTPException(
            status_code=401,
            detail="Falta el token de acceso",
            headers={"WWW-Authenticate": "Bearer"},
        )
    try:
        datos = decodificar_token(credenciales.credentials)
        usuario_id = int(datos.get("sub", ""))
    except (jwt.InvalidTokenError, ValueError, TypeError):
        raise HTTPException(
            status_code=401,
            detail="Token inválido o expirado",
            headers={"WWW-Authenticate": "Bearer"},
        )
    usuario = servicio.obtener_por_id(usuario_id)
    if usuario is None:
        raise HTTPException(
            status_code=401,
            detail="Token inválido",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return usuario

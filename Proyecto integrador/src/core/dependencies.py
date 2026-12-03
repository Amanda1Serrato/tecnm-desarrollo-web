from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer

from src.core.security import JWTError, decode_token
from src.models.entities import Usuario
from src.repositories.memory import RepositorioEnMemoria, repository
from src.services.project import ProjectService

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/token", auto_error=False)


def get_repository() -> RepositorioEnMemoria:
    return repository


def get_service(repo: RepositorioEnMemoria = Depends(get_repository)) -> ProjectService:
    return ProjectService(repo)


def get_current_user(
    token: str | None = Depends(oauth2_scheme),
    repo: RepositorioEnMemoria = Depends(get_repository),
) -> Usuario:
    unauthorized = HTTPException(
        status_code=401,
        detail="Autenticación requerida o token inválido",
        headers={"WWW-Authenticate": "Bearer"},
    )
    if not token:
        raise unauthorized
    try:
        claims = decode_token(token)
        user_id = int(claims["sub"])
    except (JWTError, KeyError, TypeError, ValueError):
        raise unauthorized
    user = repo.usuario_por_id(user_id)
    if user is None or claims.get("rol") != user.rol:
        raise unauthorized
    return user

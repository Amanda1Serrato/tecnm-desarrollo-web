"""Proyecto Integrador · Dominio Tablero → Tarea.

Hito 2: capas router → servicio → repositorio, registro/login con JWT y roles.
"""
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from .core.errores import ErrorNegocio
from .routers import auth, health, tableros, tareas

app = FastAPI(
    title="API Tablero → Tarea",
    version="0.2.0",
    summary="Proyecto Integrador · Desarrollo de Aplicaciones Web (DAB-2201)",
    description=(
        "API con dos entidades relacionadas (Tablero 1 → N Tarea) y un usuario. "
        "Permite registrar usuarios, iniciar sesión con JWT, registrar tableros, "
        "crear tareas dentro de ellos, consultar, filtrar por estado y eliminar.  \n"
        "**Hito 2:** capas router → servicio → repositorio, contraseñas con bcrypt, "
        "tokens JWT firmados y roles `user`/`admin` (RBAC)."
    ),
    openapi_tags=[
        {"name": "Salud", "description": "Estado del servicio."},
        {"name": "Autenticación", "description": "Registro de usuarios y login con JWT."},
        {"name": "Tableros", "description": "CRUD de la entidad principal."},
        {"name": "Tareas", "description": "Entidad secundaria (hijos de un tablero)."},
    ],
)

app.include_router(health.router)
app.include_router(auth.router)
app.include_router(tableros.router)
app.include_router(tareas.router)


@app.exception_handler(ErrorNegocio)
async def manejar_error_negocio(request: Request, exc: ErrorNegocio) -> JSONResponse:
    """Convierte los errores de negocio en respuestas JSON sin trazas internas."""
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.mensaje})

"""Proyecto Integrador · Dominio Tablero → Tarea.

Hito 1: API en memoria con validación, errores semánticos y OpenAPI.
"""
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from .core.errores import ErrorNegocio
from .routers import health, tableros, tareas

app = FastAPI(
    title="API Tablero → Tarea",
    version="0.1.0",
    summary="Proyecto Integrador · Desarrollo de Aplicaciones Web (DAB-2201)",
    description=(
        "API con dos entidades relacionadas (Tablero 1 → N Tarea) y un usuario. "
        "Permite registrar tableros, crear tareas dentro de ellos, consultar, "
        "filtrar por estado y eliminar.  \n"
        "En el Hito 1 los datos viven en memoria y se usa un usuario fijo; "
        "la autenticación con JWT llega en el Hito 2 y la persistencia en el Hito 3."
    ),
    openapi_tags=[
        {"name": "Salud", "description": "Estado del servicio."},
        {"name": "Tableros", "description": "CRUD de la entidad principal."},
        {"name": "Tareas", "description": "Entidad secundaria (hijos de un tablero)."},
    ],
)

app.include_router(health.router)
app.include_router(tableros.router)
app.include_router(tareas.router)


@app.exception_handler(ErrorNegocio)
async def manejar_error_negocio(request: Request, exc: ErrorNegocio) -> JSONResponse:
    """Convierte los errores de negocio en respuestas JSON sin trazas internas."""
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.mensaje})

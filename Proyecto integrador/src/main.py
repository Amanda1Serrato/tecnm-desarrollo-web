from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from src.routers.api import router
from src.services.project import DuplicateUser, Forbidden, InvalidCredentials, MissingResource

app = FastAPI(title="Tablero y Tarea API", version="0.2.0")
app.include_router(router)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.exception_handler(DuplicateUser)
async def duplicate_handler(_request: Request, _exc: DuplicateUser):
    return JSONResponse(status_code=409, content={"error": {"codigo": "CONFLICTO", "mensaje": "El usuario ya existe"}})


@app.exception_handler(InvalidCredentials)
async def credentials_handler(_request: Request, _exc: InvalidCredentials):
    return JSONResponse(status_code=401, content={"error": {"codigo": "NO_AUTORIZADO", "mensaje": "Credenciales incorrectas"}}, headers={"WWW-Authenticate": "Bearer"})


@app.exception_handler(MissingResource)
async def missing_handler(_request: Request, _exc: MissingResource):
    return JSONResponse(status_code=404, content={"error": {"codigo": "NO_ENCONTRADO", "mensaje": "El recurso no existe"}})


@app.exception_handler(Forbidden)
async def forbidden_handler(_request: Request, _exc: Forbidden):
    return JSONResponse(status_code=403, content={"error": {"codigo": "PROHIBIDO", "mensaje": "Acceso denegado"}})


@app.exception_handler(RequestValidationError)
async def validation_handler(_request: Request, exc: RequestValidationError):
    details = [
        {
            "campo": ".".join(str(part) for part in error["loc"][1:]),
            "mensaje": error["msg"],
        }
        for error in exc.errors()
    ]
    return JSONResponse(
        status_code=422,
        content={"error": {"codigo": "VALIDACION", "detalles": details}},
    )


@app.exception_handler(StarletteHTTPException)
async def http_handler(_request: Request, exc: StarletteHTTPException):
    labels = {401: "NO_AUTORIZADO", 403: "PROHIBIDO", 404: "NO_ENCONTRADO", 405: "METODO_NO_PERMITIDO"}
    return JSONResponse(status_code=exc.status_code, content={"error": {"codigo": labels.get(exc.status_code, "HTTP_ERROR"), "mensaje": str(exc.detail)}})

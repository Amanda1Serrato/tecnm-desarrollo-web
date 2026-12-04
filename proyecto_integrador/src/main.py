"""Hito 1: contrato REST para tableros y tareas con almacenamiento en memoria."""

from fastapi import FastAPI, HTTPException, Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, field_validator
from starlette.exceptions import HTTPException as StarletteHTTPException

app = FastAPI(
    title="Tableros y Tareas API",
    version="0.1.0",
    description="API en memoria del Hito 1 para organizar tableros y sus tareas.",
)

# El prototipo es intencionalmente volátil. La base relacional se incorpora en Hito 3.
STORE = {"tableros": {}, "tareas": {}, "next_tablero": 1, "next_tarea": 1}


class TableroCreate(BaseModel):
    nombre: str = Field(min_length=1, max_length=100)

    @field_validator("nombre")
    @classmethod
    def nombre_no_vacio(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("El nombre no puede estar vacío")
        return value


class TareaCreate(BaseModel):
    titulo: str = Field(min_length=1, max_length=120)
    estado: str = "pendiente"
    prioridad: str = "media"

    @field_validator("titulo")
    @classmethod
    def titulo_no_vacio(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("El título no puede estar vacío")
        return value

    @field_validator("estado")
    @classmethod
    def estado_permitido(cls, value: str) -> str:
        if value not in {"pendiente", "en_progreso", "hecha"}:
            raise ValueError("El estado no está permitido")
        return value

    @field_validator("prioridad")
    @classmethod
    def prioridad_permitida(cls, value: str) -> str:
        if value not in {"baja", "media", "alta"}:
            raise ValueError("La prioridad no está permitida")
        return value


@app.exception_handler(RequestValidationError)
async def validation_error_handler(_request: Request, exc: RequestValidationError):
    details = [
        {"campo": ".".join(str(part) for part in error["loc"][1:]), "mensaje": error["msg"]}
        for error in exc.errors()
    ]
    return JSONResponse(
        status_code=422,
        content={"error": {"codigo": "VALIDACION", "mensaje": "Datos inválidos", "detalles": details}},
    )


@app.exception_handler(StarletteHTTPException)
async def http_error_handler(_request: Request, exc: StarletteHTTPException):
    codes = {404: "NO_ENCONTRADO", 405: "METODO_NO_PERMITIDO"}
    return JSONResponse(
        status_code=exc.status_code,
        headers=exc.headers,
        content={"error": {"codigo": codes.get(exc.status_code, "ERROR_HTTP"), "mensaje": str(exc.detail)}},
    )


@app.get("/health", tags=["salud"])
def health():
    return {"status": "ok"}


@app.get("/api/tableros")
def list_boards():
    return {"tableros": list(STORE["tableros"].values())}


@app.post("/api/tableros", status_code=201)
def create_board(data: TableroCreate):
    board_id = STORE["next_tablero"]
    STORE["next_tablero"] += 1
    board = {"id": board_id, "nombre": data.nombre, "usuario_id": 1, "total_tareas": 0}
    STORE["tableros"][board_id] = board
    return board


@app.get("/api/tableros/{tablero_id}/tareas")
def list_tasks(tablero_id: int):
    if tablero_id not in STORE["tableros"]:
        raise HTTPException(status_code=404, detail="El tablero no existe")
    return {"tareas": [task for task in STORE["tareas"].values() if task["tablero_id"] == tablero_id]}


@app.post("/api/tableros/{tablero_id}/tareas", status_code=201)
def create_task(tablero_id: int, data: TareaCreate):
    board = STORE["tableros"].get(tablero_id)
    if board is None:
        raise HTTPException(status_code=404, detail="El tablero no existe")
    task_id = STORE["next_tarea"]
    STORE["next_tarea"] += 1
    task = {
        "id": task_id,
        "tablero_id": tablero_id,
        "titulo": data.titulo,
        "estado": data.estado,
        "prioridad": data.prioridad,
    }
    STORE["tareas"][task_id] = task
    board["total_tareas"] += 1
    return task


@app.get("/api/tareas/{tarea_id}")
def get_task(tarea_id: int):
    task = STORE["tareas"].get(tarea_id)
    if task is None:
        raise HTTPException(status_code=404, detail="La tarea no existe")
    return task


@app.delete("/api/tareas/{tarea_id}", status_code=204)
def delete_task(tarea_id: int):
    task = STORE["tareas"].pop(tarea_id, None)
    if task is None:
        raise HTTPException(status_code=404, detail="La tarea no existe")
    STORE["tableros"][task["tablero_id"]]["total_tareas"] -= 1
    return Response(status_code=204)

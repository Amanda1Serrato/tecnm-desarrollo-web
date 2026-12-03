from fastapi import APIRouter, Query

from ..almacen.memoria import USUARIO_DEMO, almacen
from ..schemas.comunes import EstadoTarea
from ..schemas.tablero import TableroCrear, TableroOut
from ..schemas.tarea import TareaCrear, TareaOut

router = APIRouter(prefix="/api/tableros", tags=["Tableros"])


@router.get("", response_model=list[TableroOut], summary="Lista los tableros del usuario")
def listar_tableros() -> list[TableroOut]:
    """Devuelve solo los tableros del usuario actual.

    En el Hito 1 se usa un usuario fijo; desde el Hito 2 se usa el token JWT.
    """
    return almacen.listar_tableros(USUARIO_DEMO["id"])


@router.post("", response_model=TableroOut, status_code=201, summary="Crea un tablero")
def crear_tablero(datos: TableroCrear) -> TableroOut:
    return almacen.crear_tablero(USUARIO_DEMO["id"], datos)


@router.get(
    "/{tablero_id}/tareas",
    response_model=list[TareaOut],
    summary="Lista las tareas de un tablero",
)
def listar_tareas(
    tablero_id: int,
    estado: EstadoTarea | None = Query(
        default=None, description="Filtro opcional: pendiente | en_progreso | hecha"
    ),
) -> list[TareaOut]:
    """Lista las tareas de un tablero, con filtro opcional por estado."""
    almacen.obtener_tablero(tablero_id)
    return almacen.listar_tareas(tablero_id, estado)


@router.post(
    "/{tablero_id}/tareas",
    response_model=TareaOut,
    status_code=201,
    summary="Crea una tarea dentro de un tablero",
)
def crear_tarea(tablero_id: int, datos: TareaCrear) -> TareaOut:
    return almacen.crear_tarea(tablero_id, datos)

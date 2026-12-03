from fastapi import APIRouter

from ..almacen.memoria import almacen
from ..schemas.tarea import TareaOut

router = APIRouter(prefix="/api/tareas", tags=["Tareas"])


@router.get("/{tarea_id}", response_model=TareaOut, summary="Consulta una tarea")
def obtener_tarea(tarea_id: int) -> TareaOut:
    return almacen.obtener_tarea(tarea_id)


@router.delete("/{tarea_id}", status_code=204, summary="Elimina una tarea")
def eliminar_tarea(tarea_id: int) -> None:
    almacen.eliminar_tarea(tarea_id)

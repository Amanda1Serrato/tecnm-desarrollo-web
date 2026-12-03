from ..schemas.comunes import EstadoTarea
from ..schemas.tarea import TareaCrear, TareaOut


class TareaRepositorio:
    """Acceso a datos de tareas (almacén en memoria en el Hito 2)."""

    def __init__(self) -> None:
        self.reiniciar()

    def reiniciar(self) -> None:
        self._datos: dict[int, TareaOut] = {}
        self._siguiente = 1

    def crear(self, tablero_id: int, datos: TareaCrear) -> TareaOut:
        tarea = TareaOut(
            id=self._siguiente,
            tablero_id=tablero_id,
            titulo=datos.titulo,
            estado=datos.estado,
            prioridad=datos.prioridad,
            fecha_limite=datos.fecha_limite,
        )
        self._datos[tarea.id] = tarea
        self._siguiente += 1
        return tarea

    def listar_por_tablero(
        self, tablero_id: int, estado: EstadoTarea | None = None
    ) -> list[TareaOut]:
        tareas = [t for t in self._datos.values() if t.tablero_id == tablero_id]
        if estado is not None:
            tareas = [t for t in tareas if t.estado == estado]
        return tareas

    def obtener_por_id(self, tarea_id: int) -> TareaOut | None:
        return self._datos.get(tarea_id)

    def eliminar(self, tarea_id: int) -> None:
        self._datos.pop(tarea_id, None)

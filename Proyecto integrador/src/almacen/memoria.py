"""Almacén en memoria (mock) del Hito 1.

Guarda tableros y tareas en diccionarios de Python. En el Hito 3 este
capa se reemplaza por los repositorios con SQLAlchemy y SQLite.
"""
from ..core.errores import ErrorNegocio
from ..schemas.comunes import EstadoTarea
from ..schemas.tablero import TableroCrear, TableroOut
from ..schemas.tarea import TareaCrear, TareaOut

# Usuario fijo del Hito 1 (la autenticación real llega en el Hito 2).
USUARIO_DEMO = {"id": 1, "usuario": "demo", "rol": "user"}


class Memoria:
    """Repositorio simulado de tableros y tareas."""

    def __init__(self) -> None:
        self.reiniciar()

    def reiniciar(self) -> None:
        """Vacía todo el almacén (útil entre pruebas)."""
        self._tableros: dict[int, TableroOut] = {}
        self._tareas: dict[int, TareaOut] = {}
        self._siguiente_tablero = 1
        self._siguiente_tarea = 1

    # ---------------------------------------------------------------- tableros
    def crear_tablero(self, usuario_id: int, datos: TableroCrear) -> TableroOut:
        tablero = TableroOut(
            id=self._siguiente_tablero,
            nombre=datos.nombre,
            descripcion=datos.descripcion,
            usuario_id=usuario_id,
        )
        self._tableros[tablero.id] = tablero
        self._siguiente_tablero += 1
        return tablero

    def listar_tableros(self, usuario_id: int) -> list[TableroOut]:
        return [t for t in self._tableros.values() if t.usuario_id == usuario_id]

    def obtener_tablero(self, tablero_id: int) -> TableroOut:
        tablero = self._tableros.get(tablero_id)
        if tablero is None:
            raise ErrorNegocio("Tablero no encontrado", 404)
        return tablero

    # ------------------------------------------------------------------ tareas
    def crear_tarea(self, tablero_id: int, datos: TareaCrear) -> TareaOut:
        self.obtener_tablero(tablero_id)  # valida existencia -> 404
        tarea = TareaOut(
            id=self._siguiente_tarea,
            tablero_id=tablero_id,
            titulo=datos.titulo,
            estado=datos.estado,
            prioridad=datos.prioridad,
            fecha_limite=datos.fecha_limite,
        )
        self._tareas[tarea.id] = tarea
        self._siguiente_tarea += 1
        return tarea

    def listar_tareas(
        self, tablero_id: int, estado: EstadoTarea | None = None
    ) -> list[TareaOut]:
        tareas = [t for t in self._tareas.values() if t.tablero_id == tablero_id]
        if estado is not None:
            tareas = [t for t in tareas if t.estado == estado]
        return tareas

    def obtener_tarea(self, tarea_id: int) -> TareaOut:
        tarea = self._tareas.get(tarea_id)
        if tarea is None:
            raise ErrorNegocio("Tarea no encontrada", 404)
        return tarea

    def eliminar_tarea(self, tarea_id: int) -> None:
        self.obtener_tarea(tarea_id)
        del self._tareas[tarea_id]


# Instancia única usada por los routers (mock del Hito 1).
almacen = Memoria()

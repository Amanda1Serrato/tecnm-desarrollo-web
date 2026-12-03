from ..schemas.tablero import TableroCrear, TableroOut


class TableroRepositorio:
    """Acceso a datos de tableros (almacén en memoria en el Hito 2)."""

    def __init__(self) -> None:
        self.reiniciar()

    def reiniciar(self) -> None:
        self._datos: dict[int, TableroOut] = {}
        self._siguiente = 1

    def crear(self, usuario_id: int, datos: TableroCrear) -> TableroOut:
        tablero = TableroOut(
            id=self._siguiente,
            nombre=datos.nombre,
            descripcion=datos.descripcion,
            usuario_id=usuario_id,
        )
        self._datos[tablero.id] = tablero
        self._siguiente += 1
        return tablero

    def listar_todos(self) -> list[TableroOut]:
        return list(self._datos.values())

    def listar_por_usuario(self, usuario_id: int) -> list[TableroOut]:
        return [t for t in self._datos.values() if t.usuario_id == usuario_id]

    def obtener_por_id(self, tablero_id: int) -> TableroOut | None:
        return self._datos.get(tablero_id)

"""Reglas de negocio de tableros: visibilidad por dueño y rol admin."""
from ..core.errores import ErrorNegocio
from ..repositories.tablero_repo import TableroRepositorio
from ..schemas.tablero import TableroCrear, TableroOut
from ..schemas.usuario import UsuarioOut


class TableroServicio:
    def __init__(self, repo: TableroRepositorio) -> None:
        self.repo = repo

    def listar(self, usuario: UsuarioOut) -> list[TableroOut]:
        """El usuario ve los suyos; un admin ve todos."""
        if usuario.rol == "admin":
            return self.repo.listar_todos()
        return self.repo.listar_por_usuario(usuario.id)

    def crear(self, usuario: UsuarioOut, datos: TableroCrear) -> TableroOut:
        return self.repo.crear(usuario.id, datos)

    def obtener_visible(self, tablero_id: int, usuario: UsuarioOut) -> TableroOut:
        """Devuelve el tablero si el usuario es dueño o admin; si no, 404 (no se revela su existencia)."""
        tablero = self.repo.obtener_por_id(tablero_id)
        if tablero is None or (
            tablero.usuario_id != usuario.id and usuario.rol != "admin"
        ):
            raise ErrorNegocio("Tablero no encontrado", 404)
        return tablero

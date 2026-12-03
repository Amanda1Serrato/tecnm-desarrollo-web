from .tablero_repo import TableroRepositorio
from .tarea_repo import TareaRepositorio
from .usuario_repo import UsuarioInterno, UsuarioRepositorio

# Instancias únicas (en el Hito 3 se crearán por petición con la sesión de BD).
usuario_repositorio = UsuarioRepositorio()
tablero_repositorio = TableroRepositorio()
tarea_repositorio = TareaRepositorio()


def reiniciar_repositorios() -> None:
    """Vacía todos los almacenes (se usa entre pruebas)."""
    usuario_repositorio.reiniciar()
    tablero_repositorio.reiniciar()
    tarea_repositorio.reiniciar()


__all__ = [
    "UsuarioInterno",
    "UsuarioRepositorio",
    "TableroRepositorio",
    "TareaRepositorio",
    "usuario_repositorio",
    "tablero_repositorio",
    "tarea_repositorio",
    "reiniciar_repositorios",
]

from src.core.security import create_token, hash_password, verify_password
from src.models.entities import Tablero, Tarea, Usuario
from src.repositories.memory import RepositorioEnMemoria
from src.schemas.auth import RegistroIn
from src.schemas.boards import TableroCreate
from src.schemas.tasks import TareaCreate


class DuplicateUser(Exception):
    pass


class InvalidCredentials(Exception):
    pass


class MissingResource(Exception):
    pass


class Forbidden(Exception):
    pass


class ProjectService:
    def __init__(self, repo: RepositorioEnMemoria):
        self.repo = repo

    def register(self, data: RegistroIn) -> Usuario:
        if self.repo.usuario_por_nombre(data.usuario):
            raise DuplicateUser
        return self.repo.crear_usuario(data.usuario, hash_password(data.password))

    def login(self, username: str, password: str) -> str:
        user = self.repo.usuario_por_nombre(username)
        if user is None or not verify_password(password, user.password_hash):
            raise InvalidCredentials
        return create_token(user.id, user.rol)

    def list_boards(self, actor: Usuario) -> list[Tablero]:
        return self.repo.listar_tableros(actor)

    def create_board(self, data: TableroCreate, actor: Usuario) -> Tablero:
        return self.repo.crear_tablero(data.nombre, actor.id)

    def list_tasks(self, board_id: int, actor: Usuario) -> list[Tarea]:
        self._board(board_id, actor)
        return self.repo.listar_tareas(board_id)

    def create_task(self, board_id: int, data: TareaCreate, actor: Usuario) -> Tarea:
        board = self._board(board_id, actor)
        return self.repo.crear_tarea(board, data.titulo, data.estado, data.prioridad)

    def get_task(self, task_id: int, actor: Usuario) -> Tarea:
        task = self.repo.tarea_por_id(task_id)
        if task is None:
            raise MissingResource
        self._authorize(self.repo.tablero_por_id(task.tablero_id), actor)
        return task

    def delete_task(self, task_id: int, actor: Usuario) -> None:
        task = self.repo.tarea_por_id(task_id)
        if task is None:
            raise MissingResource
        self._authorize(self.repo.tablero_por_id(task.tablero_id), actor)
        self.repo.eliminar_tarea(task)

    def _board(self, board_id: int, actor: Usuario) -> Tablero:
        board = self.repo.tablero_por_id(board_id)
        if board is None:
            raise MissingResource
        self._authorize(board, actor)
        return board

    @staticmethod
    def _authorize(board: Tablero, actor: Usuario) -> None:
        if actor.rol != "admin" and board.usuario_id != actor.id:
            raise Forbidden

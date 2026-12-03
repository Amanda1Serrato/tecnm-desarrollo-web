from src.models.entities import Tablero, Tarea, Usuario


class RepositorioEnMemoria:
    """Implementación volátil, aislada de HTTP y sustituible en pruebas."""

    def __init__(self):
        self.reset()

    def reset(self):
        self.usuarios: dict[int, Usuario] = {}
        self.tableros: dict[int, Tablero] = {}
        self.tareas: dict[int, Tarea] = {}
        self._next_usuario = self._next_tablero = self._next_tarea = 1

    def usuario_por_nombre(self, username: str):
        return next((u for u in self.usuarios.values() if u.usuario == username), None)

    def usuario_por_id(self, user_id: int):
        return self.usuarios.get(user_id)

    def crear_usuario(self, username: str, password_hash: str, role: str = "user"):
        user = Usuario(self._next_usuario, username, password_hash, role)
        self.usuarios[user.id] = user
        self._next_usuario += 1
        return user

    def crear_tablero(self, nombre: str, usuario_id: int):
        board = Tablero(self._next_tablero, nombre, usuario_id)
        self.tableros[board.id] = board
        self._next_tablero += 1
        return board

    def tablero_por_id(self, board_id: int):
        return self.tableros.get(board_id)

    def listar_tableros(self, actor: Usuario):
        return [
            board for board in self.tableros.values()
            if actor.rol == "admin" or board.usuario_id == actor.id
        ]

    def crear_tarea(self, board: Tablero, title: str, state: str, priority: str):
        task = Tarea(self._next_tarea, board.id, title, state, priority)
        self.tareas[task.id] = task
        self._next_tarea += 1
        board.total_tareas += 1
        return task

    def listar_tareas(self, board_id: int):
        return [task for task in self.tareas.values() if task.tablero_id == board_id]

    def tarea_por_id(self, task_id: int):
        return self.tareas.get(task_id)

    def eliminar_tarea(self, task: Tarea):
        del self.tareas[task.id]
        self.tableros[task.tablero_id].total_tareas -= 1


repository = RepositorioEnMemoria()

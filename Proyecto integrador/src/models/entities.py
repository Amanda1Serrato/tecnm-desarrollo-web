from dataclasses import dataclass


@dataclass
class Usuario:
    id: int
    usuario: str
    password_hash: str
    rol: str = "user"


@dataclass
class Tablero:
    id: int
    nombre: str
    usuario_id: int
    total_tareas: int = 0


@dataclass
class Tarea:
    id: int
    tablero_id: int
    titulo: str
    estado: str
    prioridad: str

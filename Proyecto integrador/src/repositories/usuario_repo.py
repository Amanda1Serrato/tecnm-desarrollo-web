from dataclasses import dataclass


@dataclass
class UsuarioInterno:
    """Registro interno del usuario; incluye el hash, que nunca sale de esta capa."""

    id: int
    usuario: str
    password_hash: str
    rol: str


class UsuarioRepositorio:
    """Acceso a datos de usuarios (almacén en memoria en el Hito 2)."""

    def __init__(self) -> None:
        self.reiniciar()

    def reiniciar(self) -> None:
        self._datos: dict[int, UsuarioInterno] = {}
        self._siguiente = 1

    def crear(self, usuario: str, password_hash: str, rol: str = "user") -> UsuarioInterno:
        registro = UsuarioInterno(
            id=self._siguiente,
            usuario=usuario,
            password_hash=password_hash,
            rol=rol,
        )
        self._datos[registro.id] = registro
        self._siguiente += 1
        return registro

    def obtener_por_id(self, usuario_id: int) -> UsuarioInterno | None:
        return self._datos.get(usuario_id)

    def obtener_por_nombre(self, usuario: str) -> UsuarioInterno | None:
        for registro in self._datos.values():
            if registro.usuario == usuario:
                return registro
        return None

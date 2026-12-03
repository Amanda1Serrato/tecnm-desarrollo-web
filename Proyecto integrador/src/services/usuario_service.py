"""Reglas de negocio de usuarios: registro, login y consulta."""
from ..core.errores import ErrorNegocio
from ..core.security import crear_token, hash_password, verify_password
from ..repositories.usuario_repo import UsuarioInterno, UsuarioRepositorio
from ..schemas.usuario import LoginEntrada, TokenOut, UsuarioCrear, UsuarioOut


def a_salida(registro: UsuarioInterno) -> UsuarioOut:
    """Convierte el registro interno al DTO público (sin el hash)."""
    return UsuarioOut(id=registro.id, usuario=registro.usuario, rol=registro.rol)


class UsuarioServicio:
    def __init__(self, repo: UsuarioRepositorio) -> None:
        self.repo = repo

    def registrar(self, datos: UsuarioCrear) -> UsuarioOut:
        if self.repo.obtener_por_nombre(datos.usuario) is not None:
            raise ErrorNegocio("El usuario ya existe", 409)
        creado = self.repo.crear(
            usuario=datos.usuario,
            password_hash=hash_password(datos.password),
            rol="user",
        )
        return a_salida(creado)

    def autenticar(self, datos: LoginEntrada) -> TokenOut:
        registro = self.repo.obtener_por_nombre(datos.usuario)
        if registro is None or not verify_password(datos.password, registro.password_hash):
            # Mismo mensaje para usuario inexistente y contraseña incorrecta.
            raise ErrorNegocio("Usuario o contraseña incorrectos", 401)
        return TokenOut(access_token=crear_token(a_salida(registro)))

    def obtener_por_id(self, usuario_id: int) -> UsuarioOut | None:
        registro = self.repo.obtener_por_id(usuario_id)
        return a_salida(registro) if registro else None

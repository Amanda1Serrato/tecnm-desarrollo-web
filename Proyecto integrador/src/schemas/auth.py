from pydantic import BaseModel, ConfigDict, Field, field_validator


class RegistroIn(BaseModel):
    usuario: str = Field(min_length=3, max_length=30)
    password: str = Field(min_length=10, max_length=72)

    @field_validator("usuario")
    @classmethod
    def normalize(cls, value: str) -> str:
        result = value.strip().lower()
        if not 3 <= len(result) <= 30:
            raise ValueError("El usuario debe tener entre 3 y 30 caracteres")
        return result


class LoginIn(BaseModel):
    usuario: str
    password: str

    @field_validator("usuario")
    @classmethod
    def normalize(cls, value: str) -> str:
        return value.strip().lower()


class UsuarioOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    usuario: str
    rol: str


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int = 3600

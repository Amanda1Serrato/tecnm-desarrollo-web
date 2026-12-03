from pydantic import BaseModel, ConfigDict, Field, field_validator


class TableroCreate(BaseModel):
    nombre: str = Field(min_length=1, max_length=100)

    @field_validator("nombre")
    @classmethod
    def strip_name(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("El nombre no puede estar vacío")
        return value


class TableroOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    nombre: str
    usuario_id: int
    total_tareas: int


class TableroList(BaseModel):
    tableros: list[TableroOut]

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator


class TareaCreate(BaseModel):
    titulo: str = Field(min_length=1, max_length=120)
    estado: Literal["pendiente", "en_progreso", "hecha"] = "pendiente"
    prioridad: Literal["baja", "media", "alta"] = "media"

    @field_validator("titulo")
    @classmethod
    def strip_title(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("El título no puede estar vacío")
        return value


class TareaOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    tablero_id: int
    titulo: str
    estado: str
    prioridad: str


class TareaList(BaseModel):
    tareas: list[TareaOut]

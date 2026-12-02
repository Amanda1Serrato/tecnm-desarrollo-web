# Bitácora de Requerimientos y Auditoría IA — Sesión 30
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Hito 3: API Persistente con ORM, Migraciones y Blindaje OWASP  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Amanda Ideth Serrato Carmona]  
**Matrícula:** [23531056]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Integración de capa de datos persistente y seguridad  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La principal dificultad que encontré fue conectar correctamente la API con la base de datos y asegurar que la información se guardara sin errores. También tuve complicaciones al validar los datos que recibía mediante las peticiones HTTP, porque era necesario evitar información incorrecta o maliciosa. Comprendí que no basta con que la API funcione, también debe proteger los datos y mantener la información segura.

---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** |FastAPI 0.110+ con Python 3.10+ y conexión a una base de datos persistente. |
| **Rol (R)** | Arquitecto de software especializado en APIs RESTful, bases de datos y seguridad web. |
| **Especificación (E)** | Desarrollar una API que permita almacenar, consultar y modificar información de forma segura, utilizando transacciones y validaciones.|
| **Output (O)** |Código modular, modelos Pydantic, conexión a base de datos, manejo de errores y respuestas HTTP correctas.|

### 2.2 Prompt Estructurado
```text
[Actúa como un arquitecto de software especializado en FastAPI,
Python y seguridad web.
Necesito desarrollar una API RESTful que utilice una base de
datos persistente para almacenar y administrar información.
El código debe estar organizado por módulos, utilizar modelos
Pydantic para validar los datos y aplicar consultas seguras
para evitar ataques de SQL Injection.
Implementa transacciones para proteger la información,
utilizando commit y rollback cuando sea necesario.
También debes manejar correctamente los errores y devolver
códigos HTTP semánticos como 200, 201, 400, 404, 422 y 500
cuando corresponda.
Evita exponer información interna de la base de datos y
asegura que las respuestas tengan formato JSON.
Entrega el código completo, organizado y listo para ejecutarse
en FastAPI.]
```

---

## 3. Código Devuelto por el Modelo
```python
%%writefile app.py
from typing import Optional

from fastapi import Depends, FastAPI, Query, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import Column, Integer, String, create_engine, select
from sqlalchemy.orm import Session, declarative_base, sessionmaker

DATABASE_URL = "sqlite:///./biblioteca.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
Base = declarative_base()


class LibroModel(Base):
    __tablename__ = "libros"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String(255), nullable=False, index=True)
    anio = Column(Integer, nullable=False)


Base.metadata.create_all(bind=engine)

app = FastAPI(title="API Persistente de Libros · Hito 3")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://app.ejemplo.com"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class LibroCreate(BaseModel):
    titulo: str = Field(..., min_length=1)
    anio: int = Field(...)


class LibroOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    titulo: str
    anio: int


class LibrosListOut(BaseModel):
    libros: list[LibroOut]


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/health", status_code=status.HTTP_200_OK)
def healthcheck() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/libros", response_model=LibroOut, status_code=status.HTTP_201_CREATED)
def crear_libro(payload: LibroCreate, db: Session = Depends(get_db)) -> LibroModel:
    libro = LibroModel(titulo=payload.titulo, anio=payload.anio)
    db.add(libro)
    db.commit()
    db.refresh(libro)
    return libro


@app.get("/api/libros", response_model=LibrosListOut, status_code=status.HTTP_200_OK)
def listar_libros(db: Session = Depends(get_db)) -> dict[str, list[LibroModel]]:
    stmt = select(LibroModel).order_by(LibroModel.id.asc())
    libros = list(db.scalars(stmt).all())
    return {"libros": libros}


@app.get("/api/libros/buscar", response_model=LibrosListOut, status_code=status.HTTP_200_OK)
def buscar_libros(
    titulo: Optional[str] = Query(default=None),
    db: Session = Depends(get_db),
) -> dict[str, list[LibroModel]]:
    if not titulo:
        return {"libros": []}

    # Búsqueda parametrizada: SQLAlchemy enlaza el valor como parámetro, nunca concatena SQL
    patron = f"%{titulo}%"
    stmt = (
        select(LibroModel)
        .where(LibroModel.titulo.ilike(patron))
        .order_by(LibroModel.id.asc())
    )
    libros = list(db.scalars(stmt).all())
    return {"libros": libros}

==============================================================================
VERIFICACIÓN DEL RESULTADO · 5 casos · app.py
==============================================================================
✅ 01. Crear un libro persistente
✅ 02. Listar los libros persistidos
✅ 03. La búsqueda resiste inyección
✅ 04. CORS autoriza el origen permitido
✅ 05. El healthcheck responde
------------------------------------------------------------------------------
RESULTADO: 5/5 casos correctos. ¡Resultado logrado!

✅ Hay persistencia real
✅ CORS está configurado
------------------------------------------------------------------------------
RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!
```

---

## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Batería de pruebas de penetración y estrés de datos

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> La IA no contempló completamente el manejo de errores cuando ocurría un problema al guardar información en la base de datos, lo que podía provocar un error HTTP 500. Lo corregí agregando validaciones, manejo de excepciones y transacciones con commit y rollback para evitar que se guardaran datos incompletos. También reforcé la seguridad utilizando consultas parametrizadas para prevenir ataques de SQL Injection.

---
**Firma digital:** [Amanda1Serrato]

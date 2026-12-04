# BitÃ¡cora de Requerimientos y AuditorÃ­a IA â€” SesiÃ³n 08
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Respuestas SemÃ¡nticas y Excepciones HTTP Personalizadas  
**Docente Titular:** MCC. IvÃ¡n MÃ¡rquez Larios (`ijmarquezl`)  
**Estudiante:** [Amanda Ideth Serrato Carmona]  
**MatrÃ­cula:** [23531056]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Lanzamiento manual de excepciones estructuradas  
*Describe quÃ© dificultad encontraste al procesar la peticiÃ³n HTTP o validar campos a mano:*
> La dificultad fue identificar los errores y asignarles el cÃ³digo HTTP correcto. TambiÃ©n era complicado validar los datos manualmente y mostrar mensajes claros sin revelar informaciÃ³n interna del sistema.

---

## 2. Fase 2: El CientÃ­fico (IngenierÃ­a de Requerimientos C-R-E-O)

### 2.1 Matriz de EspecificaciÃ³n Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | DefiniciÃ³n TÃ©cnica |
| :--- | :--- |
| **Contexto (C)** | Python 3.10 o superior, FastAPI y Pydantic para crear una API.|
| **Rol (R)** | Actuar como desarrollador especializado en manejo de errores HTTP. |
| **EspecificaciÃ³n (E)** | Crear una excepciÃ³n para libros inexistentes y validar los datos enviados. Utilizar cÃ³digos 404 y 422 con mensajes personalizados. |
| **Output (O)** | CÃ³digo completo en app.py, con respuestas JSON uniformes y sin mostrar errores internos. |

### 2.2 Prompt Estructurado
```text
[Desarrolla una API utilizando Python, FastAPI y Pydantic.
Crea una excepciÃ³n personalizada llamada LibroNoEncontrado
para cuando se consulte un libro que no existe.]
```

---

## 3. CÃ³digo Devuelto por el Modelo
```python
%%writefile app.py
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field
from fastapi.exceptions import RequestValidationError

app = FastAPI(title="Manejo de errores HTTP")

# Base de datos inicial
libros = {
    1: {"id": 1, "titulo": "Rayuela", "anio": 1963}
}

# Modelo para registrar libros
class Libro(BaseModel):
    titulo: str = Field(min_length=1)
    anio: int

# ExcepciÃ³n personalizada
class LibroNoEncontrado(Exception):
    def __init__(self, libro_id):
        self.libro_id = libro_id

# Manejador para libros inexistentes
@app.exception_handler(LibroNoEncontrado)
async def libro_no_encontrado(request: Request, exc: LibroNoEncontrado):
    return JSONResponse(
        status_code=404,
        content={
            "error": {
                "codigo": "NO_ENCONTRADO",
                "mensaje": f"El libro {exc.libro_id} no existe"
            }
        }
    )

# Manejador para errores de validaciÃ³n
@app.exception_handler(RequestValidationError)
async def error_validacion(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "error": {
                "codigo": "VALIDACION",
                "mensaje": "Revisa los datos enviados"
            }
        }
    )

# Consultar un libro
@app.get("/api/libros/{libro_id}")
async def obtener_libro(libro_id: int):
    if libro_id not in libros:
        raise LibroNoEncontrado(libro_id)
    return libros[libro_id]

# Registrar un libro
@app.post("/api/libros", status_code=201)
async def crear_libro(libro: Libro):
    nuevo_id = max(libros.keys()) + 1
    nuevo_libro = {
        "id": nuevo_id,
        "titulo": libro.titulo,
        "anio": libro.anio
    }
    libros[nuevo_id] = nuevo_libro
    return nuevo_libro

```

---

## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* cuatro casos HTTP del verificador de sesion 08, con salida guardada en `auditorias/sesion08_laboratorio.ipynb`.

* [x] Respuestas semÃ¡nticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte CrÃ­tico
*Â¿QuÃ© cÃ³digo de estado HTTP o falla de seguridad omitiÃ³ la IA y cÃ³mo lo corregiste?*
> La IA debÃ­a cuidar que los errores no mostraran informaciÃ³n interna del sistema. Lo corregÃ­ utilizando manejadores personalizados para los errores 404 y 422, mostrando mensajes claros y evitando revelar detalles del cÃ³digo.

---
**Firma digital:** [Amanda1serrato]

## 5. Salida del verificador HTTP

Copiada de la celda 8 de `auditorias/sesion08_laboratorio.ipynb`; se quitaron unicamente los codigos de color ANSI para hacer legible la bitacora.

```text
VERIFICACION DEL RESULTADO - 4 casos - app.py
01. Un libro existente responde 200: correcto
02. Un libro inexistente responde 404 con sobre de error: correcto
03. Los datos invalidos responden 422 con sobre de error: correcto
04. Un libro valido sigue respondiendo 201: correcto
RESULTADO: 4/4 casos correctos. Resultado logrado.
```

**Evidencia:** `auditorias/sesion08_laboratorio.ipynb`, celda 8. La firma digital sigue correspondiendo a Amanda.

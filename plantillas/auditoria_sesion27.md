# Bitácora de Requerimientos y Auditoría IA — Sesión 27
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Blindaje OWASP: Prevención Total de SQL Injection (SQLi)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Amanda Ideth Serrato Carmona]  
**Matrícula:** [23531056]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Demostración de vulnerabilidad SQLi en consulta cruda  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La dificultad que encontré fue comprender cómo una consulta SQL podía ser modificada mediante los datos que ingresa un usuario. Al principio parecía sencillo realizar una búsqueda por título, pero al probar un texto con un apóstrofo y condiciones SQL me di cuenta de que una consulta construida directamente con cadenas podía mostrar información que no correspondía. Por eso fue necesario buscar una forma más segura de procesar los datos sin modificar la estructura de la consulta.

---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** |Python 3.10+, FastAPI y SQLite, trabajando desde Google Colab.|
| **Rol (R)** | Arquitecto de software especializado en desarrollo de APIs RESTful y seguridad web.|
| **Especificación (E)** |Implementar una búsqueda de libros por coincidencia de título mediante consultas parametrizadas. Registrar los libros "Cien años de soledad" y "Rayuela". Crear las rutas GET /api/libros/buscar y GET /api/libros/{id}. Evitar la concatenación de cadenas SQL para prevenir ataques de inyección. |
| **Output (O)** | Archivo app.py funcional, con conexión a SQLite, consultas parametrizadas, respuestas JSON y códigos HTTP adecuados.|

### 2.2 Prompt Estructurado
```text
[Actúa como un desarrollador backend especializado en Python, FastAPI, SQLite y seguridad de aplicaciones web.
Necesito implementar una API REST que permita realizar búsquedas de libros de forma segura y prevenir ataques de SQL Injection.
La implementación debe cumplir con los siguientes requisitos:
Utilizar Python, FastAPI y SQLite.
Crear una tabla de libros con los campos id y titulo.
Registrar dos libros de prueba: "Cien años de soledad" con id 1 y "Rayuela" con id 2.
Crear la ruta GET /api/libros/buscar?titulo=... para buscar libros por coincidencia en el título.
Utilizar consultas SQL parametrizadas con el marcador ?, evitando concatenar directamente los datos ingresados por el usuario.
Comprobar que el payload ' OR '1'='1 no devuelva todos los registros de la base de datos.
Mantener funcionando la ruta GET /api/libros/{id} para consultar un libro por su identificador.
Devolver respuestas en formato JSON y utilizar códigos HTTP adecuados.
Organizar el código en el archivo app.py y asegurar que sea compatible con el verificador HTTP de la actividad.
Entrega el código completo y funcional, explica cómo las consultas parametrizadas previenen SQL Injection y asegúrate de cumplir todos los criterios de aceptación.]
```

---

## 3. Código Devuelto por el Modelo
```python
%%writefile app.py
import sqlite3
from pathlib import Path

from fastapi import FastAPI, HTTPException, Query

app = FastAPI(
    title="Biblioteca API - Búsqueda Segura",
    version="1.0.0"
)

# Base de datos SQLite
DB_PATH = Path(__file__).with_name("biblioteca.db")


def conectar():
    conexion = sqlite3.connect(DB_PATH)
    conexion.row_factory = sqlite3.Row
    return conexion


# Crear la tabla y registrar los libros de prueba
def inicializar_db():
    with conectar() as conexion:
        conexion.execute("""
            CREATE TABLE IF NOT EXISTS libros (
                id INTEGER PRIMARY KEY,
                titulo TEXT NOT NULL
            )
        """)

        conexion.execute("""
            INSERT OR IGNORE INTO libros (id, titulo)
            VALUES (1, 'Cien años de soledad')
        """)

        conexion.execute("""
            INSERT OR IGNORE INTO libros (id, titulo)
            VALUES (2, 'Rayuela')
        """)


# Inicializar la base de datos
inicializar_db()


# Buscar libros de forma segura
@app.get("/api/libros/buscar")
def buscar_libros(titulo: str = Query(..., min_length=1)):
    with conectar() as conexion:

        # Consulta parametrizada para prevenir SQL Injection
        cursor = conexion.execute(
            """
            SELECT id, titulo
            FROM libros
            WHERE titulo LIKE ?
            ORDER BY id
            """,
            (f"%{titulo}%",)
        )

        libros = [
            {
                "id": libro["id"],
                "titulo": libro["titulo"]
            }
            for libro in cursor.fetchall()
        ]

    return {"libros": libros}


# Consultar un libro por su identificador
@app.get("/api/libros/{id}")
def obtener_libro(id: int):
    with conectar() as conexion:
        cursor = conexion.execute(
            "SELECT id, titulo FROM libros WHERE id = ?",
            (id,)
        )

        libro = cursor.fetchone()

    if libro is None:
        raise HTTPException(
            status_code=404,
            detail="Libro no encontrado"
        )

    return {
        "id": libro["id"],
        "titulo": libro["titulo"]
    }

==============================================================================

VERIFICACIÓN DEL RESULTADO · 3 casos · app.py

==============================================================================

✅ 01. Una búsqueda normal encuentra un libro
✅ 02. El payload de inyección no devuelve toda la tabla
✅ 03. El acceso por id sigue funcionando

------------------------------------------------------------------------------

RESULTADO: 3/3 casos correctos. ¡Resultado logrado!

✅ La consulta usa parámetros

------------------------------------------------------------------------------

RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!

```

---

## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Auditoría con payloads de inyección SQL destructivos

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> Durante la revisión comprendí que el principal problema de seguridad era permitir que los datos ingresados por el usuario se mezclaran directamente con las instrucciones SQL. Esto podía provocar una vulnerabilidad de SQL Injection. Lo corregí utilizando consultas parametrizadas con el marcador ?, tanto en la búsqueda por título como en la consulta por identificador. También consideré el código HTTP 404 para cuando un libro no existe. De esta manera, la aplicación mantiene sus consultas seguras y responde correctamente a las peticiones.


---
**Firma digital:** [Amanda1Serrato]

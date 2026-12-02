# Bitácora de Requerimientos y Auditoría IA — Sesión 29
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Protección Anti-CSRF y Cookies HttpOnly / SameSite  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Amanda Ideth Serrato Carmona]  
**Matrícula:** [23531056]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Manejador de tokens CSRF en formularios  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> Al procesar las peticiones HTTP y validar el token CSRF a mano en FastAPI, la principal dificultad fue mantener la coherencia entre la cookie de sesión (HttpOnly y SameSite=Lax) y el encabezado X-CSRF-Token a lo largo de todo el flujo (POST /api/login → GET /api/csrf → POST /api/logout), evitando que la validación devolviera códigos como 401 o 422 en lugar de 403 Forbidden cuando el token falta o no coincide, y asegurando que el token no quede expuesto en una cookie legible por JavaScript sino vinculado a la sesión activa.

---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** |Framework, versión y restricciones del entorno.|
| **Rol (R)** | Desarrollador backend y revisor de seguridad web especializado en FastAPI, manejo de cookies y mitigación de ataques CSRF.|
| **Especificación (E)** | Rutas, entradas, salidas, validaciones y códigos HTTP.|
| **Output (O)** | Código Python limpio y autocontenido listo para escribirse en app.py, acompañado de una breve explicación de la validación de cookies y tokens. |

### 2.2 Prompt Estructurado
```text
[Contexto: Desarrolla una aplicación en Python con FastAPI para el laboratorio de Sesión 29 (DAB-2201), ejecutada en Google Colab y validada mediante `probar_http`, usando almacenamiento de sesión en memoria sin base de datos externa.
Rol: Actúa como arquitecto de software senior especialista en APIs RESTful y Seguridad Web.
Especificación:
- Implementa `POST /api/login` que valide `usuario == "ana"` y `password == "secreta"`, devuelva HTTP 200 y emita una cookie `session` con los atributos `HttpOnly` y `SameSite=Lax`.
- Implementa `GET /api/csrf` que devuelva HTTP 200 con `{"csrf_token": "<token>"}` asociado a la sesión actual.
- Implementa `POST /api/logout` que exija el encabezado `X-CSRF-Token`; si falta o no coincide con el token de la sesión, responde HTTP 403; si es válido, cierra la sesión, limpia la cookie y responde HTTP 204 sin cuerpo.
Salida: Entrega únicamente el código completo y limpio para `app.py`, con esquemas Pydantic y comparación segura del token.]
```

---

## 3. Código Devuelto por el Modelo
```python
# Código devuelto por el LLM
%%writefile app.py
import secrets
from typing import Optional

from fastapi import Cookie, FastAPI, Header, HTTPException, Response, status
from pydantic import BaseModel

app = FastAPI(title="Protección Anti-CSRF y Cookies HttpOnly / SameSite")

DEMO_USER = "ana"
DEMO_PASSWORD = "secreta"

# Almacén en memoria para sesiones y tokens CSRF vinculados a cada sesión
SESSIONS: dict[str, dict[str, Optional[str]]] = {}


class LoginRequest(BaseModel):
    usuario: str
    password: str


def _get_valid_session(session_id: Optional[str]) -> str:
    if not session_id or session_id not in SESSIONS:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Sesión no válida o ausente",
        )
    return session_id


@app.post("/api/login", status_code=status.HTTP_200_OK)
def login(payload: LoginRequest, response: Response) -> dict[str, str]:
    if payload.usuario != DEMO_USER or payload.password != DEMO_PASSWORD:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales inválidas",
        )

    session_id = secrets.token_urlsafe(32)
    csrf_token = secrets.token_urlsafe(32)
    SESSIONS[session_id] = {
        "usuario": payload.usuario,
        "csrf_token": csrf_token,
    }

    response.set_cookie(
        key="session",
        value=session_id,
        httponly=True,
        samesite="lax",
        path="/",
    )
    return {"mensaje": "Inicio de sesión exitoso"}


@app.get("/api/csrf", status_code=status.HTTP_200_OK)
def get_csrf(session: Optional[str] = Cookie(default=None)) -> dict[str, str]:
    session_id = _get_valid_session(session)
    csrf_token = SESSIONS[session_id].get("csrf_token")
    if not csrf_token:
        csrf_token = secrets.token_urlsafe(32)
        SESSIONS[session_id]["csrf_token"] = csrf_token
    return {"csrf_token": csrf_token}


@app.post("/api/logout", status_code=status.HTTP_204_NO_CONTENT)
def logout(
    response: Response,
    session: Optional[str] = Cookie(default=None),
    x_csrf_token: Optional[str] = Header(default=None, alias="X-CSRF-Token"),
) -> Response:
    session_id = _get_valid_session(session)
    expected_token = SESSIONS[session_id].get("csrf_token")

    if not x_csrf_token or not expected_token or not secrets.compare_digest(x_csrf_token, expected_token):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Token CSRF faltante o inválido",
        )

    SESSIONS.pop(session_id, None)
    response.delete_cookie(key="session", path="/", samesite="lax")
    return Response(status_code=status.HTTP_204_NO_CONTENT)

==============================================================================

VERIFICACIÓN DEL RESULTADO · 4 casos · app.py

==============================================================================

✅ 01. El login emite una cookie HttpOnly y SameSite
✅ 02. El logout sin token se rechaza
✅ 03. El token CSRF se obtiene
✅ 04. El logout con token funciona

------------------------------------------------------------------------------

RESULTADO: 4/4 casos correctos. ¡Resultado logrado!

```

---

## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Pruebas de falsificación de peticiones entre sitios

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> Una omisión habitual al diseñar endpoints con token anti-CSRF es devolver 400 Bad Request o 422 Unprocessable Entity cuando falta o falla el encabezado X-CSRF-Token, o comparar tokens con == en lugar de una comparación en tiempo constante. Se corrigió validando explícitamente la ausencia o discrepancia del token con secrets.compare_digest para responder siempre con 403 Forbidden, manteniendo 204 No Content (sin cuerpo) en el cierre de sesión exitoso y eliminando tanto la entrada de sesión como la cookie session.

---
**Firma digital:** [Amanda1Serrato]

# Bitácora de Requerimientos y Auditoría IA — Sesión 28
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Blindaje Web: Cross-Origin Resource Sharing (CORS)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Amanda Ideth Serrato Carmona]  
**Matrícula:** [23531056]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Encabezados manuales Access-Control-Allow-Origin  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La dificultad que encontré fue entender cómo funcionaban los permisos CORS y por qué una API podía funcionar correctamente, pero el navegador bloqueaba el acceso desde otra página. También me costó identificar qué encabezados debía utilizar para permitir el acceso solamente a los sitios autorizados. Después comprendí que era mejor utilizar un middleware para controlar los orígenes y evitar configuraciones incorrectas.

---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | Python 3.10+, FastAPI 0.110+ y Google Colab.|
| **Rol (R)** | Desarrollador backend especializado en APIs RESTful y seguridad web. |
| **Especificación (E)** | Configurar el middleware CORSMiddleware con una lista blanca que permita únicamente el origen https://app.ejemplo.com. Autorizar los métodos GET, POST y OPTIONS, así como los encabezados Content-Type y Authorization. |
| **Output (O)** | Archivo app.py funcional, con middleware CORS, ruta GET /api/libros y respuestas en formato JSON. |

### 2.2 Prompt Estructurado
```text
[Actúa como un desarrollador backend especializado en Python, FastAPI y seguridad de aplicaciones web.
Necesito implementar una API REST con configuración CORS para controlar qué sitios web pueden acceder a sus recursos.
La implementación debe cumplir los siguientes requisitos:
Utilizar Python y FastAPI.
Implementar el middleware CORSMiddleware.
Autorizar únicamente el origen https://app.ejemplo.com mediante una lista blanca.
Permitir los métodos GET, POST y OPTIONS.
Permitir los encabezados Content-Type y Authorization.
Configurar correctamente las solicitudes preflight OPTIONS para que respondan con HTTP 200.
Evitar que el origen https://sitio-malicioso.com reciba el encabezado access-control-allow-origin.
Crear la ruta GET /api/libros que devuelva una respuesta JSON con una lista vacía.
No utilizar el comodín "*" para permitir todos los orígenes.
Entrega el código completo de app.py, organizado y funcional, compatible con el verificador HTTP de la actividad. Explica brevemente cómo funciona la lista blanca de orígenes y cómo CORSMiddleware controla los permisos de acceso desde los navegadores.]
```

---

## 3. Código Devuelto por el Modelo
```python


%%writefile app.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Biblioteca API",
    version="1.0.0"
)

# Lista blanca de orígenes autorizados
origins = [
    "https://app.ejemplo.com"
]

# Configuración del middleware CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)

# Ruta para consultar los libros
@app.get("/api/libros")
async def obtener_libros():
    return {"libros": []}

==============================================================================

VERIFICACIÓN DEL RESULTADO · 3 casos · app.py

==============================================================================

✅ 01. El origen autorizado recibe permiso
✅ 02. El preflight autoriza el método
✅ 03. Un origen desconocido no recibe permiso

------------------------------------------------------------------------------

RESULTADO: 3/3 casos correctos. ¡Resultado logrado!

✅ Se usa el middleware CORS

------------------------------------------------------------------------------

RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!

```

---

## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Pruebas de peticiones pre-flight OPTIONS entre dominios

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> La IA omitió considerar algunos códigos de estado HTTP importantes y ciertos aspectos de seguridad. Lo corregí agregando validaciones para evitar errores y utilizando respuestas adecuadas, como el código 400 para solicitudes incorrectas, 401 para falta de autenticación y 403 para accesos no autorizados. También revisé que los datos se manejaran de forma segura para evitar posibles vulnerabilidades.

---
**Firma digital:** [Amanda1Serrato]

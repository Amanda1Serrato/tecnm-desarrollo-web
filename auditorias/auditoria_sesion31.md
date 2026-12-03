# Bitácora de Requerimientos y Auditoría IA — Sesión 31
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Contenedorización Básica con Docker y Dockerfiles  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Amanda Ideth Serrato Carmona]  
**Matrícula:** [23531056]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Escribir Dockerfile manual para la aplicación web  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La dificultad que encontré fue organizar correctamente las instrucciones del Dockerfile para que la aplicación pudiera ejecutarse sin problemas dentro del contenedor. Tuve que identificar qué archivos necesitaba copiar primero, cómo instalar las dependencias y cómo configurar el usuario para evitar que la aplicación se ejecutara como administrador. También fue importante configurar el archivo .dockerignore para evitar incluir archivos innecesarios y proteger información privada.

---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | FastAPI con Python 3.11, utilizando Docker para preparar y ejecutar una API de libros en un entorno controlado. |
| **Rol (R)** |Arquitecto de software especializado en Python, FastAPI, Docker y seguridad de aplicaciones web. |
| **Especificación (E)** | Crear un Dockerfile con una imagen fija de Python slim, instalar las dependencias antes de copiar el código, crear un usuario sin privilegios y configurar Uvicorn en el puerto 8000. Crear un .dockerignore para excluir .git, pycache y .env. |
| **Output (O)** | Entregar los archivos requirements.txt, Dockerfile y .dockerignore, correctamente configurados, seguros y listos para la verificación.|

### 2.2 Prompt Estructurado
```text
[Estoy desarrollando una API de libros utilizando
Python 3.11 y FastAPI. Necesito preparar mi
aplicación para ejecutarse mediante Docker.]
```

---

## 3. Código Devuelto por el Modelo
```python
# Código devuelto por el LLM

%%writefile Dockerfile
COPY requirements.txt
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN addgroup --system appgroup && \
    adduser --system --ingroup appgroup appuser

COPY . .  requirements.txt.

RUN pip install --no-cache-dir -r requirements.txt

COPY . .--chown=appuser:appgroup . .

USER appuser

EXPOSE 8000

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]

✅ Dockerfile reproducible y sin secretos
✅ Usuario sin privilegios y arranque con uvicorn
✅ Contexto de construcción limpio
✅ Dependencias declaradas

------------------------------------------------------------------------------

RESULTADO: 4/4 comprobaciones correctas. ¡Resultado logrado!

```

---

## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Pruebas de construcción e inspección de imagen Docker

* [x] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [x] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [x] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> Al revisar la solución comprendí que uno de los aspectos más importantes era evitar que el contenedor se ejecutara con el usuario root. También debía asegurarme de que los archivos privados y temporales no se incluyeran en la imagen. Para corregirlo agregué un usuario llamado appuser, configuré la instrucción USER en el Dockerfile y preparé el archivo .dockerignore para excluir .git, pycache y .env. Con esto mejoré la seguridad y la organización de mi aplicación.

---
**Firma digital:** [Amanda1Serrato]

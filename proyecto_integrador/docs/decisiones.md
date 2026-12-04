# Decisiones del proyecto · Hito 1

**Proyecto:** Pantera: Tableros y Tareas

**Dominio:** Tablero → Tarea

## Hito 1 · Contrato y mock

- **Qué se construyó:** API FastAPI con dos entidades relacionadas, DTOs Pydantic, OpenAPI, validación, errores JSON uniformes y ocho pruebas HTTP.
- **Decisión:** usar diccionarios en memoria y un `usuario_id` fijo para concentrarse en el contrato.
- **Alternativa descartada:** conectar SQLite antes de terminar de validar los endpoints.
- **Trade-off:** reiniciar el servidor borra los datos; la implementación no sirve para más de un proceso.
- **Siguiente:** separar capas y agregar registro, JWT y roles en Hito 2.
- **IA:** se usó asistencia para preparar código y pruebas; el equipo debe revisarlos y comprenderlos.

# Decisiones del proyecto · Hito 2

- **Arquitectura:** routers HTTP, servicios con reglas de negocio, repositorio en memoria intercambiable, modelos y esquemas Pydantic separados.
- **Autenticación:** bcrypt para hashes, JWT firmado con expiración y rol del usuario en las claims. La clave se obtiene de `SECRET_KEY` o se genera al iniciar.
- **Autorización:** registro público crea usuarios normales; el rol admin no puede elegirse en el cuerpo de registro. Los recursos pertenecen a un usuario, con acceso global de lectura para admin.
- **Persistencia:** se conserva memoria en Hito 2 para aislar las capas antes de introducir SQLite y migraciones en Hito 3.
- **Limitación:** reiniciar el proceso elimina cuentas y recursos; los tokens dejan de validar si cambia la clave generada.
- **Asistencia:** snapshot de etapa reconstruido para etiquetar el avance; el equipo debe revisar el código y sus atribuciones antes de la entrega.

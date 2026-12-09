# Bitácora de la Sesión 40 — Hito 4: Demostración API Full-Stack en Producción con SPA

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Amanda Ideth Serrato Carmona]  
**Matrícula:** [23531056]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [09/12/2026]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu demostración final se verá así

> Mi aplicación integra una API con base de datos SQLite, autenticación, roles de usuario y administrador, configuración CORS y un cliente SPA.

```text
[==============================================================================
VERIFICACIÓN DEL RESULTADO · 9 casos · app.py
==============================================================================
✅ 01. El sistema está sano
✅ 02. Se crea un libro persistente
✅ 03. El libro se lista
✅ 04. El usuario se autentica
✅ 05. El usuario consulta su perfil
✅ 06. El usuario no entra al panel admin
✅ 07. El administrador sí entra
✅ 08. El administrador consulta el panel
✅ 09. CORS autoriza al cliente
------------------------------------------------------------------------------
RESULTADO: 9/9 casos correctos. ¡Resultado logrado!

✅ Cliente SPA presente
✅ El cliente consume la API
------------------------------------------------------------------------------
RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!]
```

## 2. Criterios de aceptación

- [x] El sistema está sano → HTTP 200
- [x] Se crea un libro persistente → HTTP 201
- [x] El libro se lista → HTTP 200
- [x] El usuario se autentica → HTTP 200
- [x] El usuario consulta su perfil → HTTP 200
- [x] El usuario no entra al panel admin → HTTP 403
- [x] El administrador sí entra → HTTP 200
- [x] El administrador consulta el panel → HTTP 200
- [x] CORS autoriza al cliente → HTTP 200
- [x] Cliente SPA presente
- [x] El cliente consume la API

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | [Utilizar Python 3.10 o superior, FastAPI y SQLite en Google Colab para desarrollar una aplicación web full-stack.] |
| **Rol** | [Actuar como desarrollador full-stack especializado en APIs REST, bases de datos, autenticación, seguridad y desarrollo web.] |
| **Especificación** | [Crear los endpoints GET /health, POST /api/libros, GET /api/libros, POST /api/token, GET /api/perfil y GET /api/admin/panel.] |
| **Output** | [Los archivos app.py, index.html y app.js, con código organizado, respuestas HTTP correctas y funcionamiento compatible con el verificador de la Sesión 40.] |

### Prompt que utilicé

```text
[Actúa como desarrollador full-stack especializado en Python y FastAPI.
Ayúdame a desarrollar una aplicación de biblioteca que integre
una API REST, una base de datos SQLite y un cliente SPA.
Necesito crear los archivos app.py, index.html y app.js.
La API debe permitir registrar y consultar libros, iniciar sesión
mediante tokens JWT, consultar el perfil del usuario y controlar
el acceso al panel administrativo mediante roles.
Utiliza los usuarios ana/secreta con rol user y
admin/admin123 con rol admin.
Configura CORS para https://app.ejemplo.com y crea el endpoint
/health para comprobar el estado del servicio.
El cliente debe consumir los endpoints mediante fetch.
Entrega el código completo, organizado y compatible con
el verificador de la Sesión 40.]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?Elegí separar la aplicación en tres archivos: app.py para la API, index.html para la estructura de la página y app.js para las funciones del cliente. Lo hice de esta manera para mantener el proyecto organizado y facilitar su mantenimiento.
- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?Validé los datos recibidos para registrar libros, como el título y el año. También comprobé las credenciales durante el inicio de sesión. La lógica de negocio se encarga de guardar los libros en SQLite, generar los tokens y verificar los permisos de cada usuario.
- ¿Qué cambiarías si mañana otro equipo consumiera tu API?Mejoraría la documentación de los endpoints, agregaría más pruebas automatizadas y utilizaría variables de entorno para proteger las claves y configuraciones importantes. También facilitaría ejemplos de las peticiones y respuestas para otros desarrolladores.

> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?Escribir el primer caso que apareció como incorrecto. Si todos pasaron desde el primer intento, indicar que no se presentó ningún caso fallido.
- ¿Qué aprendiste al corregirlo?Aprendí que una aplicación full-stack necesita que todas sus partes estén correctamente conectadas. No es suficiente con que los endpoints respondan; también deben funcionar la base de datos, la autenticación, los permisos y la comunicación con el cliente SPA.
- ¿Qué harías distinto la próxima vez?Probaría cada funcionalidad por separado antes de ejecutar la verificación completa. También revisaría con anticipación las rutas, los permisos y las respuestas HTTP para detectar errores más fácilmente.

> 

## 6. Evidencia

- **Commit:** [enlace al commit]
- **Cuaderno ejecutado:** [enlace al cuaderno en tu fork]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion40.html

---
**Firma digital:** [Amanda1Serrato]

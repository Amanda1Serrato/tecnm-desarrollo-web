# Bitácora de la Sesión 37 — Pruebas Automatizadas E2E con Postman / Newman CLI

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Amanda Ideth Serrato Carmona]  
**Matrícula:** [23531056]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [09/12/2026]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu suite E2E se verá así

>Logré crear una colección de pruebas automatizadas utilizando Postman y Newman, donde organicé cinco peticiones para comprobar el funcionamiento de mi API: registro de usuario, inicio de sesión, creación de libros, listado de libros y consulta del perfil.

```text
[✅ La colección tiene aserciones y variables
✅ El entorno define la URL base
------------------------------------------------------------------------------
RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!

✅ La colección tiene al menos cinco peticiones
------------------------------------------------------------------------------
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!]
```

## 2. Criterios de aceptación

- [x] La colección tiene aserciones y variables
- [x] El entorno define la URL base
- [] La colección tiene al menos cinco peticiones

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | [Utilicé Python, FastAPI y Google Colab para desarrollar y probar una colección Postman versión 2.1.] |
| **Rol** | [La IA asumió el papel de desarrollador especializado en pruebas automatizadas de API.A] |
| **Especificación** | [Crear cinco peticiones en orden: registro, login, creación de libros, listado y perfil. Validar las respuestas JSON y los códigos HTTP correspondientes.] |
| **Output** | [Archivos coleccion.json y entorno.json con variables, aserciones y pruebas automatizadas para ejecutar con Newman.] |

### Prompt que utilicé

```text
[Pega aquí tu prompt]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?Elegí organizar las pruebas en cinco peticiones consecutivas porque quería comprobar que mi API funcionara desde el registro del usuario hasta la consulta de su perfil. También utilicé variables de entorno para facilitar el manejo de los datos y del token de autenticación.
- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?Validé los códigos de respuesta HTTP y que los datos recibidos tuvieran una estructura JSON correcta. La lógica de negocio se encarga de realizar las operaciones de registro, autenticación y administración de los libros.
- ¿Qué cambiarías si mañana otro equipo consumiera tu API?Mejoraría la documentación de las rutas y agregaría ejemplos de las respuestas para que otros desarrolladores pudieran comprender cómo utilizar la API y realizar sus propias pruebas.

> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?Al revisar la colección identifiqué que era importante comprobar que las propiedades de las respuestas JSON coincidieran con las que esperaba recibir. También debía asegurarme de que el token se guardara correctamente después del inicio de sesión.
- ¿Qué aprendiste al corregirlo?Aprendí que una respuesta HTTP exitosa no significa que todo esté funcionando correctamente, ya que también es necesario comprobar que el contenido JSON tenga los datos esperados y que la autenticación funcione.
- ¿Qué harías distinto la próxima vez?Primero revisaría las rutas y respuestas de mi API para después construir las pruebas automatizadas. Así podría detectar los errores con mayor facilidad y evitar problemas al ejecutar todas las peticiones.

> 

## 6. Evidencia

- **Commit:** [[enlace al commit](https://github.com/Amanda1Serrato/tecnm-desarrollo-web/blob/main/auditorias/sesion37_laboratorio.ipynb)]
- **Cuaderno ejecutado:** [[enlace al cuaderno en tu fork](https://github.com/Amanda1Serrato/tecnm-desarrollo-web/edit/main/plantillas/auditoria_sesion37.md)]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion37.html

---
**Firma digital:** [Amanda1Serrato]

# Bitácora de la Sesión 34 — Integración Frontend: Fetch API y JavaScript Asíncrono

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Amanda Ideth Serrato Carmona]  
**Matrícula:** [23531056]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [07/12/2026]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu cliente se verá así en el navegador

> Pega aquí la salida de la celda de verificación (los casos en verde) o describe exactamente qué obtuviste.

```text
[%%writefile app.js

const API_URL = "/api/libros";

// Función para cargar los libros
async function cargarLibros() {
    const lista = document.getElementById("lista");

    try {
        const respuesta = await fetch(API_URL);

        // Validar la respuesta HTTP
        if (!respuesta.ok) {
            throw new Error(`HTTP ${respuesta.status}`);
        }

        // Convertir la respuesta a JSON
        const datos = await respuesta.json();

        // Limpiar la lista
        lista.innerHTML = "";

        // Mostrar los libros
        datos.libros.forEach(libro => {
            const elemento = document.createElement("li");

            elemento.textContent =
                `${libro.titulo} — ${libro.anio}`;

            lista.appendChild(elemento);
        });

        console.log(datos);

    } catch (error) {
        console.error("Error al cargar los libros:", error);
        lista.textContent = "No se pudieron cargar los libros.";
    }
}

// Función para enviar información autenticada
async function obtenerPerfil(token) {
    const respuesta = await fetch("/api/perfil", {
        headers: {
            Authorization: `Bearer ${token}`
        }
    });

    if (!respuesta.ok) {
        throw new Error(`HTTP ${respuesta.status}`);
    }

    return await respuesta.json();
}

// Función para enviar datos mediante POST
async function agregarLibro(libro) {
    const respuesta = await fetch("/api/libros", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(libro)
    });

    if (!respuesta.ok) {
        throw new Error(`HTTP ${respuesta.status}`);
    }

    return await respuesta.json();
}

// Cargar libros al iniciar la página
document.addEventListener("DOMContentLoaded", cargarLibros);]

✅ El cliente usa fetch, valida la respuesta y autentica
✅ La página carga el cliente
------------------------------------------------------------------------------
RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!

```

## 2. Criterios de aceptación

- [x] El cliente usa fetch, valida la respuesta y autentica
- [x] La página carga el cliente

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | [JavaScript, HTML5, Fetch API y Python con FastAPI.] |
| **Rol** | [Desarrollador frontend especializado en JavaScript asíncrono e integración con API REST.] |
| **Especificación** | [Consultar /api/libros mediante GET, validar response.ok, convertir la respuesta a JSON, mostrar los libros en la página y utilizar autenticación Bearer para las solicitudes protegidas.] |
| **Output** | [Dos archivos: index.html y app.js, con el código organizado y funcional.] |

### Prompt que utilicé

```text
[Dos archivos: index.html y app.js, con el código organizado y funcional.
Mensaje que se utiliza
Actúa como desarrollador frontend especializado en JavaScript y APIs REST.
Crea un cliente web utilizando HTML5 y JavaScript asíncrono con Fetch API.
Genera los archivos index.html y app.js. El cliente debe consultar la ruta GET /api/libros, validar la respuesta mediante response.ok, convertir los datos a JSON y mostrar los libros dentro de una lista con id="lista".
Incluye una función para realizar solicitudes autenticadas utilizando Authorization: Bearer y otra para enviar información mediante POST usando JSON.stringify().
Agrega manejo de errores con try/catch y organiza el código para facilitar su mantenimiento.]

```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?Elegí separar el HTML y JavaScript en dos archivos para mantener el proyecto organizado y facilitar futuras modificaciones.
- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?Validé que las respuestas HTTP fueran correctas y que los datos se recibieran en formato JSON. La lógica de negocio quedó del lado de la API, donde se procesan y administran los libros.
- ¿Qué cambiarías si mañana otro equipo consumiera tu API?Agregaría documentación más completa, ejemplos de las solicitudes y respuestas, y mensajes de error claros para facilitar su integración.

> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?El aspecto que más me costó fue validar correctamente las respuestas de Fetch API y comprobar que el cliente utilizara los elementos solicitados.
- ¿Qué aprendiste al corregirlo?Aprendí que fetch no considera automáticamente como error las respuestas HTTP 404 o 500, por lo que es necesario comprobar response.ok antes de procesar los datos.
- ¿Qué harías distinto la próxima vez?Revisaría desde el principio cada criterio de aceptación y probaría las solicitudes con respuestas correctas e incorrectas para detectar errores antes.

> 

## 6. Evidencia

- **Commit:** [[ enlace al commit](https://github.com/Amanda1Serrato/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion34.md)]
- **Cuaderno ejecutado:** [[enlace al cuaderno en tu fork](https://github.com/Amanda1Serrato/tecnm-desarrollo-web/blob/main/auditorias/sesion34_laboratorio.ipynb)]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion34.html

---
**Firma digital:** [Amanda1Serrato]

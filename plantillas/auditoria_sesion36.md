# Bitácora de la Sesión 36 — Arquitectura Single Page Application (SPA) Ligera

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Amanda Ideth Serrato Carmona]  
**Matrícula:** [23531056]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu SPA se verá así

> Mi aplicación SPA permite navegar entre las vistas de libros, mostrar los detalles de un libro y presentar un mensaje de error 404 cuando la ruta no existe, sin recargar toda la página.

```text
[✅ El ruteador escucha el hash y renderiza vistas
 ✅ La página contiene el contenedor y los enlaces
------------------------------------------------------------------------------
RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!
]
```

## 2. Criterios de aceptación

- [x] El ruteador escucha el hash y renderiza vistas
- [x] La página contiene el contenedor y los enlaces

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | [JavaScript, HTML5 y navegador web. Proyecto ejecutado localmente desde el entorno de desarrollo.] |
| **Rol** | [Actuar como desarrollador frontend con experiencia en arquitectura SPA ligera.] |
| **Especificación** | [Crear las rutas #/libros, #/libros/{id} y una vista 404 para rutas desconocidas. Escuchar el evento hashchange, utilizar location.hash, obtener datos mediante fetch() y actualizar el contenido del elemento #app sin recargar la página.] |
| **Output** | [Entregar los archivos index.html y router.js completos, con código organizado y funcional.] |

### Prompt que utilicé

```text
[
%%writefile router.js

// 1. Obtener los libros
async function obtenerLibros() {
    const respuesta = await fetch(
        "https://jsonplaceholder.typicode.com/posts?_limit=2"
    );

    if (!respuesta.ok) {
        throw new Error("No se pudieron obtener los libros");
    }

    return await respuesta.json();
}

// 2. Función para renderizar las vistas
async function renderRoute() {

    const app = document.querySelector("#app");
    const ruta = location.hash || "#/libros";

    // Ruta: lista de libros
    if (ruta === "#/libros") {

        app.innerHTML = "<h2>Lista de libros</h2><p>Cargando libros...</p>";

        try {
            const libros = await obtenerLibros();

            app.innerHTML = `
                <h2>Lista de libros</h2>
                <ul>
                    ${libros.map(libro => `
                        <li>
                            ${libro.title}
                            <a href="#/libros/${libro.id}">
                                Ver detalle
                            </a>
                        </li>
                    `).join("")}
                </ul>
            `;
        } catch (error) {
            app.innerHTML = "<p>Error al cargar los libros.</p>";
        }

    // Ruta: detalle de un libro
    } else if (/^#\/libros\/\d+$/.test(ruta)) {

        const id = ruta.split("/")[2];

        app.innerHTML = "<p>Cargando detalle...</p>";

        try {
            const respuesta = await fetch(
                `https://jsonplaceholder.typicode.com/posts/${id}`
            );

            if (!respuesta.ok) {
                mostrar404(app);
                return;
            }

            const libro = await respuesta.json();

            app.innerHTML = `
                <h2>Detalle del libro</h2>
                <p><strong>ID:</strong> ${libro.id}</p>
                <p><strong>Título:</strong> ${libro.title}</p>
                <p><strong>Descripción:</strong> ${libro.body}</p>
                <a href="#/libros">Volver a libros</a>
            `;
        } catch (error) {
            app.innerHTML = "<p>Error al cargar el detalle.</p>";
        }

    // Ruta desconocida
    } else {
        mostrar404(app);
    }
}

// 3. Vista de error 404
function mostrar404(app) {
    app.innerHTML = `
        <h2>Error 404</h2>
        <p>La página que buscas no existe.</p>
        <a href="#/libros">Regresar a libros</a>
    `;
}

// 4. Escuchar cambios de ruta
window.addEventListener("hashchange", renderRoute);

// 5. Cargar la primera vista
renderRoute();
]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?Elegí separar el contenido HTML de la lógica de navegación en JavaScript. Así puedo organizar mejor el código y modificar las vistas sin tener que cambiar toda la página.
- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?En esta actividad trabajé con rutas del navegador, no con una API propia. Validé que la ruta tuviera el formato esperado y dejé a la lógica de JavaScript la búsqueda y presentación de los datos del libro.
- ¿Qué cambiarías si mañana otro equipo consumiera tu API?Organizaría mejor la obtención de datos y documentaría las rutas y respuestas para que otro equipo pudiera entender y utilizar la aplicación fácilmente.

> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?Primero falló la comprobación del ruteador porque no había incluido la función renderRoute() ni la llamada a fetch() que solicitaba la verificación.
- ¿Qué aprendiste al corregirlo?Aprendí que es importante revisar los requisitos de la actividad y comprobar que el código incluya las funciones y eventos solicitados. También comprendí cómo funciona la navegación mediante el hash.
- ¿Qué harías distinto la próxima vez?Revisaría primero todos los criterios de aceptación y probaría cada ruta antes de ejecutar la verificación final.

> 

## 6. Evidencia

- **Commit:** [[enlace al commit](https://colab.research.google.com/github/ijmarquezl/tecnm-desarrollo-web/blob/main/laboratorios/sesion36/sesion36_laboratorio.ipynb#scrollTo=PqANAFts5upg)]
- **Cuaderno ejecutado:** [github.com/Amanda1Serrato/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion36.md]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion36.html

---
**Firma digital:** [Amanda1Serrato]

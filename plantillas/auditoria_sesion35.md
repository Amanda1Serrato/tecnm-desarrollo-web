# Bitácora de la Sesión 35 — Renderizado Dinámico del DOM y Estado del Cliente

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Amanda Ideth Serrato Carmona]  
**Matrícula:** [23531056]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu interfaz reactiva se verá así

> Mi aplicación permite mostrar una lista de libros y eliminar cualquiera de ellos sin recargar la página. Cuando elimino un libro, el estado se actualiza y la lista se vuelve a mostrar automáticamente.

```text
[✅ Hay estado, render y eventos
✅ La página carga el renderizador

------------------------------------------------------------------------------

RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!]

```

## 2. Criterios de aceptación

- [x] Hay estado, render y eventos
- [x] La página carga el renderizador

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | [Desarrollo web utilizando HTML5 y JavaScript en Google Colab, sin utilizar frameworks adicionales.] |
| **Rol** | [Actuar como un desarrollador web especializado en JavaScript y manipulación del DOM.] |
| **Especificación** | [Crear una lista de libros mediante un objeto de estado, una función render() y eventos que permitan eliminar libros. La lista debe actualizarse sin recargar la página.] |
| **Output** | [Entregar los archivos index.html y app.js con código funcional, organizado y que cumpla con los criterios de verificación.] |

### Prompt que utilicé

```text
[Pega aquí tu prompt]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?Elegí utilizar un objeto llamado estado para almacenar los libros y una función render() para mostrar su contenido en la página. También utilicé identificadores para reconocer cada libro y poder eliminarlo correctamente. Elegí esta estructura porque permite mantener los datos organizados y actualizar la interfaz sin recargar la página.
- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?Elegí utilizar un objeto llamado estado para almacenar los libros y una función render() para mostrar su contenido en la página. También utilicé identificadores para reconocer cada libro y poder eliminarlo correctamente. Elegí esta estructura porque permite mantener los datos organizados y actualizar la interfaz sin recargar la página.
-¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?Si otro equipo necesitara utilizar esta aplicación, agregaría una API para compartir los datos de los libros, además de establecer respuestas y validaciones claras. También separaría mejor la lógica de la interfaz para facilitar su mantenimiento.
> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?Durante la revisión de mi implementación no se presentó ningún caso fallido, ya que el código cumplió con los criterios solicitados por el verificador.
- ¿Qué aprendiste al corregirlo?Aprendí que no es suficiente eliminar un elemento directamente del DOM, sino que primero debo actualizar el estado de JavaScript. Después debo ejecutar nuevamente la función render() para que la interfaz muestre la información correcta.
- ¿Qué harías distinto la próxima vez?La próxima vez organizaría el código desde el principio, separando el estado, la función de renderizado y los eventos. También realizaría pruebas eliminando diferentes libros para comprobar que la lista siempre se actualice correctamente.

> 

## 6. Evidencia

- **Commit:** [[enlace al commit](https://colab.research.google.com/github/ijmarquezl/tecnm-desarrollo-web/blob/main/laboratorios/sesion35/sesion35_laboratorio.ipynb#scrollTo=eQOGCNtQ0-wA)]
- **Cuaderno ejecutado:** [[enlace al cuaderno en tu fork](https://github.com/Amanda1Serrato/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion34.md)]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion35.html

---
**Firma digital:** [Amanda1Serrato]

# Acuerdo de equipo

**Proyecto:** Tablero → Tarea  
**Curso:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Dominio:** Tablero → Tarea  
**Repositorio:** https://github.com/Amanda1Serrato/tecnm-desarrollo-web  
**Fecha:** 03/12/2026

> Este acuerdo se firma antes del Hito 1 y se conserva en `docs/equipo.md`.

---

## 1. Integrantes y roles

| Integrante | Rol principal | Rol secundario | Correo / Teams |
| :--- | :--- | :--- | :--- |
| Amanda Serrato | Backend y datos | Pruebas / documentación | [pendiente] |
| [Nombre 2] | Frontend y calidad | Backend / integración | [pendiente] |

**Regla:** ambos deben poder explicar todo el proyecto. El rol secundario existe para evitar dependencias de una sola persona.

## 2. Comunicación

- **Canal principal:** Teams / WhatsApp (el que use el equipo).
- **Tiempo de respuesta esperado:** menos de 24 horas en días hábiles.
- **Reuniones:** por acordar, al menos una antes de cada checkpoint.
- **Registro de acuerdos:** canal del equipo y `docs/decisiones.md`.

## 3. Trabajo en Git

- **Rama principal:** `main` (siempre ejecutable).
- **Ramas de trabajo:** `feat/[nombre]`, `fix/[nombre]`.
- **Commits:** mensajes claros, en imperativo y con alcance. Ejemplo: `feat: agrega endpoint de tareas`.
- **Revisión:** ningún cambio se integra a `main` sin que el otro integrante lo haya probado.
- **Tags:** `v0.1-hito1`, `v0.2-hito2`, `v0.3-hito3`, `v1.0-final`.
- **Prohibido:** subir `.env`, contraseñas, bases de datos locales o archivos de más de 10 MB.

## 4. Definición de “terminado”

Un cambio está terminado cuando:

- [x] Funciona en local y las pruebas pasan.
- [x] El contrato HTTP coincide con el README/OpenAPI.
- [x] No hay secretos ni datos personales en el repositorio.
- [ ] El otro integrante lo revisó.
- [x] El commit está en GitHub.

## 5. Reparto de trabajo por hito

| Hito | Responsable A | Responsable B | Apoyo mutuo |
| :--- | :--- | :--- | :--- |
| 1. Mock API | Amanda: contrato, DTOs y pruebas | [Nombre 2]: revisión de contrato | Ambos prueban en Swagger |
| 2. Auth y capas | Amanda: JWT, capas y RBAC | [Nombre 2]: suite de 10 pruebas | Revisión cruzada de código |
| 3. Persistencia y OWASP | Amanda: ORM y migración | [Nombre 2]: CORS, errores y suite de 12 | Pruebas de seguridad juntos |
| 4. SPA y demo | [Nombre 2]: SPA | Amanda: Dockerfile y datos de ejemplo | Ensayo de la demo juntos |

Cada persona debe tener al menos **un commit significativo por hito**, aunque el reparto no sea 50/50.

## 6. Conflictos

1. Hablar directamente y documentar el acuerdo en el canal.
2. Si no se resuelve en 48 horas, avisar al docente antes del checkpoint.
3. El docente puede pedir una reunión, ajustar roles o aplicar un factor individual.
4. El abandono de un integrante no debe impedir que el otro termine el proyecto.

## 7. Evaluación de pares

Se completa en el Hito 2 y en el Hito 4. Escala de 1 a 5:

| Criterio | Amanda Serrato | [Nombre 2] |
| :--- | :---: | :---: |
| Cumplió sus tareas a tiempo | [ ] | [ ] |
| Comunicación y disponibilidad | [ ] | [ ] |
| Calidad del trabajo | [ ] | [ ] |
| Comprensión del proyecto completo | [ ] | [ ] |
| Apoyo al compañero | [ ] | [ ] |

**Comentario confidencial:** [opcional]

La evaluación de pares es insumo para el factor individual; no se publica.

## 8. Compromisos

- [x] Leímos la guía oficial y aceptamos el alcance.
- [x] Conocemos las fechas de los hitos y checkpoints.
- [x] Aceptamos la política de IA y autoría.
- [x] Aceptamos el proceso de conflictos y la evaluación individual.

**Firmas:** Amanda Serrato · [Nombre 2]

# Frontend — interfaz local del MVP (v0.1)

| Campo      | Valor                                                                                                           |
| ---------- | --------------------------------------------------------------------------------------------------------------- |
| Proyecto   | ContratoTech                                                                                                    |
| Documento  | README del frontend                                                                                             |
| Versión    | 0.1                                                                                                             |
| Fecha      | 24 de noviembre de 2026                                                                                         |
| Estado     | **Implementado y verificado de forma provisional.** No sustituye Tester, Seguridad ni Auditoría independientes. |
| Alcance    | Módulos 1 (identidad), 2 (expediente) y 3 (entregables) sobre el backend local aprobado.                        |
| Tecnología | HTML, CSS y JavaScript estático, sin framework ni build (TD-09). Cero dependencias externas.                    |

> Este documento describe la interfaz construida sobre la API real del backend.
> No define requisitos nuevos ni reglas de negocio: aplica las reglas ya
> aprobadas en la propuesta funcional v0.3 y en los README de los módulos 1 a 3.

## 1. Alcance implementado

- Inicio, registro público (`AC-02`/`AC-03`) y cierre de sesión con correo y contraseña (mínimo 6 caracteres).
- Listado paginado de contratos y alta de contratos con cláusulas y condiciones estructuradas, partes y miembros.
- Detalle del contrato en pestañas: resumen, versiones y entregables, con exportación JSON, vista imprimible/PDF y eliminación de borradores.
- Edición de metadatos, creación de versiones y activación de la versión vigente.
- Entregables: alta, edición mientras están pendientes, envío de entrega y
  decisión de aceptación o rechazo.
- Gestión de usuarios para AC-01: listado, alta, edición de rol y estado.
- Manejo de sesión expirada (401) y de permisos denegados (403) sin romper la vista.

Fuera de alcance en esta entrega: notificaciones, adjuntos binarios, firma,
checklist por criterio, internacionalización, modo sin conexión y aplicación móvil.

## 2. Estructura

```
proyectos/proyecto_actual/frontend/
  index.html                     # documento único; solo enlaza CSS y el módulo de arranque
  favicon.svg                    # icono local
  css/app.css                    # estilos, sin recursos externos
  js/app.js                      # arranque, sesión, rutas por hash y shell
  js/api.js                      # cliente de /api/v1, CSRF y errores
  js/store.js                    # estado de sesión en memoria
  js/dom.js                      # construcción segura de nodos
  js/components.js               # toast, modales, campos, badges, paginación
  js/format.js                   # etiquetas y formatos en español
  js/forms.js                    # editores de cláusulas, partes y criterios
  js/permissions.js              # espejo de permisos para ocultar acciones
  js/views/login.js              # inicio de sesión
  js/views/contracts.js          # listado de contratos
  js/views/contract_create.js    # alta de contrato
  js/views/contract_detail.js    # resumen, versiones y pestañas
  js/views/deliverable_view.js   # tarjetas de entregables y envíos
  js/views/deliverable_forms.js  # alta, edición, envío y decisión
  js/views/users.js              # administración de usuarios (AC-01)
```

El backend sirve esta carpeta en el mismo origen que la API (ver decisión
TD-F02). No hay servidor de desarrollo ni proceso de compilación.

## 3. Ejecución local

Requisitos: Python 3.14 y el repositorio del proyecto. No se instalan paquetes.

```powershell
# Desde la raíz del proyecto
$env:CONTRATOTECH_DB_PATH = "C:\ruta\local\contratotech.db"
python "proyectos\proyecto_actual\backend\run_server.py" --host 127.0.0.1 --port 8090
```

Abrir `http://127.0.0.1:8090/` en el navegador.

- `CONTRATOTECH_FRONTEND_DIR` permite indicar otra carpeta estática; por defecto
  se usa `proyectos/proyecto_actual/frontend`.
- El servidor solo debe escuchar en `127.0.0.1` o `localhost`. No se publica ni
  se expone a la red.
- Para pruebas manuales se recomienda una base de datos temporal, distinta de la
  base real del proyecto.
- El alta inicial de usuarios y la contraseña del administrador se realizan con
  las herramientas del backend, no desde la interfaz.

## 4. Integración con la API

| Aspecto         | Implementación                                                                                                                  |
| --------------- | ------------------------------------------------------------------------------------------------------------------------------- |
| Base            | `/api/v1`, mismo origen que la interfaz                                                                                         |
| Sesión          | Cookie `contratotech_session` `HttpOnly` y `SameSite=Strict`; el JavaScript no la lee                                           |
| CSRF            | El token se recibe en el inicio de sesión y en `/auth/me`; se envía en `X-CSRF-Token` en POST y PATCH                           |
| Estado local    | Solo en memoria (`store.js`); no se usa `localStorage` ni `sessionStorage`                                                      |
| Errores         | `ApiError` conserva estado HTTP, código y mensaje del backend                                                                   |
| Sesión expirada | Un 401 fuera de `/auth/login` emite `contratotech:session-expired`; la aplicación limpia el estado y vuelve al inicio de sesión |
| Permisos        | La interfaz oculta acciones no permitidas; el backend sigue siendo la autoridad y un 403 se muestra como error                  |

No se añadieron endpoints, campos ni reglas de negocio para el frontend.

## 5. Vistas y flujos

### 5.1 Inicio de sesión

Correo y contraseña, validación local de campos vacíos, mensaje genérico ante
credenciales incorrectas y bloqueo por intentos según el backend.

### 5.2 Contratos

Listado paginado con código, título, estado, versión vigente y actualización.
El alta permite título, resumen, cláusulas y condiciones (tipo, título, texto,
obligatoria y orden por posición), al menos una parte cliente y una
desarrolladora, y miembros con rol contractual. El catálogo
`GET /contracts/clauses` precarga las cláusulas obligatorias. AC-01 puede elegir
miembros de la lista de usuarios activos; AC-02 y AC-03 solo crean el contrato y
quedan como miembros según la regla del backend.

### 5.3 Detalle del contrato

- **Resumen:** partes, miembros y metadatos.
- **Versiones:** historial inmutable, detalle de cada versión con sus cláusulas
  (tipo, orden, obligatoriedad y texto) y activación con confirmación. La versión
  activa se marca como vigente. Las versiones heredadas con `sections` se siguen
  mostrando y se convierten a cláusulas al crear una nueva versión.
- **Entregables:** alta ligada a una versión existente, criterios de aceptación,
  fecha límite opcional, edición solo en estado pendiente, envío con nota de
  evidencia y decisión de aceptación o rechazo.

La pestaña activa se conserva al recargar la vista tras una acción, para no
devolver al usuario al resumen en cada operación.

### 5.4 Usuarios

Solo AC-01. Listado paginado, alta con rol y contraseña, edición de nombre, rol
y estado. El backend impide quedarse sin administradores activos y exige
cambios válidos.

## 6. Permisos de interfaz

| Acción                                | AC-01   | AC-02              | AC-03   | AC-04   |
| ------------------------------------- | ------- | ------------------ | ------- | ------- |
| Ver contratos propios o todos (AC-01) | Sí      | Miembro            | Miembro | Miembro |
| Crear contrato                        | Sí      | Sí                 | Sí      | No      |
| Editar metadatos                      | Sí      | Miembro            | No      | No      |
| Crear versión                         | Sí      | Miembro            | Miembro | No      |
| Activar versión                       | Sí      | Miembro            | No      | No      |
| Crear o editar entregable             | Sí      | Miembro            | Miembro | No      |
| Enviar entrega                        | Miembro | No                 | Miembro | No      |
| Decidir entrega                       | No      | Miembro y no autor | No      | No      |
| Gestionar usuarios                    | Sí      | No                 | No      | No      |

La tabla refleja `js/permissions.js`. Cualquier discrepancia se resuelve en el
backend; la interfaz solo evita ofrecer acciones que serían denegadas.

## 7. Seguridad

- Construcción de DOM con `document.createElement` y `textContent`; no se usa
  `innerHTML`, `eval` ni estilos en línea.
- Sin recursos externos: ni CDN, ni fuentes, ni analítica, ni telemetría.
- El servidor estático aplica una lista blanca de extensiones, impide rutas fuera
  de la carpeta, no lista directorios y añade cabeceras de seguridad, incluida
  una política de seguridad de contenido restrictiva.
- La sesión y el token CSRF no se guardan en almacenamiento del navegador.
- Los mensajes de error no incluyen credenciales ni datos contractuales.
- La interfaz no registra datos personales en consola.

## 8. Accesibilidad y experiencia

- Enlace «Saltar al contenido principal», jerarquía de encabezados y regiones
  (`banner`, `main`, `nav`).
- Formularios con `label`, ayudas y mensajes de error visibles.
- Modales con `role="dialog"`, foco inicial, cierre con Escape y botón de cierre.
- Confirmaciones para activaciones y acciones sensibles.
- Avisos de éxito y error mediante región de estado.
- Navegación por hash que conserva el botón Atrás del navegador.

## 9. Limitaciones conocidas

1. No hay adjuntos, notificaciones ni recordatorios de plazos.
2. Los listados de entregables y envíos no están paginados (el backend tampoco
   los pagina en esta versión).
3. La interfaz no sustituye las revisiones independientes de Tester, Seguridad
   y Auditoría, que siguen pendientes por límite del proveedor.
4. El árbol de accesibilidad de la herramienta de navegador omite algunos
   campos de formulario; las pruebas manuales se apoyaron en el DOM. Es una
   limitación de la herramienta, no de la aplicación.
5. El MVP sigue sin modelo de organizaciones y con las parcialidades declaradas
   en el acta de aprobación v1.1.

## 10. Trazabilidad

| Requisito o flujo                      | Vista o módulo                                            |
| -------------------------------------- | --------------------------------------------------------- |
| RF-01 (autenticación y sesión)         | `login.js`, `app.js`, `api.js`                            |
| RF-02 (roles, permisos y membresías)   | `permissions.js`, `users.js`, `app.js`                    |
| RF-03 (alta de contrato)               | `contracts.js`, `contract_create.js`, `forms.js`          |
| RF-04 (partes y representantes)        | `contract_create.js`, `forms.js`                          |
| RF-05 (versionado e historial)         | `contract_detail.js`                                      |
| RF-06, RF-07 (entregables y criterios) | `deliverable_view.js`, `deliverable_forms.js`, `forms.js` |
| RF-13 (registro de entregas)           | `deliverable_forms.js` (envío)                            |
| RF-14 (aceptación y rechazo)           | `deliverable_view.js`, `deliverable_forms.js`             |
| DP-04 (separación ejecución/decisión)  | `permissions.js`, `deliverable_view.js`                   |
| DP-07 (sin aceptación por silencio)    | `deliverable_view.js` (solo muestra `overdue`)            |
| TD-09 (frontend estático)              | Toda la carpeta `frontend/`                               |

## 11. Verificación

- Pruebas de cláusulas: **7 pruebas, 7 OK** (`test_clauses.py`).
- Suite completa ejecutada el 25/11/2026: **142 pruebas, 136 OK y 6 fallos
  ajenos a este cambio**: cinco por helpers ausentes en pruebas del módulo 4 y
  una aserción de borrado anterior a la migración 004. Quedan pendientes de
  corrección en el módulo 4.
- Verificación funcional manual en navegador sobre base temporal: inicio de
  sesión, alta de contrato con miembros, versión y activación, alta de
  entregable, envío, rechazo, reenvío, aceptación, permisos por rol, acceso
  directo a usuarios por un no administrador y expiración de sesión.
- Verificación de cláusulas en navegador: alta con siete cláusulas precargadas,
  cambio de una a condición, texto con salto de línea, creación de versión 2 con
  el editor precargado y renderizado ordenado con obligatoriedad en ambas
  versiones.
- Detalle y evidencia: `resultados/informes/verificacion_frontend_v0.1.md` y
  `resultados/informes/verificacion_clausulas_v0.1.md`.
- Decisiones: `resultados/arquitectura/decisiones_tecnicas_frontend_v0.1.md`.

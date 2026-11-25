# Verificación técnica provisional — Frontend (v0.1)

| Campo | Valor |
|---|---|
| Proyecto | ContratoTech |
| Documento | Verificación técnica provisional del frontend |
| Versión | 0.1 |
| Fecha | 24 de noviembre de 2026 |
| Autor | Agente Orquestador |
| Estado | **Provisional. No sustituye Tester, Seguridad ni Auditoría independientes.** |
| Objeto | `proyectos/proyecto_actual/frontend/` y servicio estático del backend |

> Las revisiones independientes siguen sin poder ejecutarse por límite del
> proveedor. Este documento registra la verificación del orquestador y **no
> simula** revisiones independientes.

## 1. Entorno

| Elemento | Valor |
|---|---|
| Backend | `python proyectos/proyecto_actual/backend/run_server.py --host 127.0.0.1 --port 8090` |
| Base de datos | Temporal: `C:\Users\fcast\AppData\Local\Temp\opencode\contratotech_frontend_test\frontend_test.db` |
| Base real | `proyectos/proyecto_actual/backend/var/contratotech.db` **no modificada** |
| Navegador | Navegador integrado de OpenCode (Chromium) |
| Red | Solo `127.0.0.1`; sin servicios externos ni exposición de red |

## 2. Pruebas ejecutadas

| Comprobación | Comando o método | Resultado |
|---|---|---|
| Suite completa | `python -m unittest discover -s proyectos/proyecto_actual/tests -v` | **115 pruebas, 115 OK**, 30,316 s |
| Servicio estático | Incluida en la suite (`tests/test_static.py`) | **8/8 OK** |
| Sintaxis JavaScript | `node --check` sobre todos los módulos | Sin errores |
| Flujo funcional | Navegador sobre base temporal | Completo, ver sección 3 |

## 3. Verificación funcional en navegador

### 3.1 Preparación

1. Inicio de sesión como AC-01 (`admin@local.test`).
2. Alta del contrato **CT-2026-0002 — «Contrato E2E entregables»** con dos
   partes (cliente y desarrolladora) y dos miembros:
   - `cliente@local.test` (AC-02) con rol contractual `client`.
   - `dev@local.test` (AC-03) con rol contractual `developer`.
3. Creación de la versión 1 con motivo de cambio y activación con confirmación.
   Resultado: contrato `active`, versión vigente `v1`.

### 3.2 Entregables

| Paso | Usuario | Acción | Resultado observado |
|---|---|---|---|
| 1 | AC-02 | Abrir «Entregables» y crear «Módulo de entregables» | Entregable `pending`, ligado a `v1`, con criterio y fecha límite |
| 2 | AC-02 | Revisar acciones disponibles | «Nuevo entregable» y «Editar»; **sin** «Enviar entrega» |
| 3 | AC-03 | Abrir el contrato y enviar entrega con nota de evidencia | Envío n.º 1, entregable `submitted` («En revisión») |
| 4 | AC-02 | «Ver envíos» → «Decidir entrega» → rechazar con observaciones | Decisión `rejected` registrada con observaciones |
| 5 | AC-03 | Reenviar entrega con nueva nota | Envío n.º 2, entregable `submitted` |
| 6 | AC-02 | Aceptar el envío n.º 2 | Entregable `accepted`; historial con envío 1 rechazado y envío 2 aceptado |

Los envíos y las decisiones conservaron su contenido y su orden; no se
ofreció edición tras el envío ni nuevos envíos tras la aceptación.

### 3.3 Permisos y navegación

| Comprobación | Resultado |
|---|---|
| Menú de AC-02 y AC-03 | Solo «Contratos»; «Usuarios» oculto (`display: none`) |
| Acciones de AC-03 en el contrato | Sin «Editar metadatos»; con «Nueva versión», «Nuevo entregable» y «Enviar entrega» |
| Acceso directo de AC-02 a `#/users` | Mensaje «Solo el Administrador puede gestionar usuarios», sin error técnico |
| CSRF y cookie | Todas las escrituras funcionaron con el token en memoria y la cookie `HttpOnly` |

### 3.4 Sesión expirada

1. Se revocaron las sesiones activas en la base temporal con una actualización
   directa sobre `sessions.revoked_at`.
2. Desde la interfaz se navegó a contratos, lo que provocó un 401 real.
3. Resultado: estado local limpiado, barra superior oculta, redirección a
   `#/login` y aviso «La sesión expiró. Vuelva a iniciar sesión.»

### 3.5 Persistencia de pestaña

Tras crear un segundo entregable desde la pestaña «Entregables», la vista
permaneció en esa pestaña y mostró «Entregables (2)». Antes del ajuste, cada
acción volvía al resumen.

## 4. Hallazgos y correcciones

| ID | Severidad | Hallazgo | Estado |
|---|---|---|---|
| VF-01 | Baja | La recarga de la vista tras una acción volvía siempre a «Resumen» | **Corregido** (TD-F09) y verificado |
| VF-02 | Baja | `confirmDialog` podía resolver `false` antes de la acción y anular la activación de versión | **Corregido** (TD-F08) y verificado con activación real |
| VF-03 | Baja | Los estáticos se sirven con `Cache-Control: no-store`; no hay caché de CSS/JS | Aceptado como decisión local (TD-F12); revisar antes de producción |
| VF-04 | Baja | Entregables y envíos no tienen paginación en la interfaz | Limitación heredada del backend (VP3-06) |
| VF-05 | Media | No hay suite E2E automatizada; la verificación funcional es manual | Consecuencia de TD-09 (sin dependencias); recomendar pruebas independientes |
| VF-06 | Media | `js/permissions.js` puede desviarse de las reglas del backend si estas cambian | El backend sigue denegando; mantener ambas partes sincronizadas y probar el backend |
| VF-07 | Informativo | El árbol de accesibilidad de la herramienta omite algunos campos de formulario | Limitación de la herramienta; se usó el DOM para llenar y accionar |

## 5. Coherencia documental

| Comprobación | Resultado |
|---|---|
| README del frontend | Creado: `proyectos/proyecto_actual/docs/README_frontend.md` |
| Decisiones técnicas | Creadas: `resultados/arquitectura/decisiones_tecnicas_frontend_v0.1.md` |
| Cambio de backend documentado | Servicio estático del mismo origen, sin lógica de negocio |
| Requisitos y arquitectura aprobados | Sin modificaciones |
| Documentos previos | No se sobrescribieron originales |
| Trazabilidad RF-01 a RF-07, RF-13, RF-14, DP-04, DP-07 | Presente en vistas, permisos y pruebas |

## 6. Limitaciones vigentes

- Revisiones independientes de Tester, Seguridad y Auditoría pendientes por
  límite del proveedor.
- Parcialidades y limitaciones declaradas en el acta v1.1: AF-01/APF2-02,
  AF-07/APF2-03 y RSF2-04/RSF-08.
- Sin modelo de organizaciones (VP2-03/VP3-02) y sin notificaciones de plazo
  (VP3-03); requieren decisión antes de producción.
- No autorizados: despliegue, publicación, migraciones destructivas,
  instalación de dependencias y uso con datos personales en producción.

## 7. Resultado

El frontend cubre los módulos 1 a 3 con la API real, respeta permisos y reglas
del backend y no introduce dependencias externas. La suite completa queda en
**115/115 OK**. La verificación es provisional y no sustituye las revisiones
independientes ni la aprobación de producción.

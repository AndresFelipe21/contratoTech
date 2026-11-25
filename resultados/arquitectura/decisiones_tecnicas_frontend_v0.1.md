# Decisiones técnicas — frontend (v0.1, provisional)

| Campo | Valor |
|---|---|
| Proyecto | ContratoTech |
| Documento | Decisiones técnicas del frontend |
| Versión | 0.1 |
| Fecha | 24 de noviembre de 2026 |
| Estado | **Provisional.** Implementación local del MVP; no autoriza despliegue ni producción. |
| Base aprobada | Propuesta funcional v0.3, arquitectura v0.1 (TD-09) y módulos 1 a 3 aprobados como base del MVP. |

> Registra cómo se construyó la interfaz sobre el backend existente. No cambia
> requisitos, reglas de negocio ni la arquitectura aprobada. El único cambio de
> backend es el servicio de archivos estáticos del mismo origen (TD-F02), sin
> lógica de negocio nueva.

## 1. Decisiones

| ID | Decisión | Motivo | Consecuencia | Estado |
|---|---|---|---|---|
| TD-F01 | HTML, CSS y JavaScript estático con módulos ES, sin framework, sin build y sin dependencias | Cumple TD-09 y el principio de cero dependencias | Se sirve tal cual; no hay transpilación ni empaquetado | Provisional |
| TD-F02 | El backend sirve el frontend desde el mismo origen que `/api/v1` | Evita CORS y conserva la cookie `SameSite=Strict` y el CSRF sin relajarlos | Nuevo `interfaces/static_files.py` y ruteo estático en `server.py`; la API no cambia | Provisional |
| TD-F03 | Enrutador por hash (`#/contracts`, `#/contracts/:id`, `#/users`, `#/login`) | Funciona con archivos estáticos y conserva Atrás/Adelante | Rutas en `js/app.js`; no hay rutas en el servidor | Provisional |
| TD-F04 | Cliente API único (`js/api.js`) con `ApiError` y token CSRF en memoria | Centraliza errores, cabeceras y el manejo de 401 | Las vistas no llaman a `fetch` directamente | Provisional |
| TD-F05 | Estado de sesión solo en memoria; sin `localStorage`, `sessionStorage` ni cookies legibles por JavaScript | Reduce el robo de tokens y la persistencia indebida | Al recargar se consulta `/auth/me` | Provisional |
| TD-F06 | Construcción de DOM con `createElement` y `textContent`; prohibido `innerHTML`, `eval` y estilos en línea | Evita inyección de HTML y facilita la CSP | Todo el texto se escapa por construcción | Provisional |
| TD-F07 | `js/permissions.js` replica los permisos para ocultar acciones; el backend sigue siendo la autoridad | Mejora la experiencia sin duplicar la decisión de seguridad | Un 403 se muestra como error; nunca se concede acceso local | Provisional |
| TD-F08 | Modales y confirmaciones propios, con foco, Escape y guardia de resolución única | La confirmación anterior podía resolver `false` antes de la acción | `confirmDialog` resuelve una sola vez; acciones sensibles funcionan | Provisional |
| TD-F09 | La pestaña activa del contrato se conserva al recargar la vista tras una acción | Evita volver al resumen tras crear, enviar o decidir | Estado de pestaña en memoria por contrato | Provisional |
| TD-F10 | Sin recursos externos: ni CDN, fuentes, analítica ni telemetría | Entorno local y protección de datos | La CSP solo permite `'self'` | Provisional |
| TD-F11 | Servicio estático con lista blanca de extensiones, sin listado de directorios y con protección de rutas | Evita exponer archivos ajenos al frontend | `.env`, bases y fuentes quedan fuera; ruta inválida responde 404 | Provisional |
| TD-F12 | Cabeceras de seguridad en estáticos: CSP, `nosniff`, `no-referrer`, `DENY`, `no-store` | Reduce XSS, sniffing, fuga de referer y caché de contenido sensible | `no-store` también evita activos obsoletos; sin caché no hay optimización | Provisional |
| TD-F13 | Solo `GET` y `HEAD` para estáticos; el resto responde 405 | Mantiene el servicio de solo lectura | No se aceptan escrituras por la ruta estática | Provisional |
| TD-F14 | El frontend se sirve solo si la carpeta existe; si no, se mantiene la API | No rompe despliegues sin interfaz | Aviso en el registro y API operativa | Provisional |

## 2. Cambio de backend asociado

| Archivo | Cambio | Impacto |
|---|---|---|
| `interfaces/static_files.py` | Nuevo servicio de archivos con lista blanca, rutas seguras y cabeceras | Ninguno sobre la lógica de negocio |
| `interfaces/server.py` | Ruteo de rutas no `/api/` a estáticos y soporte de `HEAD` | La API conserva su comportamiento y sus respuestas JSON |
| `config.py` | `DEFAULT_FRONTEND_DIR`, `frontend_dir` y `CONTRATOTECH_FRONTEND_DIR` | Configuración opcional; valor por defecto dentro del proyecto |
| `run_server.py` | Sirve `frontend/` si existe y avisa si no | Arranque local sin pasos adicionales |
| `tests/test_static.py` | 8 pruebas del servicio estático | Cobertura de regresión |

No se añadieron endpoints, permisos, validaciones ni reglas de negocio.

## 3. Verificación

| Comprobación | Resultado |
|---|---|
| Suite completa | **115 pruebas, 115 OK** (30,316 s) |
| Pruebas estáticas | 8/8 OK |
| Sintaxis JavaScript | `node --check` sin errores en todos los módulos |
| Flujo manual en navegador | Contrato con miembros, versión, activación, entregable, envío, rechazo, reenvío y aceptación |
| Permisos | AC-02 y AC-03 sin acceso a usuarios; acciones administrativas ocultas |
| Sesión expirada | 401 real tras revocar sesiones en base temporal; vuelta al login con aviso |
| Acceso directo a `#/users` como AC-02 | Mensaje de denegación, sin error técnico |

## 4. Pendientes de aprobación

1. Confirmar si se admite caché de estáticos en producción o se mantiene `no-store`.
2. Decidir si el frontend debe incluir adjuntos, notificaciones y checklist por criterio.
3. Resolver el modelo de organizaciones antes de producción (heredado de VP2-03/VP3-02).
4. Aprobar el paso a producción, hoy no autorizado.
5. Reintentar las revisiones independientes de Tester, Seguridad y Auditor.

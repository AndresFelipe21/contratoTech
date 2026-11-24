# Verificación técnica provisional — Módulo 1 (Identidad y acceso)

| Campo | Valor |
|---|---|
| Proyecto | ContratoTech |
| Documento | Verificación técnica provisional del módulo 1 |
| Versión | 0.1 |
| Fecha | 22 de noviembre de 2026 |
| Autor | Agente Orquestador |
| Estado | **Provisional. NO sustituye Tester, Seguridad ni Auditoría independientes.** |
| Objeto | `proyectos/proyecto_actual/backend/` (módulo identidad) |

> Las revisiones independientes de Tester, Seguridad y Auditor **no pudieron ejecutarse**: los tres agentes fallaron por límite de uso del proveedor. Este documento registra lo que el orquestador pudo verificar por lectura de código y la ejecución de pruebas ya realizada. **No se simulan revisiones independientes.**

## 1. Pruebas ejecutadas

| Comprobación | Comando | Resultado |
|---|---|---|
| Suite completa | `python -m unittest discover -s proyectos/proyecto_actual/tests -v` | **47 pruebas, 47 OK**, 6,286 s |
| Integridad del código | Lectura de los 18 archivos del backend | Sin errores de sintaxis visibles |
| Cobertura funcional | Login, logout, me, usuarios, RBAC, CSRF, bloqueo, bitácora | Cubierta por la suite |

El resultado de la suite fue verificado por el orquestador, no solo reportado por el Desarrollador.

## 2. Revisión de seguridad provisional

| ID | Severidad | Hallazgo | Evidencia | Recomendación |
|---|---|---|---|---|
| VP-S-01 | **Alta** | **Login CSRF:** `/auth/login` no exige CSRF ni valida `Origin`/`Referer`. Un sitio externo podría autenticar a la víctima en una cuenta del atacante. | `interfaces/http_api.py` `_login` (líneas 160-172) | Validar `Origin`/`Referer` contra el host permitido o emitir un token CSRF previo al login. |
| VP-S-02 | Media | **Bloqueo como denegación de servicio y enumeración:** 5 intentos bloquean cualquier cuenta conocida; el 429 revela su existencia. | `application/auth_service.py` líneas 138-146 y 189-190 | Limitar por IP y por cuenta; respuesta genérica; alerta de bloqueo. |
| VP-S-03 | Media | **Sin límite por IP ni tiempo de espera de solicitud:** fuerza bruta distribuida y slowloris posible. | `interfaces/server.py` (sin timeouts ni rate limit) | Añadir `timeout` de socket y limitador por IP en el proxy o en la app. |
| VP-S-04 | Media | **Sin protección del último administrador:** un AC-01 puede deshabilitar o degradar al último AC-01 y dejar el sistema sin administración. | `application/user_service.py` `update_user` | Impedir que quede cero administradores activos. |
| VP-S-05 | Media | **Cadena de auditoría no verificada en operación:** existe `verify_chain`, pero no se ejecuta ni se expone. | `infrastructure/repositories.py` líneas 301-320 | Verificación periódica y alerta si la cadena se rompe. |
| VP-S-06 | Baja | Sesiones expiradas no se purgan; la tabla crece sin límite. | `migrations/001_identity.sql` | Tarea de limpieza y retención. |
| VP-S-07 | Baja | `Secure` se decide por el host configurado, no por la solicitud; detrás de proxy puede quedar desactivado. | `config.py` `secure_cookie_enabled` | Forzar `Secure` en producción y confiar en proxy solo si está declarado. |
| VP-S-08 | Baja | Sin `HSTS`, `CSP` ni `X-Frame-Options`; `Server` revela versión. | `interfaces/server.py`, `http_api.py` | Añadir cabeceras en el proxy y minimizar `Server`. |
| VP-S-09 | Baja | `dummy_verify` usa las iteraciones configuradas, no las del usuario; la diferencia de tiempo puede filtrar información. | `infrastructure/security.py` líneas 61-69 | Usar una iteración de referencia estable o la del usuario cuando exista. |

**Lo correcto verificado:** PBKDF2-SHA256 600.000 con sal de 16 bytes; comparación en tiempo constante; token de sesión de 32 bytes con solo SHA-256 en BD; cookies `HttpOnly` y `SameSite=Strict`; CSRF en escrituras autenticadas; consultas parametrizadas; `public_dict` sin hash ni sal; errores genéricos; bitácora append-only con triggers y hash encadenado; revocación de sesiones al cambiar rol o estado; prohibición de autoasignación.

## 3. Revisión de coherencia documental

| ID | Severidad | Hallazgo | Evidencia | Recomendación |
|---|---|---|---|---|
| VP-A-01 | Media | La arquitectura declara SQLite en modo WAL, pero el código no activa `journal_mode=WAL`. | `resultados/arquitectura/arquitectura_tecnica_v0.1.md` §1; `infrastructure/db.py` `_open` | Activar WAL o corregir la arquitectura. |
| VP-A-02 | Baja | El informe del Desarrollador dice que solo añadió archivos, pero también modificó `.gitignore`. | `.gitignore`; informe del Desarrollador | Corregir la declaración o registrar el cambio. |
| VP-A-03 | Media | No existen informes independientes de Tester, Seguridad ni Auditor para este módulo. | `resultados/pruebas/` y `resultados/auditorias/` | Reintentar cuando el proveedor lo permita. |
| VP-A-04 | Baja | La migración se aplica con `executescript` sin transacción; un fallo intermedio deja esquema parcial. | `infrastructure/db.py` `_apply_script` | Documentar la idempotencia o envolver en transacción. |
| VP-A-05 | Baja | No hay limpieza de `sessions` ni política de retención de bitácora (DP-11). | Esquema y código | Definir retención antes de producción. |

**Coherencia correcta:** trazabilidad RF-01/RF-02/RN-11/DP-25 en docstring, código y pruebas; no se creó registro de aprobación; la v0.1 y la v0.2 no se modificaron; no se avanzó a otros módulos; las 26 decisiones no se reinterpretaron.

## 4. Resultado

| Dimensión | Resultado |
|---|---|
| Pruebas funcionales | **CONFORME** (47/47) |
| Seguridad | **NO CONFORME provisional** (1 alto, 3 medios, 5 bajos) |
| Coherencia documental | **NO CONFORME provisional** (2 medios, 3 bajos) |
| Revisiones independientes | **NO VERIFICABLE** (límite del proveedor) |

**El módulo 1 no puede declararse estable todavía.** Debe corregirse VP-S-01 antes de continuar, y es recomendable corregir VP-S-02, VP-S-04 y VP-A-01 en la misma iteración.

## 5. Próximos pasos

1. Corregir VP-S-01 (login CSRF) y VP-S-04 (último administrador).
2. Añadir límite por IP y timeouts (VP-S-02/03).
3. Activar WAL o corregir la arquitectura (VP-A-01).
4. Repetir la suite de pruebas.
5. Reintentar Tester, Seguridad y Auditor independientes.
6. Solo entonces iniciar el módulo 2 (expediente y versiones).

**Fin del informe provisional.**

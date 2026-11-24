# Arquitectura técnica de ContratoTech — v0.1 (provisional)

| Campo | Valor |
|---|---|
| Proyecto | ContratoTech |
| Documento | Arquitectura técnica y stack del MVP |
| Versión | 0.1 |
| Fecha | 22 de noviembre de 2026 |
| Autor | Agente Orquestador |
| Estado | **Aprobada por el usuario el 23/11/2026 como base del MVP** (acta `resultados/aprobaciones/acta_aprobacion_definitiva_v1.1.md`). |
| Base | Propuesta funcional v0.2 (NO CONFORME) y 26 decisiones aprobadas |

> Documento provisional amparado por `resultados/aprobaciones/autorizacion_desarrollo_provisional_2026-11-22.md`. No sustituye la aprobación de arquitectura.

## 1. Stack propuesto

| Capa | Tecnología | Motivo |
|---|---|---|
| Lenguaje | Python 3.14 | Disponible; sin instalaciones |
| Servidor HTTP | `http.server` + `wsgiref` (stdlib) | Cero dependencias |
| Base de datos | SQLite 3.50 (stdlib) | Transaccional, embebida, suficiente para MVP |
| Hash de contraseñas | `hashlib.pbkdf2_hmac` SHA-256, 600.000 iteraciones | Stdlib, resistente a fuerza bruta |
| Sesiones | Token opaco de 256 bits, hash SHA-256 en BD | Sin estado en el token |
| Frontend | HTML/CSS/JS estático, sin framework ni build | Cero dependencias |
| Pruebas | `unittest` (stdlib) | Cero dependencias |
| Despliegue | Local; TLS en proxy inverso | No se publica en esta fase |

**Restricción respetada:** no se instala ninguna dependencia externa.

## 2. Estilo arquitectónico

**Monolito modular** con capas:

```
interfaces/http  ->  application (casos de uso)  ->  domain  ->  infrastructure (SQLite)
```

- `domain`: entidades, reglas y permisos puros, sin I/O.
- `application`: casos de uso y transacciones.
- `infrastructure`: repositorios SQLite, hash, reloj, IDs.
- `interfaces/http`: rutas, validación de entrada, cookies y CSRF.

Cada módulo funcional es un paquete independiente con su repositorio y sus casos de uso. Los módulos se comunican por interfaces, no por tablas ajenas.

## 3. Módulos y orden de construcción

| Orden | Módulo | Funcionalidades | Estado |
|---|---|---|---|
| 1 | Identidad y acceso | F-01, F-02, F-22.1 | **En construcción** |
| 2 | Expediente y versiones | F-03, F-04 | Pendiente |
| 3 | Alcance y entregas | F-05, F-06, F-07 | Pendiente |
| 4 | Cambios | F-08, F-09 | Pendiente |
| 5 | Pagos | F-10, F-11 | Pendiente |
| 6 | PI y datos personales | F-12, F-13 | Pendiente |
| 7 | Obligaciones y cierre | F-14 | Pendiente |
| 8 | Evidencia y auditoría | F-19 | Pendiente |
| 9 | Panel y búsqueda | F-15 | Pendiente |

## 4. Módulo 1 — Identidad y acceso

### 4.1 Alcance

- Usuarios con rol AC-01 a AC-04 y estado activo/bloqueado.
- Inicio y cierre de sesión.
- Sesiones con expiración por inactividad y absoluta.
- Bloqueo temporal por intentos fallidos.
- Verificación de permisos por rol y por objeto.
- Bitácora de eventos de identidad.
- Endpoints administrativos de usuarios (crear, listar, cambiar rol/estado).

### 4.2 Fuera de alcance del módulo 1

- Recuperación de contraseña, MFA, firma electrónica.
- Contratos, pagos, documentos y exportación.
- Interfaz web completa (solo endpoints y página mínima de salud).

### 4.3 Modelo de datos

| Tabla | Campos principales |
|---|---|
| `users` | id, email único, display_name, password_hash, password_salt, role, status, failed_attempts, locked_until, created_at, updated_at |
| `sessions` | id, user_id, token_hash, created_at, last_seen_at, idle_expires_at, absolute_expires_at, ip, user_agent, revoked_at |
| `audit_log` | id, occurred_at, actor_user_id, action, object_type, object_id, result, metadata_json, prev_hash, entry_hash |

`audit_log` es append-only: triggers impiden UPDATE y DELETE.

### 4.4 Endpoints

| Método | Ruta | Permiso |
|---|---|---|
| GET | `/api/v1/health` | Público |
| POST | `/api/v1/auth/login` | Público |
| POST | `/api/v1/auth/logout` | Autenticado |
| GET | `/api/v1/auth/me` | Autenticado |
| POST | `/api/v1/users` | AC-01 |
| GET | `/api/v1/users` | AC-01 |
| PATCH | `/api/v1/users/{id}` | AC-01 |

### 4.5 Controles de seguridad del módulo

- Contraseña: mínimo 12 caracteres, PBKDF2-SHA256 600.000 iteraciones, sal de 16 bytes.
- Comparación en tiempo constante.
- Token de sesión: 32 bytes aleatorios; se guarda solo su hash.
- Cookie `HttpOnly`, `SameSite=Strict`, `Secure` configurable (activo fuera de localhost).
- Inactividad 30 min; duración absoluta 8 h.
- 5 intentos fallidos → bloqueo 15 min.
- Mensajes de error genéricos (sin enumeración de usuarios).
- CSRF obligatorio en métodos de escritura.
- Auditoría de login, logout, alta y cambio de usuario.
- Sin autoasignación de rol: un administrador no puede elevarse a sí mismo.

## 5. Decisiones técnicas provisionales

| ID | Decisión | Motivo | Consecuencia | Estado |
|---|---|---|---|---|
| TD-01 | Python stdlib + SQLite | Restricción de no instalar | Menor ecosistema; suficiente para MVP | Provisional |
| TD-02 | Monolito modular | Simplicidad y trazabilidad | Escalado vertical primero | Provisional |
| TD-03 | Token opaco hasheado | Evita robo de sesión desde BD | Requiere consulta por hash | Provisional |
| TD-04 | PBKDF2 600k | Estándar disponible en stdlib | Coste de login medible | Provisional |
| TD-05 | RBAC + permiso por objeto | AF-05 y DP-04 | Requiere verificación en cada caso de uso | Provisional |
| TD-06 | Bitácora append-only con hash encadenado | Evidencia e integridad | Sin borrado ni edición | Provisional |
| TD-07 | Migraciones SQL numeradas y solo avance | Evitar pérdida de datos | Sin rollback automático | Provisional |
| TD-08 | API JSON `/api/v1` | Contrato estable | Versionado explícito | Provisional |
| TD-09 | Frontend estático sin framework | Cero dependencias | Menos interactividad inicial | Provisional |
| TD-10 | Valores DP-25 estrictos | Decisión del usuario | Más fricción de uso | Provisional |
| TD-11 | Sin autoaprobación a nivel de aplicación | AF-05/RSF-01 | Debe replicarse en cada módulo | Provisional |
| TD-12 | TLS en proxy inverso | No implementar TLS en app | Requiere infraestructura externa | Provisional |

## 6. Trazabilidad del módulo 1

| Requisito | Implementación | Prueba |
|---|---|---|
| RF-01 | Login, logout, sesión | `tests/test_auth.py` |
| RF-02 | Roles y permisos | `tests/test_rbac.py` |
| RN-11 | Prohibición de autoasignación | `tests/test_users.py` |
| DP-25 | Sesión, intentos, bloqueo | `tests/test_auth.py` |

## 7. Riesgos y pendientes

1. La propuesta funcional v0.2 es NO CONFORME; el alcance puede cambiar.
2. No hay arquitectura aprobada.
3. SQLite limita concurrencia; revisar antes de producción.
4. Sin TLS propio; obligatorio proxy inverso.
5. MFA y recuperación de contraseña quedan para una iteración posterior.
6. Cualquier cambio de alcance requiere autorización del usuario.

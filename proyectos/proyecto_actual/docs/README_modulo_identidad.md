# Módulo 1 — Identidad y acceso (aprobado como base del MVP)

> Implementación **aprobada como base del MVP** por el acta
> `resultados/aprobaciones/acta_aprobacion_definitiva_v1.1.md` (23/11/2026).
> La aprobación es de base, no de producción. Trazabilidad: F-01, F-02, F-22.1,
> RF-01, RF-02, RN-11, DP-25.

## 1. Alcance implementado

- Usuarios con rol AC-01 a AC-04 y estado `active`/`disabled`.
- Login, registro público (`AC-02`/`AC-03`), logout y consulta de sesión actual.
- Contraseña mínima de 6 caracteres (hash PBKDF2-HMAC-SHA256).
- Sesiones con token opaco de 32 bytes (solo se guarda su SHA-256), 30 min de
  inactividad y 8 h absolutas.
- Bloqueo de 15 min tras 5 intentos fallidos, con mensajes genéricos.
- RBAC por rol y por objeto: `users:create`, `users:read`, `users:update` solo AC-01.
- Prohibición de autoasignación de rol/estado (RN-11).
- CSRF obligatorio en `POST`/`PATCH` autenticados (`X-CSRF-Token`).
- Bitácora append-only con hash encadenado y triggers SQL.
- Migración `001_identity.sql` (solo avance).

Fuera de alcance en esta entrega: MFA para roles privilegiados (DP-25),
recuperación de contraseña, TLS propio, interfaz web, membresías por contrato.

## 2. Estructura

```
backend/
  run_server.py                 # arranque, migraciones y alta local de usuarios
  contrato_tech/
    config.py                   # parámetros por entorno y valores de seguridad
    bootstrap.py                # raíz de composición
    domain/identity.py          # entidades, roles, permisos, validaciones, errores
    application/auth_service.py # login, sesión, logout
    application/user_service.py # alta, listado y cambio de rol/estado
    application/authorization.py# autorización y registro de denegaciones
    infrastructure/db.py        # conexiones y migraciones
    infrastructure/repositories.py
    infrastructure/security.py  # PBKDF2, tokens, CSRF
    infrastructure/clock.py
    interfaces/http_api.py      # rutas, CSRF, cookies, errores
    interfaces/server.py        # http.server en localhost
    migrations/001_identity.sql
tests/                          # unittest, sin dependencias
```

## 3. Ejecución

```powershell
cd proyectos/proyecto_actual/backend
python run_server.py --migrate
$env:CONTRATOTECH_BOOTSTRAP_PASSWORD = "<contraseña local>"
python run_server.py --create-user --email admin@local.test --name "Admin" --role AC-01
python run_server.py            # http://127.0.0.1:8080
```

Variables: `CONTRATOTECH_HOST`, `CONTRATOTECH_PORT`, `CONTRATOTECH_DB_PATH`,
`CONTRATOTECH_DATABASE_URL` (o `DATABASE_URL` para Supabase/PostgreSQL),
`CONTRATOTECH_SECURE_COOKIE` (1/0). La contraseña no se acepta por argumento.

Para conectar con Supabase PostgreSQL (conservando la API `/api/v1`), instala las dependencias opcionales y define la cadena de conexión por variable de entorno local:

```powershell
pip install -r proyectos/proyecto_actual/backend/requirements.txt
$env:CONTRATOTECH_DATABASE_URL = "postgresql://..."
python run_server.py
```

Pruebas (desde la raíz del proyecto):

```powershell
python -m unittest discover -s proyectos/proyecto_actual/tests -v
```

## 4. API (`/api/v1`)

| Método | Ruta | Acceso |
|---|---|---|
| GET | `/health` | Público |
| POST | `/auth/login` | Público |
| POST | `/auth/register` | Público (solo `AC-02`/`AC-03`) |
| POST | `/auth/logout` | Sesión + CSRF |
| GET | `/auth/me` | Sesión |
| POST | `/users` | AC-01 + CSRF |
| GET | `/users` | AC-01 |
| PATCH | `/users/{id}` | AC-01 + CSRF |

Errores: `{"error":{"code","message"}}` con 400, 401, 403, 404, 409, 422, 429.
Se añaden 405 (método no permitido) y 500 (error interno genérico).

## 5. Decisiones técnicas del módulo

- Reloj inyectable (`now`) para probar expiraciones sin esperar.
- Iteraciones PBKDF2 guardadas por usuario para permitir rotación futura.
- Una transacción por caso de uso: el cambio y su entrada de bitácora se
  confirman juntos.
- CSRF derivado de `SHA-256("csrf:" + token)`; no se almacena.
- El correo se normaliza (NFKC, minúsculas) y la bitácora guarda solo una huella
  no reversible del correo en intentos con usuario desconocido.
- Cambiar rol o estado revoca todas las sesiones del usuario (DP-25).

## 6. Pendientes y riesgos

- MFA privilegiado (DP-25), recuperación de contraseña y TLS: no implementados.
- El bloqueo responde 429 y puede revelar que la cuenta existe (riesgo residual).
- No hay límite de intentos por IP ni protección contra fuerza bruta distribuida.
- Sin verificación periódica de la cadena de bitácora ni endpoint de auditoría.
- No se impide dejar el sistema sin administradores activos: **corregido (VP-S-04)**; el cambio se rechaza con 409 si quedarían cero administradores activos.
- Sin purga de sesiones expiradas ni política de retención de bitácora (DP-11).
- Validación de correo pragmática (no RFC 5322 completo); sin IDN.
- SQLite serializa escrituras; revisar concurrencia antes de producción.
- Pendiente revisión independiente de Tester, Seguridad y Auditor.

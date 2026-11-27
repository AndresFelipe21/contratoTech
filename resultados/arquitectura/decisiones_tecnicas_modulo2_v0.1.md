# Decisiones técnicas — módulo 2 y correcciones del módulo 1 (v0.1, provisional)

| Campo | Valor |
|---|---|
| Proyecto | ContratoTech |
| Documento | Decisiones técnicas nuevas de la iteración |
| Versión | 0.1 |
| Fecha | 22 de noviembre de 2026 |
| Estado | **Aprobadas por el usuario el 23/11/2026 como base del MVP** (acta `resultados/aprobaciones/acta_aprobacion_definitiva_v1.1.md`). |

> Registra decisiones tomadas para implementar el módulo 2 y corregir los
> hallazgos VP-S-01, VP-S-04 y VP-A-01. No modifica requisitos ni la
> arquitectura v0.1.

## 1. Correcciones del módulo 1

| ID | Hallazgo | Decisión | Consecuencia |
|---|---|---|---|
| DM1-01 | VP-S-01 (Alta) | `POST /auth/login` valida `Origin` y, si falta, `Referer` contra un conjunto de orígenes: `host`/`puerto` configurados, alias de loopback y `CONTRATOTECH_ALLOWED_ORIGINS`. Origen ausente se permite. | Un sitio externo no puede iniciar sesión en nombre de la víctima. Residual: clientes no navegador sin cabeceras; detrás de proxy hay que declarar el origen público. |
| DM1-02 | VP-S-04 (Media) | La comprobación del último administrador activo se ejecuta **dentro** de la transacción de `update_user`; si el cambio deja cero administradores activos responde 409 `last_admin_protected`. | Cubre también la carrera entre dos administradores que se degradan a la vez. RN-11 ya impedía la autoasignación. |
| DM1-03 | VP-A-01 (Media) | `PRAGMA journal_mode=WAL` en cada conexión; si el modo no queda en `wal`, la apertura falla. | Coincide con la arquitectura declarada. Lectores concurrentes con un escritor; los archivos `-wal`/`-shm` acompañan a la base. |

## 2. Decisiones del módulo 2

| ID | Decisión | Motivo | Consecuencia | Estado |
|---|---|---|---|---|
| DM2-01 | `current_version_number = 0` significa "sin versión activa"; la versión 1 nace en borrador | RF-05/RN-01: crear no equivale a aprobar | Los clientes deben tratar 0 como estado inicial; `has_active_version` lo expone | Provisional |
| DM2-02 | Versiones y eventos append-only por triggers; la versión vigente es un puntero en `contracts` | Evita reescribir historia y mantiene una sola vigente | No se puede corregir una versión: se crea otra | Provisional |
| DM2-03 | El estado `active` del contrato solo se alcanza activando una versión; `closed` es terminal | Impide marcar vigencia sin versión y cerrar con cambios posteriores | `PATCH status` acepta `closed` (y `draft` sin versión activa) | Provisional |
| DM2-04 | El creador AC-02/AC-03 se agrega como miembro automático | Sin membresía no podría leer el contrato que creó | El alta devuelve la membresía implícita | Provisional |
| DM2-05 | La falta de membresía responde 403 (no 404) | Permite auditar la denegación y es coherente con CA-RF-02 | Revela la existencia del contrato a un usuario autenticado | Provisional |
| DM2-06 | AC-03 no crea contratos (según instrucción de esta iteración) | Alcance autorizado | Diverge de la matriz O-01, que le concede "C"; requiere confirmación | **Pendiente de aprobación** |
| DM2-07 | `change_reason` mínimo de 10 caracteres; título 3–200; alcance 10–5 000; contenido ≤ 32 KiB | Evita versiones sin justificación y cuerpos abusivos | Mensajes 422 explícitos | Provisional |
| DM2-08 | Código `CT-AAAA-NNNN` con secuencia por año calculada en `BEGIN IMMEDIATE` | Correlativo sin huecos por concurrencia | Máximo 9 999 por año (`code_exhausted`) | Provisional |
| DM2-09 | El contenido se guarda canonizado (claves ordenadas) y se devuelve como objeto | Comparaciones estables y sin dependencia del orden del cliente | Se pierden claves duplicadas y el orden original | Provisional |
| DM2-10 | Eventos de versión en tabla propia, además de la bitácora general | Historial legible por contrato sin recorrer la cadena | Duplicidad controlada entre `contract_version_events` y `audit_log` | Provisional |
| DM2-11 | `GET /health` informa `modules` y versión `0.2-provisional` | Refleja dos módulos activos | Cambia el cuerpo de salud (antes `module`) | Provisional |
| DM2-12 | `Api` acepta `contracts` opcional | Composiciones parciales de pruebas del módulo 1 sin tocar su suite | Las rutas de contrato responden 404 si no se inyecta el servicio | Provisional |
| DM2-13 | La membresía la fija el creador con cualquier usuario activo | No existe todavía modelo de organizaciones | Riesgo de acceso cruzado entre clientes si se añade un miembro ajeno; requiere aprobación | **Pendiente de aprobación** |

## 3. Verificación

| Comprobación | Resultado |
|---|---|
| `python -m unittest discover -s proyectos/proyecto_actual/tests -v` | 80 pruebas, 80 OK |
| Suite previa del módulo 1 | 47/47 sin cambios |
| WAL | `PRAGMA journal_mode` = `wal` en conexión nueva |
| Inmutabilidad | UPDATE/DELETE sobre `contract_versions` abortan por trigger |

## 4. Pendientes de aprobación

1. ~~DM2-06: confirmar si AC-03 puede crear contratos.~~ **Resuelto por decisión
   del usuario del 22/11/2026: AC-03 puede crear contratos** (ver DM2-14).
2. DM2-05: decidir si se prefiere 404 para no revelar existencia.
3. `proyectos/proyecto_actual/docs/README_modulo_identidad.md` §6 ya refleja la
   protección del último administrador (corregido en esta iteración).
4. VP-S-02, VP-S-03, VP-S-05 y VP-A-05 siguen abiertos (fuera de esta iteración).

## 5. Adenda — 23 de noviembre de 2026

| ID | Decisión | Motivo | Consecuencia | Estado |
|---|---|---|---|---|
| DM2-14 | AC-03 (Desarrollador) puede crear contratos | Decisión expresa del usuario del 22/11/2026, alineada con la matriz O-01 | `can_create_contract` incluye `Role.DEVELOPER`; el creador AC-03 entra como miembro `developer` | **Aprobada por el usuario** |
| DM2-15 | Activación con control optimista (`WHERE current_version_number = ?`) | VP2-01: dos activaciones concurrentes podían intercalarse | Si la vigente cambió, 409 `activation_conflict` y rollback de eventos | Provisional (corrige VP2-01) |

Verificación de la adenda: 107 pruebas OK, incluidas `test_desarrollador_crea_contrato`
y `test_conflicto_de_activacion_concurrente`.

## 6. Adenda — 25 de noviembre de 2026

| ID | Decisión | Motivo | Consecuencia | Estado |
|---|---|---|---|---|
| DM2-16 | Cláusulas y condiciones estructuradas dentro de `content.clauses` de cada versión: `key` opcional, `type` (`clause`/`condition`), `title`, `text`, `required`; el orden es la posición en la lista | El alcance aprobado pide cláusulas por versión sin biblioteca legal nueva; reutilizar `content_json` evita migración y conserva la inmutabilidad | El backend valida y normaliza la lista; los contenidos heredados con solo `sections` siguen siendo válidos y el frontend los convierte al crear una nueva versión | Provisional |
| DM2-17 | `detect_abusive_clause_warnings` analiza `clauses` además de `sections` | La detección legal del módulo 4 no debía quedar ciega ante el nuevo formato | Las advertencias usan `key` o, en su defecto, `title` como referencia | Provisional |
| DM2-18 | Corrección de `legal_service`: `ContractRepository.get` y `member_role` en lugar de métodos inexistentes | `GET /contracts/{id}/legal-check` y la firma electrónica respondían 500 por `get_by_id`/`member_role` ausentes | Se añade `member_role` al repositorio y se corrigen las cuatro llamadas | Provisional (corrige defecto detectado al probar cláusulas) |

Verificación de la adenda: `tests/test_clauses.py` 7/7 OK; suite completa 136/142
con 6 fallos ajenos (helpers ausentes en pruebas del módulo 4 y aserción de
borrado anterior a la migración 004). Verificación manual en navegador sobre base
temporal: alta, renderizado, nueva versión y conservación de la versión anterior.

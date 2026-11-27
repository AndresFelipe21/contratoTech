# Módulo 2 — Expediente y versiones (aprobado como base del MVP)

> Implementación **aprobada como base del MVP** por el acta
> `resultados/aprobaciones/acta_aprobacion_definitiva_v1.1.md` (23/11/2026).
> La aprobación es de base, no de producción. Trazabilidad: F-03, F-04, RF-03,
> RF-04, RF-05, RN-01, RN-02.

## 1. Alcance implementado

- Alta de contrato con partes, miembros y **versión 1 en borrador** (sin activar).
- Código correlativo por año `CT-AAAA-NNNN`, generado dentro de la transacción.
- Versiones **append-only**: nunca se editan ni se borran (triggers SQL).
- Activación de versión con eventos `activated`/`superseded`; solo una vigente.
- Consulta paginada de contratos accesibles, con aislamiento por membresía.
- Cierre por estado (`closed`); eliminación permitida únicamente en estado `draft` sin entregables (`DELETE /contracts/{id}`).
- Catálogo base de cláusulas y condiciones (`GET /contracts/clauses`).
- Cláusulas y condiciones estructuradas dentro de cada versión (`content.clauses`):
  tipo (`clause`/`condition`), título, texto, obligatoria y orden por posición.
  Los contenidos heredados basados solo en `sections` siguen siendo válidos.
- Auditoría de alta, cambio de metadatos, eliminación de borrador, nueva versión y activación; toda
  denegación por objeto se registra como `access_denied`.

Fuera de alcance en esta entrega: edición de partes tras el alta, firma simple (DP-19),
comparación de versiones y gestión de membresías por endpoint.

## 2. Estructura

```
backend/contrato_tech/
  domain/contracts.py                    # entidades, permisos, validaciones
  application/contract_service.py        # casos de uso y transacciones
  infrastructure/contract_repositories.py# SQLite del expediente
  migrations/002_contracts.sql           # solo avance
tests/test_contracts.py                  # pruebas del módulo
tests/test_clauses.py                    # cláusulas y condiciones estructuradas
tests/test_hardening.py                  # VP-S-01, VP-S-04, VP-A-01
```

## 3. Migración `002_contracts.sql`

| Tabla | Contenido |
|---|---|
| `contracts` | id, code único, title, status (draft/active/closed), current_version_number, created_by, created_at, updated_at |
| `contract_parties` | id, contract_id, party_type (client/developer), legal_name, tax_id, representative, email, user_id; único por contrato + tipo + nombre |
| `contract_members` | contract_id + user_id (PK compuesta), member_role (client/developer/reviewer) |
| `contract_versions` | id, contract_id, version_number, title, scope_summary, content_json, change_reason, created_by, created_at; único por contrato + versión |
| `contract_version_events` | id, contract_id, version_number, event_type (created/activated/superseded), actor_user_id, occurred_at |

Triggers: `contract_versions` y `contract_version_events` rechazan UPDATE y
DELETE; `contracts` rechaza DELETE. La versión vigente se lee de
`contracts.current_version_number` (0 = ninguna activa) y nunca se modifica una
versión ya creada. SQLite opera en `journal_mode=WAL` desde el módulo 1.

## 4. Reglas implementadas

1. Crear contrato exige ≥ 2 partes, con al menos un cliente y un desarrollador,
   sin duplicados por tipo y razón social; genera la versión 1 en borrador y el
   evento `created`.
2. `POST /versions` copia título, alcance y contenido de la versión vigente o,
   si no hay activa, del último borrador; `change_reason` es obligatorio
   (10–2 000 caracteres) y se puede sobrescribir título, alcance o contenido.
3. `POST /versions/{n}/activate` fija `current_version_number`, pasa el
   contrato a `active`, registra `superseded` de la anterior (si existía) y
   `activated` de la nueva. Activar la vigente devuelve 409. La actualización
   usa control optimista (`WHERE current_version_number = <leída>`): si otra
   activación cambió la vigente, responde 409 `activation_conflict`.
4. Un contrato `closed` rechaza cambios, versiones y activaciones (409).
5. `PATCH` solo admite `title` y `status`; `active` solo se alcanza activando
   una versión y no se vuelve a `draft` con una versión activa.
6. Si `content.clauses` está presente, se valida y normaliza: máximo 100
   elementos; `type` ∈ {`clause`, `condition`}; título 3–200 caracteres; texto
   1–5 000 caracteres con saltos de línea; `required` booleano; `key` opcional
   (minúsculas, dígitos o `_`, sin duplicados). El orden contractual es la
   posición en la lista. Un contenido con solo `sections` conserva el
   comportamiento anterior.

## 5. Permisos (por rol y por membresía)

| Acción | AC-01 | AC-02 | AC-03 | AC-04 |
|---|---|---|---|---|
| Crear contrato | Sí | Sí | Sí | No |
| Leer contrato y versiones | Todos | Solo miembro | Solo miembro | Solo miembro |
| Actualizar metadatos | Todos | Solo miembro | No | No |
| Crear versión | Todos | Solo miembro | Solo miembro | No |
| Activar versión | Todos | Solo miembro | No | No |

El creador AC-02/AC-03 queda como miembro automático (`client`/`developer`).
AC-01 no requiere membresía. Denegar siempre responde 403 y deja entrada
`access_denied` con `reason` = `not_member` o `role_not_allowed`.

## 6. API (`/api/v1`)

| Método | Ruta | Acceso |
|---|---|---|
| POST | `/contracts` | AC-01, AC-02, AC-03 + CSRF |
| GET | `/contracts/clauses` | Autenticado |
| GET | `/contracts?limit&offset` | Autenticado (filtra por membresía) |
| GET | `/contracts/{id}` | Miembro o AC-01 |
| PATCH | `/contracts/{id}` | AC-01 o AC-02 miembro + CSRF |
| DELETE | `/contracts/{id}` | AC-01 o AC-02 miembro + CSRF (solo `draft` sin entregables) |
| POST | `/contracts/{id}/versions` | AC-01, AC-02, AC-03 miembro + CSRF |
| GET | `/contracts/{id}/versions` | Miembro o AC-01 |
| GET | `/contracts/{id}/versions/{n}` | Miembro o AC-01 |
| POST | `/contracts/{id}/versions/{n}/activate` | AC-01 o AC-02 miembro + CSRF |

Cuerpo de alta (cláusulas estructuradas):

```json
{
  "title": "Contrato de desarrollo",
  "scope_summary": "Desarrollo y entrega de una aplicación web.",
  "content": {
    "clauses": [
      {"key": "objeto", "type": "clause", "title": "Objeto del contrato",
       "text": "Desarrollo de una aplicación web a medida.", "required": true},
      {"type": "condition", "title": "Pago contra aceptación",
       "text": "Sin anticipo; pago contra aceptación.", "required": false}
    ]
  },
  "parties": [
    {"party_type": "client", "legal_name": "Cliente S.A.S.", "tax_id": "900123456-7",
     "representative": "Ana Cliente", "email": "ana@cliente.test"},
    {"party_type": "developer", "legal_name": "Dev S.A.S.", "tax_id": "901765432-1",
     "representative": "Luis Dev", "email": "luis@dev.test", "user_id": null}
  ],
  "members": [{"user_id": "<id>", "member_role": "developer"}]
}
```

Los clientes anteriores pueden seguir enviando
`"content": {"sections": [{"key": "objeto", "text": "..."}]}`; ambas formas
conviven y las versiones existentes no se alteran.

Respuestas: `201 {"contract": {...}}` con `Location`; listados
`{"contracts": [...], "count", "total"}` y `{"versions": [...], "count"}`;
versión `{"version": {...}}`; activación `{"contract": {...}, "version": {...}}`.
El contrato incluye `parties` y `members`; `content` se devuelve como objeto
JSON y se guarda canonizado (claves ordenadas) con límite de 32 KiB.

Errores: `{"error":{"code","message"}}` con 400, 401, 403, 404, 405, 409, 422,
500. Códigos propios: `contract_closed`, `version_already_active`,
`activation_conflict`, `activation_required`, `active_version_present`,
`code_exhausted`, `origin_not_allowed`, `last_admin_protected`, `csrf_invalid`.

## 7. Pruebas

```powershell
python -m unittest discover -s proyectos/proyecto_actual/tests -v
```

`tests/test_contracts.py` cubre alta con partes y versión borrador,
correlativo anual, aislamiento entre clientes, lectura total de AC-01,
inmutabilidad por triggers, activación con `superseded`, copia de contenido con
motivo obligatorio, cierre, permisos por rol/membresía, auditoría y CSRF.
`tests/test_clauses.py` cubre estructura, orden por posición, validaciones,
compatibilidad con `sections`, nueva versión y detección de cláusulas abusivas
en contenido estructurado.

## 8. Limitaciones y pendientes

- Las partes solo se registran en el alta; no hay endpoint para editarlas.
- Las membresías solo se fijan al crear el contrato.
- Sin plantillas contractuales completas ni validación de que estén todas las
  cláusulas obligatorias del catálogo (RP-04); RN-02 no es verificable todavía.
  El catálogo solo precarga las cláusulas obligatorias en la interfaz.
- Sin firma simple (DP-19), exportación ni comparación de versiones.
- La denegación por falta de membresía responde 403 y revela la existencia del
  contrato; se eligió así para poder auditarla.
- El creador puede añadir como miembro a cualquier usuario activo: no existe
  modelo de organizaciones ni validación de pertenencia.
- AC-03 puede crear contratos desde la decisión del usuario del 22/11/2026,
  alineada con la matriz O-01.
- Correlativo limitado a 9 999 contratos por año.
- Sin purga ni retención de eventos; SQLite serializa escrituras.
- Pendiente revisión independiente de Tester, Seguridad y Auditor.

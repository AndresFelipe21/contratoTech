# Módulo 3 — Alcance, entregables y aceptación (aprobado como base del MVP)

> Implementación **aprobada como base del MVP** por el acta
> `resultados/aprobaciones/acta_aprobacion_definitiva_v1.1.md` (23/11/2026).
> La aprobación es de base, no de producción. Trazabilidad: F-05, F-06, F-07, RF-06,
> RF-07, RF-13, RF-14, RN-03, RN-05, RN-06, DP-04, DP-07.

## 1. Alcance implementado

- Entregables ligados a una **versión existente** del contrato, con criterios
  de aceptación verificables (1–20) y fecha de vencimiento opcional.
- Envíos de entrega inmutables, numerados de forma consecutiva.
- Decisión de aceptación o rechazo por AC-02 miembro; **nunca el autor del
  envío** (DP-04).
- Rechazo con observaciones obligatorias y posibilidad de reenvío.
- Aceptación bloquea nuevos envíos.
- Vencimiento del plazo sin decisión: el entregable permanece `submitted` y se
  expone `overdue=true`; **no hay aceptación por silencio** (DP-07).
- Auditoría de alta, edición, envío, aceptación y rechazo; toda denegación se
  registra como `access_denied`.
- Edición del entregable solo mientras está `pending` (sin envíos ni decisión).

Fuera de alcance en esta entrega: checklist por criterio, adjuntos binarios,
firma, notificaciones, cierre automático por plazo y aprobación en dos pasos.

## 2. Estructura

```
backend/contrato_tech/
  domain/deliverables.py                     # entidades, permisos, validaciones
  application/deliverable_service.py         # casos de uso y transacciones
  infrastructure/deliverable_repositories.py # SQLite de entregables
  migrations/003_deliverables.sql            # solo avance
tests/test_deliverables.py                   # pruebas del módulo
```

## 3. Migración `003_deliverables.sql`

| Tabla | Contenido |
|---|---|
| `deliverables` | id, contract_id, contract_version_number, title, description, acceptance_criteria_json, due_date, status (pending/submitted/accepted/rejected), created_by, created_at, updated_at |
| `deliverable_submissions` | id, deliverable_id, submission_number, submitted_by, submitted_at, evidence_note, status (submitted/accepted/rejected); único por entregable + número |
| `deliverable_decisions` | id, submission_id único, decision (accepted/rejected), observations, decided_by, decided_at |

Triggers:

- `deliverables`: sin DELETE; el contenido solo se edita en `pending`; las
  transiciones permitidas son `pending→submitted`, `submitted→accepted|rejected`
  y `rejected→submitted` (reenvío).
- `deliverable_submissions`: sin DELETE; solo se admite el cierre de estado
  (`submitted→accepted|rejected`) sin alterar el contenido del envío.
- `deliverable_decisions`: append-only estricto (sin UPDATE ni DELETE).

## 4. Reglas implementadas

1. `contract_version_number` debe ser un entero positivo y existir en el
   contrato; el contrato `closed` rechaza la creación (409 `contract_closed`).
2. Criterios: lista de 1 a 20 textos de 3–500 caracteres, sin duplicados.
3. `due_date` opcional en formato `AAAA-MM-DD`.
4. Enviar: AC-03 miembro (o AC-01 miembro). No se envía si el entregable está
   `accepted` (409 `deliverable_accepted`) ni si ya hay un envío pendiente de
   decisión (409 `deliverable_awaiting_decision`).
5. Decidir: AC-02 miembro y distinto del autor del envío. El rechazo exige
   observaciones (422); la aceptación puede llevarlas.
6. Un envío solo recibe una decisión (409 `submission_already_decided`).
7. El envío pertenece al entregable indicado; un envío de otro entregable
   responde 404.
8. `overdue` es verdadero solo si el entregable está `submitted` y la fecha de
   vencimiento ya pasó; la decisión humana sigue disponible.

## 5. Permisos (por rol y por membresía)

| Acción | AC-01 | AC-02 | AC-03 | AC-04 |
|---|---|---|---|---|
| Crear / editar entregable | Sí | Solo miembro | Solo miembro | No |
| Leer entregables y envíos | Todos | Solo miembro | Solo miembro | Solo miembro |
| Enviar entrega | Solo miembro | No | Solo miembro | No |
| Decidir (aceptar/rechazar) | No | Solo miembro y no autor | No | No |

AC-01 no decide: puede leer y, si es miembro, enviar. La denegación responde
403 y deja `access_denied` con `reason` = `not_member`, `role_not_allowed` o
`self_decision`.

## 6. API (`/api/v1`)

| Método | Ruta | Acceso |
|---|---|---|
| POST | `/contracts/{id}/deliverables` | AC-01, AC-02, AC-03 miembro + CSRF |
| GET | `/contracts/{id}/deliverables` | Miembro o AC-01 |
| GET | `/contracts/{id}/deliverables/{deliverable_id}` | Miembro o AC-01 |
| PATCH | `/contracts/{id}/deliverables/{deliverable_id}` | AC-01, AC-02, AC-03 miembro + CSRF (solo `pending`) |
| POST | `/contracts/{id}/deliverables/{deliverable_id}/submissions` | AC-03 miembro o AC-01 miembro + CSRF |
| GET | `/contracts/{id}/deliverables/{deliverable_id}/submissions` | Miembro o AC-01 |
| POST | `/contracts/{id}/deliverables/{deliverable_id}/submissions/{submission_id}/decision` | AC-02 miembro, no autor + CSRF |

Cuerpo de alta:

```json
{
  "contract_version_number": 1,
  "title": "Entrega del módulo 1",
  "description": "Entrega funcional con pruebas automatizadas.",
  "acceptance_criteria": [
    "La funcionalidad principal opera según el alcance.",
    "Las pruebas automatizadas pasan."
  ],
  "due_date": "2026-03-15"
}
```

Cuerpo de envío: `{"evidence_note": "Repositorio y registro de pruebas."}`.

Cuerpo de decisión: `{"decision": "accepted"|"rejected", "observations": "..."}`;
`observations` es obligatorio al rechazar.

Respuestas: alta `201 {"deliverable": {...}}` con `Location`; listado
`{"deliverables": [...], "count"}`; envío `201 {"submission": {...}}`; historial
`{"submissions": [...], "count"}` con `decision` o `null`; decisión
`{"deliverable", "submission", "decision"}`.

Errores: `{"error":{"code","message"}}` con 400, 401, 403, 404, 405, 409, 422,
500. Códigos propios: `contract_closed`, `deliverable_not_pending`,
`deliverable_accepted`, `deliverable_awaiting_decision`,
`submission_already_decided`, `csrf_invalid`.

## 7. Pruebas

```powershell
python -m unittest discover -s proyectos/proyecto_actual/tests -v
```

`tests/test_deliverables.py` (25 pruebas) cubre alta, criterios y fecha
inválidos, versión inexistente, contrato cerrado, aislamiento por membresía,
edición solo en `pending`, envío y decisión, autoaprobación bloqueada, rechazo
con observaciones y reenvío, decisión única, envío de otro entregable, plazo
vencido sin aceptación por silencio, inmutabilidad por triggers, auditoría,
permisos y CSRF.

## 8. Limitaciones y pendientes

- No existe modelo de organizaciones: el creador del contrato puede añadir
  cualquier usuario activo como miembro (riesgo heredado del módulo 2).
- La denegación por falta de membresía responde 403 y revela la existencia del
  contrato, igual que en el módulo 2 (VP2-02 sigue pendiente de decisión).
- La decisión depende de que exista al menos un AC-02 miembro; si no, el
  entregable queda `submitted` hasta que se corrija la membresía.
- Sin checklist por criterio: la aceptación es global, no criterio a criterio.
- Sin adjuntos, notificaciones ni recordatorios de vencimiento.
- `overdue` se calcula al consultar; no hay tarea programada ni cambio de
  estado automático (deliberado, DP-07).
- Pendiente revisión independiente de Tester, Seguridad y Auditor.

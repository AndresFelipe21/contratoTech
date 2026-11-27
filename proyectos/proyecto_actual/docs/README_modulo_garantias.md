# Módulo 6 — Garantías y Soporte Post-Entrega

## 1. Alcance implementado

- **Períodos de garantía**: registro por contrato, ligados a una versión existente del contrato y opcionalmente a un entregable específico, con fechas de inicio/fin (`end_date >= start_date`) y estado (`active`, `suspended`, `closed`).
- **Condiciones de soporte**: registro y actualización de alcance/exclusiones, canales de soporte (1 a 10), SLA de primera respuesta (horas) y SLA de resolución opcional (`resolution_sla_hours >= response_sla_hours`).
- **Seguimiento a defectos posteriores a la entrega**: reporte de defectos con numeración consecutiva por garantía, severidad (`critical`, `high`, `medium`, `low`) y bloqueo automático si la garantía está vencida, suspendida o cerrada.
- **Gestión de correcciones y verificación**: historial *append-only* de diagnósticos (`diagnosis`), envío de correcciones (`fix_submitted`), rechazo de defecto (`defect_rejected`), reapertura (`reopened`) y verificación por el cliente (`verification_accepted` / `verification_rejected`) con separación de funciones (el autor de la corrección no puede verificarla).
- **Auditoría**: toda escritura y denegación (`access_denied`) queda registrada en `audit_logs`.

## 2. Estructura

```text
backend/contrato_tech/
  domain/warranties.py                     # entidades, permisos y validaciones puras
  application/warranty_service.py          # casos de uso y transacciones con bitácora
  infrastructure/warranty_repositories.py  # repositorios SQLite/PostgreSQL
  migrations/007_warranties.sql            # migración SQLite (solo avance)
  migrations_pg/007_warranties.sql         # migración PostgreSQL / Supabase
frontend/js/views/warranty_view.js         # panel de garantías, defectos y correcciones
tests/test_warranties.py                   # pruebas del módulo
```

## 3. Permisos (por rol y membresía)

| Acción | AC-01 | AC-02 | AC-03 | AC-04 |
|---|---|---|---|---|
| Leer garantías, defectos y correcciones | Sí | Solo miembro | Solo miembro | Solo miembro |
| Registrar / editar garantía y soporte | Sí | Solo miembro | Solo miembro | No |
| Reportar defecto post-entrega | Sí | Solo miembro | Solo miembro | No |
| Registrar diagnóstico / corrección | Solo miembro | No | Solo miembro | No |
| Verificar corrección | No | Solo miembro (no autor) | No | No |

## 4. API (`/api/v1`)

| Método | Ruta | Descripción |
|---|---|---|
| `GET` | `/contracts/{id}/warranties` | Listar períodos de garantía del contrato |
| `POST` | `/contracts/{id}/warranties` | Registrar período de garantía y condiciones de soporte |
| `GET` | `/contracts/{id}/warranties/{wid}` | Consultar garantía |
| `PATCH` | `/contracts/{id}/warranties/{wid}` | Actualizar garantía, condiciones de soporte o estado |
| `GET` | `/contracts/{id}/warranties/{wid}/defects` | Listar defectos post-entrega de la garantía |
| `POST` | `/contracts/{id}/warranties/{wid}/defects` | Reportar defecto posterior a la entrega |
| `GET` | `/contracts/{id}/warranties/{wid}/defects/{did}/corrections` | Consultar historial de correcciones del defecto |
| `POST` | `/contracts/{id}/warranties/{wid}/defects/{did}/corrections` | Registrar diagnóstico, corrección, rechazo o reapertura |
| `POST` | `/contracts/{id}/warranties/{wid}/defects/{did}/verify` | Verificar (aprobar o rechazar) corrección |

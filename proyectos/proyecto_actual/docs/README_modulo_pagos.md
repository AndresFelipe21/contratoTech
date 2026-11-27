# Módulo 5 — Pagos Contractuales, Anticipos y Cuotas

## 1. Alcance implementado

- **Plan de pagos por contrato**: registro del valor contractual total (`total_amount_cents > 0`), moneda (`COP` o `USD`) y condiciones de pago (`payment_terms`).
- **Anticipos y cuotas**: creación, edición y eliminación (solo en estado `pending`) de anticipos (`advance`) y cuotas (`installment`) con numeración consecutiva, fecha de vencimiento opcional y vinculación opcional a un entregable.
- **Tope contractual**: la suma de anticipos y cuotas programadas no puede superar el valor contractual pactado.
- **Reporte y confirmación con separación de funciones**: quien reporta el pago (`payment_reference`, `payment_method`, `paid_at_date`) no puede confirmar ni rechazar su propia recepción (`self_confirmation_forbidden`).
- **Deslinde financiero**: ContratoTech solo registra documentalmente las obligaciones económicas pactadas entre las partes; no capta, custodia ni intermedia dinero.

## 2. Estructura

```text
backend/contrato_tech/
  domain/payments.py                     # entidades, validaciones y reglas de dinero
  application/payment_service.py         # casos de uso y transacciones con bitácora
  infrastructure/payment_repositories.py # repositorios SQLite/PostgreSQL
  migrations/006_payments.sql            # migración SQLite (solo avance)
  migrations_pg/006_payments.sql         # migración PostgreSQL / Supabase
frontend/js/views/payment_view.js        # panel de pagos en el detalle del contrato
tests/test_payments.py                   # pruebas del módulo
```

## 3. API (`/api/v1`)

| Método | Ruta | Descripción |
|---|---|---|
| `GET` | `/contracts/{id}/payments` | Consultar plan de pagos, cuotas y resumen |
| `PUT` | `/contracts/{id}/payments/plan` | Crear o actualizar valor contractual y condiciones |
| `POST` | `/contracts/{id}/payments/installments` | Programar anticipo o cuota |
| `PATCH` | `/contracts/{id}/payments/installments/{iid}` | Editar cuota en estado `pending` |
| `DELETE` | `/contracts/{id}/payments/installments/{iid}` | Eliminar cuota en estado `pending` |
| `POST` | `/contracts/{id}/payments/installments/{iid}/report` | Reportar pago realizado |
| `POST` | `/contracts/{id}/payments/installments/{iid}/confirm` | Confirmar o rechazar pago reportado |

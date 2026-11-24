# Decisiones técnicas — módulo 3 (v0.1, provisional)

| Campo | Valor |
|---|---|
| Proyecto | ContratoTech |
| Documento | Decisiones técnicas del módulo de entregables |
| Versión | 0.1 |
| Fecha | 23 de noviembre de 2026 |
| Estado | **Aprobadas por el usuario el 23/11/2026 como base del MVP** (acta `resultados/aprobaciones/acta_aprobacion_definitiva_v1.1.md`). |

> Registra las decisiones tomadas para implementar F-05, F-06 y F-07
> (alcance, entregables y aceptación). No modifica requisitos, la propuesta
> funcional ni la arquitectura v0.1.

## 1. Decisiones

| ID | Decisión | Motivo | Consecuencia | Estado |
|---|---|---|---|---|
| DM3-01 | El entregable se liga a `contract_version_number` existente y el contrato cerrado rechaza altas | El entregable debe corresponder a un alcance versionado y no a un contrato terminado | 422 si la versión no existe; 409 `contract_closed` | Provisional |
| DM3-02 | Criterios de aceptación como lista de 1–20 textos de 3–500 caracteres, sin duplicados | Hace verificable la aceptación y evita listas vacías o ambiguas | Validación 422 explícita | Provisional |
| DM3-03 | `due_date` se guarda como fecha `AAAA-MM-DD` y `overdue` se calcula al consultar | Evita tareas programadas y mantiene DP-07: el silencio no acepta | El estado sigue `submitted`; no hay cambio automático | Provisional |
| DM3-04 | Envíos numerados consecutivamente por entregable; un envío pendiente impide otro | Evita duplicados y conserva la secuencia de reenvíos | 409 `deliverable_awaiting_decision` | Provisional |
| DM3-05 | Decisión por AC-02 miembro, nunca por el autor del envío (DP-04) | Separa ejecución y aceptación | Denegación auditada con `reason=self_decision` | Provisional |
| DM3-06 | El rechazo exige observaciones (≥ 3 caracteres); la aceptación puede omitirlas | El rechazo debe explicar qué corregir | 422 sin observaciones | Provisional |
| DM3-07 | Aceptado bloquea nuevos envíos; rechazado permite reenvío | Cierra el ciclo de aceptación sin reabrir un entregable aceptado | 409 `deliverable_accepted` | Provisional |
| DM3-08 | Edición solo en `pending`; tras un envío el contenido es inmutable | Protege la evidencia de lo entregado y decidido | 409 `deliverable_not_pending` | Provisional |
| DM3-09 | Inmutabilidad reforzada por triggers: entregables sin DELETE, envíos sin DELETE y con cierre de estado controlado, decisiones append-only | Evita reescribir la historia incluso por SQL directo | UPDATE/DELETE indebidos abortan | Provisional |
| DM3-10 | Toda escritura y denegación se audita en la cadena general | CA-RF-02 y trazabilidad | Acciones `deliverable_*` y `access_denied` | Provisional |
| DM3-11 | `GET /health` pasa a `modules: [identity, contracts, deliverables]` y versión `0.3-provisional` | Refleja el tercer módulo activo | Cambia el cuerpo de salud | Provisional |
| DM3-12 | El servicio expone `public()` con el reloj inyectado para calcular `overdue` | Pruebas deterministas sin depender del reloj real | La interfaz no calcula fechas | Provisional |

## 2. Verificación

| Comprobación | Resultado |
|---|---|
| `python -m unittest discover -s proyectos/proyecto_actual/tests -v` | **107 pruebas, 107 OK** |
| `tests/test_deliverables.py` | 25 pruebas OK |
| Pruebas previas (módulos 1 y 2) | 82/82 sin regresiones |
| Inmutabilidad | UPDATE/DELETE indebidos sobre envíos, entregables y decisiones abortan |
| Plazo vencido | Sigue `submitted` con `overdue=true`; no hay aceptación por silencio |

## 3. Pendientes de aprobación

1. Confirmar que AC-01 no decide entregables (solo lee y, si es miembro, envía).
2. Confirmar que la aceptación es global y no criterio a criterio.
3. Decidir si se requiere un mecanismo de reapertura de un entregable aceptado.
4. Resolver el modelo de organizaciones (heredado de DM2-13) antes de producción.
5. Reintentar las revisiones independientes de Tester, Seguridad y Auditor.

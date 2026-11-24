# Verificación técnica provisional — Módulo 3 (Alcance, entregables y aceptación)

| Campo | Valor |
|---|---|
| Proyecto | ContratoTech |
| Documento | Verificación técnica provisional del módulo 3 |
| Versión | 0.1 |
| Fecha | 23 de noviembre de 2026 |
| Autor | Agente Orquestador |
| Estado | **Provisional. No sustituye Tester, Seguridad ni Auditoría independientes.** |
| Objeto | `proyectos/proyecto_actual/backend/` (identidad + expediente + entregables) |

> Las revisiones independientes siguen sin poder ejecutarse por límite del
> proveedor. Este documento registra la verificación del orquestador y **no
> simula** revisiones independientes.

## 1. Pruebas ejecutadas

| Comprobación | Comando | Resultado |
|---|---|---|
| Suite completa | `python -m unittest discover -s proyectos/proyecto_actual/tests -v` | **107 pruebas, 107 OK**, 17,050 s (última ejecución) |
| Módulo 3 | `... -p "test_deliverables.py"` | **25 pruebas, 25 OK**, 7,889 s |
| Módulos 1 y 2 previos | Incluidas en la suite | 82/82 sin regresiones |

El resultado fue ejecutado y verificado por el orquestador, no solo reportado.

## 2. Ajustes del módulo 2

| ID | Ajuste | Estado |
|---|---|---|
| DM2-14 | AC-03 (Desarrollador) puede crear contratos (decisión del usuario, 22/11/2026) | **Implementado y probado** |
| VP2-01 | Control optimista en la activación (`WHERE current_version_number = ?`); 409 `activation_conflict` | **Corregido y probado** |

## 3. Revisión del módulo 3

### 3.1 Verificado como correcto

- Entregable ligado a una versión existente del contrato; versión inexistente
  responde 422 y contrato cerrado 409.
- Criterios de 1 a 20, sin duplicados ni vacíos; fecha `AAAA-MM-DD` validada.
- Alta, lectura, edición y envío con permisos por rol y membresía; denegaciones
  auditadas con `not_member`, `role_not_allowed` o `self_decision`.
- Envío por AC-03 miembro; decisión por AC-02 miembro distinto del autor.
- Autoaprobación bloqueada en la función pura y en el caso de uso.
- Rechazo sin observaciones responde 422; con observaciones permite reenvío
  con `submission_number` incremental.
- Aceptación bloquea nuevos envíos (409) y una decisión repetida responde 409.
- Plazo vencido: sigue `submitted`, `overdue=true`, sin aceptación por silencio;
  la decisión humana posterior sigue siendo posible.
- Inmutabilidad por triggers: envíos y decisiones no se alteran ni borran; el
  entregable no se borra y no se edita fuera de `pending`.
- CSRF obligatorio en todas las escrituras; sin sesión responde 401.
- Auditoría de alta, edición, envío, aceptación y rechazo; cadena de hash íntegra.

### 3.2 Hallazgos

| ID | Severidad | Hallazgo | Evidencia | Recomendación |
|---|---|---|---|---|
| VP3-01 | Media | **Decisión sin AC-02 disponible:** si el contrato no tiene ningún miembro AC-02, el envío queda `submitted` indefinidamente. | `domain/deliverables.py` `can_decide_deliverable` | Validar en el alta del contrato que exista al menos un AC-02 miembro, o permitir decisión de AC-01 con doble control. |
| VP3-02 | Media | **Sin modelo de organizaciones:** cualquier usuario activo puede ser miembro; riesgo de acceso cruzado (heredado de VP2-03). | `application/contract_service.py` `_prepare_members` | Resolver antes de producción. |
| VP3-03 | Media | **Sin notificación ni recordatorio:** `overdue` solo se ve al consultar; no hay alerta de plazos. | `Deliverable.is_overdue` | Añadir tarea programada y notificación antes de producción. |
| VP3-04 | Baja | **Plazo con granularidad de día:** no hay hora ni zona horaria; el vencimiento es a fin del día. | `validate_due_date` | Documentar o admitir fecha-hora con zona. |
| VP3-05 | Baja | **Aceptación global:** no se marca cada criterio como cumplido ni se adjunta evidencia binaria. | `DeliverableDecision` | Añadir checklist y adjuntos si el alcance lo exige. |
| VP3-06 | Baja | **Sin paginación** en listados de entregables y envíos. | `GET /deliverables`, `GET /submissions` | Añadir `limit`/`offset` cuando el volumen lo requiera. |
| VP3-07 | Baja | **Migración con `executescript` sin transacción** (heredado de VP-A-04). | `infrastructure/db.py` `_apply_script` | Documentar idempotencia o envolver en transacción. |
| VP3-08 | Baja | **Revelación de existencia:** un no miembro recibe 403 al consultar entregables de un contrato que no le pertenece (heredado de VP2-02). | `deliverable_service.py` `_require_read` | Decidir entre 403 auditable o 404. |

## 4. Coherencia documental

| Comprobación | Resultado |
|---|---|
| Documentación del módulo 3 | Creada: `docs/README_modulo_entregables.md` |
| Decisiones técnicas del módulo 3 | Creadas: `resultados/arquitectura/decisiones_tecnicas_modulo3_v0.1.md` |
| README del expediente actualizado | AC-03 puede crear contratos; `activation_conflict` |
| Decisiones del módulo 2 actualizadas | DM2-06 resuelto; DM2-14 y DM2-15 añadidos |
| Trazabilidad F-05/F-06/F-07, RF-06/07/13/14, RN-03/05/06, DP-04/DP-07 | Presente en código, migración y pruebas |
| Registro de aprobación | No existe; no se creó |
| Documentos previos modificados | Solo los README y registros técnicos indicados; propuesta funcional y arquitectura intactas |

## 5. Resultado

| Dimensión | Resultado |
|---|---|
| Pruebas funcionales | **CONFORME** (107/107) |
| Seguridad | **NO CONFORME provisional** (3 medios, 5 bajos) |
| Coherencia documental | **CONFORME provisional** |
| Revisiones independientes | **NO VERIFICABLE** |

El módulo 3 es funcional y trazable. No puede declararse estable hasta resolver
VP3-01 y VP3-02 y reintentar las revisiones independientes.

## 6. Decisiones pendientes del usuario

1. ¿AC-01 debe poder decidir entregables cuando no haya AC-02 miembro?
2. ¿La aceptación debe ser por criterio y con adjuntos de evidencia?
3. ¿Se requiere reapertura de un entregable aceptado?

## 7. Próximos pasos

1. Resolver VP3-01 (decisión sin AC-02) y VP3-02 (organizaciones).
2. Definir notificaciones de plazo (VP3-03).
3. Módulo 4 según el orden aprobado en la arquitectura.
4. Reintentar Tester, Seguridad y Auditor independientes.

**Fin del informe provisional.**

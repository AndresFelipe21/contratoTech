# Acta de aprobación definitiva — ContratoTech v1.1

| Campo | Valor |
|---|---|
| Proyecto | ContratoTech |
| Documento | Acta de aprobación definitiva de la propuesta funcional v0.3 y de la base técnica |
| Versión | 1.1 |
| Fecha | 23 de noviembre de 2026 |
| Aprobador | Usuario (único aprobador) |
| Registrada por | Agente Orquestador |
| Estado | **Aprobación vigente con parcialidades y limitación declaradas.** |
| Base de la decisión | `resultados/aprobaciones/paquete_aprobacion_definitiva_v1.1.md`, opción A |

> Esta acta registra una decisión del usuario. No declara conformidad de la
> Auditoría ni de la revisión de Seguridad, que siguen siendo independientes y
> **NO VERIFICABLES** por el límite del proveedor. No autoriza producción.

## 1. Decisión del usuario

El usuario aprobó, en los términos del texto transcrito en el §2:

1. La **propuesta funcional v0.3**.
2. La **arquitectura técnica v0.1** y el stack TD-01 a TD-12.
3. Las **decisiones técnicas de los módulos 1, 2 y 3**.
4. Los **módulos 1, 2 y 3** implementados, como base para continuar el MVP.

La aprobación es de **base para el MVP**, no de producción.

## 2. Texto aprobado

«Apruebo la propuesta funcional v0.3, la arquitectura v0.1, las decisiones
técnicas de los módulos 1-3 y los módulos 1-3 como base para continuar el MVP.
Acepto AF-01, AF-07 y RSF2-04 como parcialidad o limitación declarada, con el
plan de cierre RP-25, RP-26 y RP-20. No autorizo producción con datos personales
que exijan derechos del titular.»

## 3. Artefactos aprobados e identificación

| Artefacto | Ruta | Tamaño | SHA-256 |
|---|---|---|---|
| Propuesta funcional v0.3 (MD) | `resultados/documentacion/Propuesta_Funcional_ContratoTech_v0.3.md` | 113.387 bytes | `8DA27D7D14FFF722C3DA5A8ECACDC0EF494798B8DDF727CF0BD318FAF94A1841` |
| Propuesta funcional v0.3 (DOCX) | `resultados/documentacion/Propuesta_Funcional_ContratoTech_v0.3.docx` | 52.387 bytes | `5D6C6C3E7417E2A3DA59052D23F42028DC127853ABE4BC841EBE6ED683FAEE15` |
| Verificación de la v0.3 | `resultados/documentacion/verificacion_propuesta_v0.3.md` | — | — |
| Arquitectura técnica v0.1 | `resultados/arquitectura/arquitectura_tecnica_v0.1.md` | — | — |
| Decisiones técnicas módulos 1-2 | `resultados/arquitectura/decisiones_tecnicas_modulo2_v0.1.md` | — | — |
| Decisiones técnicas módulo 3 | `resultados/arquitectura/decisiones_tecnicas_modulo3_v0.1.md` | — | — |

La v0.2 permanece intacta y no forma parte de esta aprobación. Sus huellas
coinciden con las registradas en la revisión de seguridad del 22/11/2026.

## 4. Parcialidades y limitación aceptadas

| ID | Materia | Alcance de la aceptación | Plan de cierre |
|---|---|---|---|
| AF-01 / APF2-02 | Mapeo de AUD-01 a AUD-13 | Se acepta como **parcial**: AUD-06 queda condicionado y el mapeo completo está pendiente. | RP-26: mapear AUD-01 a AUD-13 y releer el DOCX. |
| AF-07 / APF2-03 | Separación de roles de seguridad y administración | Se acepta como **parcial**: rige el doble control compensatorio; un solo administrador no completa un cambio crítico. | RP-25: crear roles o permisos separados y prueba específica. |
| RSF2-04 / RSF-08 | Derechos del titular sobre datos personales | Se acepta como **limitación**: el MVP no habilita acceso, rectificación, supresión, revocatoria, oposición ni queja. | RP-20: flujo de derechos, autorización y revocatoria. |
| RP-19 | Cierre bilateral | Se acepta que el cierre **no se declara bilateral**; se registra con causal, liquidación y auditoría. | RP-24: confirmación bilateral o regulación del cierre unilateral. |
| RP-16 | Firma simple en RF-12 y RF-14 | Se acepta que la firma queda sujeta a enmienda de esos RF. | RP-16: enmendar RF-12 y RF-14 o confirmar el alcance. |

## 5. Condiciones de la aprobación

1. **No autoriza producción** con datos personales que exijan derechos del
   titular mientras RP-20 no se resuelva.
2. **No declara conformidad** de Auditoría ni de Seguridad. Las revisiones
   independientes de la v0.3 siguen **NO VERIFICABLES**.
3. **No cierra** los riesgos R-01 a R-08 ni el vacío H-V2-01.
4. **No autoriza** despliegue, publicación, migraciones destructivas ni
   instalación de dependencias.
5. Las parcialidades y la limitación deben constar en cualquier comunicación
   externa sobre el estado del proyecto.

## 6. Decisiones de producto que siguen abiertas

| ID | Decisión | Estado |
|---|---|---|
| VP2-02 | Denegación por membresía: 403 auditable o 404 | Pendiente del usuario |
| VP3-01 | Decisión de entregables cuando no hay AC-02 miembro | Pendiente del usuario |
| RP-19 / RP-24 | Cierre bilateral o cierre unilateral regulado | Pendiente del usuario |
| RP-20 | Flujo de derechos del titular | Pendiente del usuario y revisión jurídica |
| RP-25 | Separación de roles de seguridad y administración | Pendiente del usuario |
| RP-26 | Mapeo AUD-01 a AUD-13 | Pendiente del analista y revisión |

## 7. Efecto sobre el estado documental

| Documento | Estado anterior | Estado desde esta acta |
|---|---|---|
| Propuesta funcional v0.3 | Propuesta de trabajo, no aprobada | **Aprobada como base del MVP, con parcialidades** |
| Arquitectura técnica v0.1 | Propuesta provisional, no aprobada | **Aprobada como base del MVP** |
| Decisiones técnicas módulos 1-3 | Provisionales | **Aprobadas como base del MVP** |
| Módulos 1-3 | Implementación provisional | **Base aprobada para continuar el MVP** |
| Propuesta funcional v0.2 | No conforme, no aprobada | Sin cambio; permanece intacta |
| Registro DP-01 a DP-26 y AC-03 | Aprobados | Sin cambio |

> La sección 22 de la propuesta v0.3 refleja el estado al momento de su emisión.
> Esta acta es el registro de aprobación posterior y no altera el artefacto
> aprobado ni sus huellas.

## 8. Registro

| Campo | Valor |
|---|---|
| Decisión | Aprobar con parcialidades (opción A) |
| Fecha de la decisión | 23 de noviembre de 2026 |
| Confirmación | Registrada en la conversación de trabajo del 23/11/2026 |
| Vigencia | Desde la fecha, con las condiciones del §5 |
| Próxima revisión | Al cerrar RP-25, RP-26 y RP-20, o antes de producción |

**Fin del acta. Aprobación vigente con parcialidades y limitación declaradas.**

# Paquete de aprobación definitiva — ContratoTech v1.0

| Campo | Valor |
|---|---|
| Proyecto | ContratoTech |
| Documento | Paquete para la decisión de aprobación definitiva |
| Versión | 1.0 |
| Fecha | 23 de noviembre de 2026 |
| Autor | Agente Orquestador |
| Estado | **PENDIENTE DE DECISIÓN DEL USUARIO. Este documento no aprueba nada.** |
| Autoridad | Usuario (único aprobador) |

> El agente no puede aprobar requisitos, arquitectura ni riesgos en nombre del
> usuario. Este paquete reúne lo que falta, los hallazgos que lo bloquean y las
> opciones reales para que la decisión se registre una sola vez.

## 1. Inventario de aprobaciones

| # | Elemento | Documento | Estado actual | Qué falta |
|---|---|---|---|---|
| 1 | Requisitos funcionales (27 RF, 16 RNF, 12 RN, 27 CU, 27 CA) | `resultados/documentacion/Propuesta_Funcional_ContratoTech_v0.2.md` | **NO CONFORME** (Auditoría y Seguridad) | Corregir hallazgos o aceptar excepciones por escrito |
| 2 | 26 decisiones DP-01 a DP-26 | `resultados/registro_decisiones_usuario_v0.1.md` | **Aprobadas** | Nada |
| 3 | AC-03 puede crear contratos | Adenda del registro | **Aprobada** (22/11/2026) | Nada |
| 4 | Arquitectura y stack (TD-01 a TD-12) | `resultados/arquitectura/arquitectura_tecnica_v0.1.md` | **Provisional, no aprobada** | Aprobar o cambiar |
| 5 | Decisiones técnicas de módulos 1-3 | `decisiones_tecnicas_modulo2_v0.1.md`, `modulo3_v0.1.md` | **Provisionales** | Aprobar o cambiar |
| 6 | Módulos 1-3 implementados | `proyectos/proyecto_actual/` | **Funcional, 107 pruebas OK; revisiones independientes NO VERIFICABLE** | Aceptar como base provisional o esperar revisión |
| 7 | Riesgos residuales abiertos | Informes VP-S, VP2, VP3, APF2, RSF2 | **Abiertos** | Aceptación expresa o corrección |
| 8 | Decisiones de producto pendientes | VP2-02, organizaciones, AC-01, aceptación por criterio, reapertura | **Pendientes** | Decidir |

## 2. Hallazgos que impiden aprobar sin excepción

### 2.1 Auditoría funcional (9 hallazgos: 1 alto, 6 medios, 2 bajos)

| ID | Sev. | Resumen |
|---|---|---|
| APF2-01 | **Alta** | La matriz concede aprobación y firma en alcance, criterios, PI, datos y cierre sin RF/DP que lo autoricen; rompe trazabilidad. |
| APF2-02 | Media | AF-01 parcial: no se mapean AUD-01 a AUD-13; AUD-06 sin tratamiento. |
| APF2-03 | Media | AF-07 parcial: no hay roles separados de seguridad y administración. |
| APF2-04 | Media | Referencias CA-CTRL-06/07/08 no corresponden a los controles citados. |
| APF2-05 | Media | Tamaño/SHA-256 del DOCX no coinciden con el artefacto. |
| APF2-06 | Media | Criterios declarados "Cerrado" que dependen de RP sin resolver. |
| APF2-07 | Media | Cierre bilateral afirmado como norma cuando RP-19 lo declara pendiente. |
| APF2-08 | Baja | Faltan objetos de permiso para garantías, soporte y alertas; exportación de reportes sin permiso propio. |
| APF2-09 | Baja | Enmascaramiento de terceros en bitácora no regulado. |

### 2.2 Seguridad y privacidad (15 hallazgos: 4 altos, 8 medios, 3 bajos)

| ID | Sev. | Resumen |
|---|---|---|
| RSF2-01 | **Alta** | Se pueden editar objetos ya aprobados sin solicitud de cambio ni versión nueva. |
| RSF2-02 | **Alta** | Una parte puede editar datos, obligaciones y representantes de la otra. |
| RSF2-03 | **Alta** | Bilateralidad y cierre no exigen usuarios/partes distintas; cierre unilateral sin regla. |
| RSF2-04 | **Alta** | No existe flujo de derechos del titular ni prueba de autorización/revocatoria. |
| RSF2-05 a RSF2-12 | Media | Sesión/TLS sin valores, exportación, bitácora, privacidad operativa, acceso de soporte, cobertura sobreestimada, contraseñas, lecturas sensibles. |
| RSF2-13 a RSF2-15 | Baja | Seguridad de aplicación, alertas obligatorias y RPO de evidencia. |

## 3. Opciones de decisión

### Opción A — Aprobar con excepciones documentadas (rápida)

Apruebas los requisitos v0.2, la arquitectura y los módulos 1-3 **aceptando
expresamente** los hallazgos abiertos. No se corrige la propuesta.

- **Ventaja:** cierra la aprobación hoy.
- **Riesgo:** se aprueba una base que Auditoría y Seguridad declararon NO CONFORME;
  los cuatro hallazgos altos de seguridad siguen sin control.
- **Condición:** el acta debe listar cada excepción aceptada y un plan de
  corrección con responsable y fecha.
- **No recomendada** para producción; sí viable para continuar el MVP.

### Opción B — Corregir primero y aprobar después (recomendada)

Se corrige APF2-01 y RSF2-01 a RSF2-04, se genera la propuesta v0.3 y se somete a
aprobación. Las revisiones independientes se reintentan cuando el proveedor lo
permita.

- **Ventaja:** la aprobación se apoya en una base conforme y trazable.
- **Coste:** una iteración documental adicional antes de aprobar.
- **Riesgo:** la re-auditoría independiente sigue bloqueada por límite del
  proveedor; quedaría registrada como NO VERIFICABLE, no como aprobada.

### Opción C — Aprobación parcial (base técnica)

Apruebas solo lo ya verificado: DP-01 a DP-26, AC-03, arquitectura y stack,
decisiones técnicas y módulos 1-3 como **base provisional**. Los requisitos
v0.2 quedan pendientes hasta corregirlos.

- **Ventaja:** reconoce lo que sí está probado (107 pruebas) sin avalar la
  propuesta NO CONFORME.
- **Riesgo:** el alcance funcional sigue sin aprobación definitiva; el desarrollo
  posterior puede requerir retrabajo.

## 4. Texto de aprobación

Responde con una de estas frases (o indica cambios):

- **A:** «Apruebo con excepciones los requisitos v0.2, la arquitectura v0.1, las
  decisiones técnicas y los módulos 1-3. Acepto los hallazgos APF2-01 a APF2-09
  y RSF2-01 a RSF2-15 con el plan de corrección que se registre.»
- **B:** «No apruebo todavía. Corrige APF2-01 y RSF2-01 a RSF2-04, genera la
  propuesta v0.3 y vuelve a someterla.»
- **C:** «Apruebo solo las DP-01 a DP-26, AC-03, la arquitectura, las decisiones
  técnicas y los módulos 1-3 como base provisional. Los requisitos v0.2 quedan
  pendientes.»

## 5. Qué haré según tu decisión

| Decisión | Acción del agente |
|---|---|
| A | Crear `acta_aprobacion_definitiva_v1.0.md` con las excepciones y el plan; actualizar estados; **no** declarar conformidad de Auditoría/Seguridad. |
| B | Corregir los hallazgos altos, generar v0.3 y un nuevo paquete; no aprobar nada. |
| C | Crear acta de aprobación parcial; marcar requisitos v0.2 como pendientes; continuar módulos con base provisional. |

## 6. Registro

El acta definitiva **no existe todavía**. Se creará únicamente cuando el usuario
emita una de las decisiones anteriores. Hasta entonces, todo sigue provisional.

**Fin del paquete — pendiente de decisión del usuario.**

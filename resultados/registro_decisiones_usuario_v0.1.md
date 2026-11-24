# Registro de decisiones del usuario — ContratoTech v0.1

| Campo | Valor |
|---|---|
| Proyecto | ContratoTech |
| Documento | Registro de decisiones pendientes DP-01 a DP-26 |
| Versión | 0.1 |
| Fecha | 21 de noviembre de 2026 |
| Autor | Agente Orquestador |
| Estado | **Borrador. 26 decisiones registradas y aprobadas por el usuario; 0 abiertas.** |
| Fuente | `resultados/informes/ContratoTech_investigacion_gestion_contratos_v0.2.md` (Anexo G) y `resultados/propuestas/ContratoTech_Organizacion_Funcional_y_Estructura_v0.1.md` (§13) |

> Las opciones provienen del Anexo G y no se ampliaron. Las recomendaciones son **propuestas del analista**, no decisiones. Solo el usuario decide.

## 1. Cómo leer este registro

- **Aprobación obligatoria (A):** afecta alcance, permisos, evidencia, dinero, datos personales o normativa. Bloquea el MVP si no se responde.
- **Valor propuesto (B):** umbral operativo o no funcional. Se propone un valor por defecto y el usuario lo ratifica o cambia.
- Formato de respuesta: `DP-01: b`, `DP-07: c + silencio no produce efecto`.

### 1.1 Decisiones registradas por el usuario

Registradas el 21 de noviembre de 2026 como **decisiones iniciales para el MVP**, según confirmación expresa del usuario. Se conserva la recomendación original como justificación; la decisión prevalece sobre ella.

| ID | Tema | Decisión del usuario | Recomendación conservada (justificación) | Observación | Estado |
|---|---|---|---|---|---|
| DP-05 | Secciones obligatorias | (c) Configurable por tipo | (b) mapa de Tabla 2.1 como base, evolucionable a (c), por RN-02. | Coincide con la evolución prevista. | **Aprobada** |
| DP-19 | Firma | (b) Firma electrónica simple | (b) simple con registro de auditoría; (c) encarece y no es indispensable. | Coincide. | **Aprobada** |
| DP-20 | Cliente público | (a) Solo privado | (a) en MVP; abrir (c) en fase posterior con análisis normativo. | Coincide. | **Aprobada** |
| DP-21 | Pagos | (b) Registrar y conciliar | (a) registrar; procesar exige pasarela y cumplimiento adicional (AF-06). | Amplía el alcance frente a la recomendación; la conciliación deberá acotarse en el diseño. | **Aprobada** |
| DP-01 | Aprueba cambios | (b) Cliente y Desarrollador | (b) ambas partes, por RN-04 y evidencia bilateral. | Coincide. | **Aprobada** |
| DP-02 | Administrador | (b) Edición de metadatos | (a) solo lectura; AF-07 y RSF-06 señalan concentración de poder. | No coincide con la recomendación; el riesgo de AF-07 sigue abierto y deberá controlarse (doble control, registro). | **Aprobada** |
| DP-03 | Revisor/Auditor | (b) Anotaciones | (b) anotaciones sin modificar datos contractuales. | Coincide. | **Aprobada** |
| DP-04 | Separación de funciones | (c) Reglas por módulo | (b) usuarios distintos; AF-05 y RSF-01/03 detectaron autoaprobación con la regla por rol. | No coincide con la recomendación; deberá definirse por módulo la prohibición de autoaprobación para no reabrir AF-05. | **Aprobada** |
| DP-22 | Revisor/Auditor obligatorio | (b) Opcional | (a) obligatorio; sin él, RF-22 y la auditoría quedan sin responsable. | No coincide con la recomendación; deberá definirse quién ejerce la función cuando no exista AC-04. | **Aprobada** |
| DP-06 | Pago–factura | (c) Por tipo de contrato | (a) obligatoria; AF-06 muestra que el MVP reproduce P-06 si el soporte es opcional. | No coincide con la recomendación; deberá definirse qué tipos exigen soporte para no reabrir AF-06. | **Aprobada** |
| DP-07 | Plazo y silencio en aceptación | (c) Plazo configurable; (3) el silencio no produce efecto | (c) configurable con silencio que no produce efecto; aceptar por silencio debilita la evidencia. | Coincide. Deberá fijarse el plazo por defecto. | **Aprobada** |
| DP-08 | Plazo de obligaciones | (c) Por tipo | (b) opcional con justificación registrada; hay obligaciones sin fecha cierta. | No coincide con la recomendación; deberá definirse por tipo y evitar obligaciones sin plazo ni justificación. | **Aprobada** |
| DP-09 | Liquidación | (b) Detallada | (b) detallada y trazable. | Coincide. | **Aprobada** |
| DP-10 | Acciones críticas de auditoría | (b) Toda escritura | (b) toda escritura sobre objetos contractuales; lecturas solo si son sensibles (AF-08). | Coincide; el volumen deberá dimensionarse. | **Aprobada** |
| DP-26 | Alertas | (c) Configurable por evento | (a) correo y panel con anticipación configurable. | No coincide con la recomendación; exige valores por defecto y mayor esfuerzo de configuración. | **Aprobada** |
| DP-11 | Retención | (b) Plazo legal aplicable | (b) con parámetro configurable; (a) sin base legal puede incumplir RNF-12. | Coincide; deberá identificarse el plazo legal por categoría. | **Aprobada** |
| DP-23 | Rol de ContratoTech | (c) Ambos según el caso | (b) encargado si actúa por cuenta del cliente; (c) si usa datos para fines propios. | Coincide con (c); exige determinar el rol caso por caso y documentar la base. | **Aprobada** |
| DP-12 | Volumen | (c) Piloto inicial | (c) piloto inicial medible; evita sobredimensionar sin datos. | Coincide. | **Aprobada** |
| DP-13 | Disponibilidad | (b) 99 % | (a) 99,5 %; equilibrio razonable para MVP. | No coincide; menor disponibilidad, revisable si el servicio lo exige. | **Aprobada** |
| DP-14 | RPO/RTO | (a) 24 h / 8 h | (a) en MVP; revisable cuando existan datos operativos. | Coincide. | **Aprobada** |
| DP-15 | Navegadores | (a) Dos últimas versiones | (a) dos últimas versiones de navegadores mayoritarios. | Coincide. | **Aprobada** |
| DP-16 | Localización | (b) Español con moneda configurable | (a) es-CO en MVP; (b) si se prevén clientes externos. | Coincide con (b); amplía alcance de moneda y pruebas. | **Aprobada** |
| DP-17 | Accesibilidad | (a) WCAG 2.1 AA | (a) 2.1 AA; base verificable y ampliamente adoptada. | Coincide. | **Aprobada** |
| DP-18 | Usabilidad | (a) Cinco participantes / 15 min | (a) cinco participantes; permite evidencia reproducible con bajo costo. | Coincide. | **Aprobada** |
| DP-25 | Sesión/TLS | (b) Estrictos | (b) estrictos con MFA para roles privilegiados (RSF-06). | Coincide. | **Aprobada** |
| DP-24 | Exportación | (b) PDF y CSV | (b) PDF para evidencia legible y CSV para análisis. | Coincide. | **Aprobada** |

> Estas aprobaciones cubren únicamente las veintiséis decisiones indicadas. No aprueban requisitos, la propuesta funcional, la arquitectura ni el desarrollo.

### 1.2 Verificación de consistencia

| Comprobación | Resultado |
|---|---|
| DP-01 a DP-26 registradas | **26 de 26.** Sin identificadores faltantes ni duplicados. |
| Decisiones aprobadas | 26. |
| Decisiones abiertas | 0. |
| Contradicciones directas | Ninguna. |

**Tensiones que deberán resolverse en el diseño (no son contradicciones):**

| IDs | Tensión | Tratamiento |
|---|---|---|
| DP-21 (conciliar) + DP-06 (soporte por tipo) | La conciliación exige soporte; si un tipo de contrato no lo exige, no podrá conciliarse. | Definir qué tipos permiten pago sin factura y cómo se marca su estado. |
| DP-02 (Administrador edita metadatos) + DP-04 (reglas por módulo) | La edición administrativa debe respetar la separación por módulo y no habilitar autoaprobación. | Definir por módulo qué metadatos edita y con doble control. |
| DP-22 (Revisor/Auditor opcional) + DP-03/DP-10 | Sin AC-04, la revisión y la auditoría quedan sin responsable formal. | Definir quién asume la función cuando AC-04 no exista. |
| DP-23 (rol dual) + DP-11 (retención legal) | El rol cambia según el caso y con él las obligaciones de retención. | Documentar la determinación caso por caso. |

## 2. Grupo 1 — Alcance y modelo contractual

| ID | Tema | Contexto breve | Opciones | Recomendación fundamentada | Tipo |
|---|---|---|---|---|---|
| DP-05 | Secciones obligatorias de la plantilla | Define qué campos exige el alta de contrato y la validación de F-03/F-22. | (a) Mínimo legal; (b) mapa de Tabla 2.1; (c) configurable por tipo. | (b) como base, evolucionable a (c). Cubre RN-02 sin bloquear tipos futuros. | A |
| DP-19 | Firma electrónica en el MVP | Determina si la aceptación requiere firma y qué valor probatorio tendrá. | (a) Sin firma; (b) firma electrónica simple; (c) firma digital certificada. | (b) simple con registro de auditoría; (c) encarece y no es indispensable para el MVP. | A |
| DP-20 | Cliente entidad pública | La Ley 80 de 1993 impone reglas distintas a la contratación privada. | (a) Solo privado; (b) público; (c) ambos. | (a) en MVP; abrir (c) en fase posterior con análisis normativo. | A |
| DP-21 | Registrar o procesar pagos | Define si F-10/F-11 solo evidencian o mueven dinero. | (a) Registrar; (b) registrar y conciliar; (c) procesar. | (a) registrar; procesar exige pasarela, cumplimiento y auditoría adicional (AF-06). | A |

## 3. Grupo 2 — Permisos y separación de funciones

| ID | Tema | Contexto breve | Opciones | Recomendación fundamentada | Tipo |
|---|---|---|---|---|---|
| DP-01 | Quién aprueba un cambio | Define el flujo de RF-12 y la matriz de permisos. | (a) Solo Cliente; (b) Cliente y Desarrollador; (c) según tipo o monto. | (b) ambas partes; coherente con RN-04 y con la evidencia bilateral. | A |
| DP-02 | Edición del Administrador | Determina si el Administrador puede alterar contratos. | (a) Solo lectura; (b) metadatos; (c) edición completa. | (a) solo lectura; AF-07 y RSF-06 señalan el riesgo de concentración de poder. | A |
| DP-03 | Observaciones del Revisor/Auditor | Define si AC-04 solo consulta o interviene. | (a) Solo exporta; (b) anotaciones; (c) módulo de hallazgos. | (b) anotaciones sin modificar datos contractuales; (c) amplía alcance. | A |
| DP-04 | Separación de funciones | Define si se prohíbe la autoaprobación por usuario. | (a) Solo por rol; (b) usuarios distintos; (c) reglas por módulo. | (b) usuarios distintos; AF-05 y RSF-01/03 detectaron autoaprobación con la regla por rol. | A |
| DP-22 | Revisor/Auditor obligatorio | Define si AC-04 existe siempre o es opcional. | (a) Obligatorio; (b) opcional; (c) no incluir. | (a) obligatorio; sin él, RF-22 y la auditoría quedan sin responsable. | A |

## 4. Grupo 3 — Flujos y reglas de negocio

| ID | Tema | Contexto breve | Opciones | Recomendación fundamentada | Tipo |
|---|---|---|---|---|---|
| DP-06 | Pago–factura obligatorio | Define si un pago puede existir sin soporte. | (a) Obligatoria; (b) opcional con alerta; (c) por tipo de contrato. | (a) obligatoria; AF-06 muestra que el MVP reproduce el problema P-06 si el soporte es opcional. | A |
| DP-07 | Plazo y silencio en aceptación | Define el efecto de no responder una entrega. | (a) Plazo corto; (b) plazo largo; (c) configurable; silencio: acepta, rechaza o no produce efecto. | (c) configurable con silencio que **no produce efecto**; aceptar por silencio debilita la evidencia. | A |
| DP-08 | Plazo de las obligaciones | Define si toda obligación exige fecha y estados. | (a) Siempre; (b) opcional con justificación; (c) por tipo. | (b) opcional con justificación registrada; hay obligaciones sin fecha cierta. | B |
| DP-09 | Composición de la liquidación | Define qué contiene el cierre contractual. | (a) Mínima; (b) detallada; (c) acta externa adjunta. | (b) detallada y trazable; (c) depende de DP-19 y de documentos externos. | A |
| DP-10 | Acciones críticas de auditoría | Define el volumen y la cobertura de la bitácora. | (a) Lista mínima; (b) toda escritura; (c) por módulo. | (b) toda escritura sobre objetos contractuales; lecturas solo si son sensibles (AF-08). | A |
| DP-26 | Alertas: anticipación, canal y calendario | Define el comportamiento de F-16/F-18. | (a) Correo y panel; (b) solo panel; (c) configurable por evento. | (a) correo y panel con anticipación configurable; (c) añade complejidad al MVP. | B |

## 5. Grupo 4 — Datos personales y retención

| ID | Tema | Contexto breve | Opciones | Recomendación fundamentada | Tipo |
|---|---|---|---|---|---|
| DP-11 | Retención de evidencia y datos | Define por cuánto tiempo se conservan bitácora, documentos y datos. | (a) Por tipo; (b) plazo legal aplicable; (c) configurable. | (b) con parámetro configurable; (a) sin base legal puede incumplir RNF-12. | A |
| DP-23 | Responsable o encargado del tratamiento | Define las obligaciones de ContratoTech frente a los datos. | (a) Responsable; (b) encargado; (c) ambos según el caso. | (b) encargado si actúa por cuenta del cliente; (c) si usa datos para fines propios. | A |

## 6. Grupo 5 — Operación, umbrales y no funcionales

| ID | Tema | Contexto breve | Opciones | Recomendación fundamentada | Tipo |
|---|---|---|---|---|---|
| DP-12 | Volumen esperado | Dimensiona rendimiento y capacidad (RNF-05/06). | (a) 500 contratos / 2.000 usuarios; (b) otro; (c) piloto inicial. | (c) piloto inicial medible; evita sobredimensionar sin datos. | B |
| DP-13 | Disponibilidad mensual | Define el costo de operación (RNF-04). | (a) 99,5 %; (b) 99 %; (c) 99,9 %. | (a) 99,5 %; equilibrio razonable para MVP. | B |
| DP-14 | RPO/RTO | Define respaldo y continuidad (RNF-13). | (a) 24 h / 8 h; (b) 4 h / 2 h; (c) otro. | (a) en MVP; revisable cuando existan datos operativos. | B |
| DP-15 | Navegadores y dispositivos | Define la matriz de pruebas (RNF-14). | (a) Dos últimas versiones; (b) lista fija; (c) solo escritorio. | (a) dos últimas versiones de navegadores mayoritarios. | B |
| DP-16 | Localización | Define idioma y moneda (RNF-15). | (a) Solo es-CO; (b) español con moneda configurable; (c) multi-idioma. | (a) es-CO en MVP; (b) si se prevén clientes externos. | B |
| DP-17 | Accesibilidad | Define el estándar exigible (RNF-08). | (a) WCAG 2.1 AA; (b) 2.2 AA; (c) no exigible en MVP. | (a) 2.1 AA; base verificable y ampliamente adoptada. | B |
| DP-18 | Protocolo de usabilidad | Define cómo se valida RNF-07. | (a) Cinco participantes / 15 min; (b) otro; (c) sin prueba formal. | (a) cinco participantes; permite evidencia reproducible con bajo costo. | B |
| DP-25 | Sesión, intentos y TLS | Define parámetros de seguridad de F-01. | (a) Moderados; (b) estrictos; (c) configurables. | (b) estrictos con MFA para roles privilegiados (RSF-06). | A |

## 7. Grupo 6 — Interoperabilidad y exportación

| ID | Tema | Contexto breve | Opciones | Recomendación fundamentada | Tipo |
|---|---|---|---|---|---|
| DP-24 | Formatos de exportación e integraciones | Define el alcance de F-17/F-20 y RNF-10. | (a) CSV y JSON; (b) PDF y CSV; (c) definir por integración. | (b) PDF y CSV; PDF para evidencia legible y CSV para análisis. | B |

## 8. Resumen de aprobación obligatoria

| Tipo | Decisiones | Total |
|---|---|---|
| **A — Bloqueantes, requieren aprobación expresa** | DP-01, DP-02, DP-03, DP-04, DP-05, DP-06, DP-07, DP-09, DP-10, DP-11, DP-19, DP-20, DP-21, DP-22, DP-23, DP-25 | 16 |
| **B — Valor propuesto, ratificación del usuario** | DP-08, DP-12, DP-13, DP-14, DP-15, DP-16, DP-17, DP-18, DP-24, DP-26 | 10 |
| **Total** | | **26** |

## 9. Estado

| Estado | Cantidad |
|---|---|
| Abiertas | 0 |
| Respondidas | 26 |
| Aprobadas | 26 |

## 10. Adenda — decisión posterior del usuario (22/11/2026)

| ID | Tema | Decisión del usuario | Motivo | Estado |
|---|---|---|---|---|
| AC-03-CREATE | Creación de contratos por AC-03 (Desarrollador) | **Sí, AC-03 puede crear contratos** | Decisión expresa del usuario del 22/11/2026; alinea la implementación con la matriz O-01 de la propuesta funcional | **Aprobada por el usuario** |

> Esta adenda no modifica las DP-01 a DP-26 ni la versión 0.1 del registro.
> Implementada en `domain/contracts.py` (`can_create_contract`) y verificada con
> `test_desarrollador_crea_contrato`.

**Fin del registro — v0.1. Las decisiones aprobadas constan en las secciones 1.1 y 10.**

# Verificación de la propuesta funcional v0.3

| Campo | Valor |
|---|---|
| Proyecto | ContratoTech |
| Documento | Verificación documental de la propuesta funcional v0.3 |
| Versión | 0.1 |
| Fecha | 23 de noviembre de 2026 |
| Autor | Agente Orquestador |
| Estado | **Verificación interna. No es auditoría ni revisión independiente.** |
| Documento verificado | `resultados/documentacion/Propuesta_Funcional_ContratoTech_v0.3.md` y `.docx` |

> Este informe no aprueba la propuesta. Registra qué se corrigió, qué se
> verificó y qué queda parcial o limitado. La aprobación corresponde al usuario.

## 1. Artefactos y huellas

| Artefacto | Tamaño | SHA-256 |
|---|---|---|
| `Propuesta_Funcional_ContratoTech_v0.3.md` | 113.387 bytes | `8DA27D7D14FFF722C3DA5A8ECACDC0EF494798B8DDF727CF0BD318FAF94A1841` |
| `Propuesta_Funcional_ContratoTech_v0.3.docx` | 52.387 bytes | `5D6C6C3E7417E2A3DA59052D23F42028DC127853ABE4BC841EBE6ED683FAEE15` |

Comprobación de no regresión: la v0.2 permanece intacta.

| Artefacto v0.2 | Tamaño | SHA-256 | Coincide con la revisión de seguridad |
|---|---|---|---|
| `.md` | 100.670 bytes | `1D1E8009EE4F5769BDD55F9ABE5A4D18AE1F1158B918E5933015AD013A18679C` | Sí |
| `.docx` | 47.211 bytes | `0D512E7EE10B6B01A46D13CB6F2634ABE2366F8942863306CBE04129ACA73A9B` | Sí |

## 2. Verificación estructural

| Comprobación | Resultado |
|---|---|
| ZIP del `.docx` íntegro y XML válido | **CONFORME** |
| Partes OOXML presentes | **CONFORME** (`[Content_Types].xml`, `_rels/.rels`, `word/document.xml`, `word/styles.xml`) |
| Tablas generadas | 43 |
| Párrafos | 2.805 |
| Cobertura de texto frente al `.md` | 99,4 % |
| DP-01 a DP-26 | 26/26 |
| AF-01 a AF-08 | 8/8 |
| RSF-01 a RSF-23 | 23/23 |
| RF-01 a RF-27 | 27/27 |
| CU-01 a CU-27 | 27/27 |
| RN-01 a RN-12 | 12/12 |
| CV-01 a CV-21 | 21/21 |
| RP-01 a RP-26 | 26/26 |
| O-01 a O-30 | 30/30 |
| Secciones clave | Presentes |

## 3. Correcciones de la auditoría v0.2

| ID | Sev. | Corrección aplicada | Estado |
|---|---|---|---|
| APF2-01 | Alta | Se retira "A" de O-04, O-05, O-14, O-15, O-16 y O-17. DP-04, CU-06/07/17/26 y CA-RF-05/07/12/17/26 se alinean. La firma queda solo en aceptación, decisión de cambio y cierre, actos con RF o DP de origen. | **Cerrado** |
| APF2-02 | Media | AUD-06 se incorpora a RNF-05/06/11 como condicionado. El mapeo AUD-01 a AUD-13 se declara pendiente en RP-26 y AF-01 se reclasifica como parcial. | **Parcial declarado** |
| APF2-03 | Media | AF-07 se declara parcial; la separación de roles y permisos queda en RP-25. | **Parcial declarado** |
| APF2-04 | Media | CA-CTRL-17 (anotaciones), CA-CTRL-18 (hitos y alertas) y CA-CTRL-21 (actas) sustituyen las referencias inexistentes. | **Cerrado** |
| APF2-05 | Media | §21 remite a este informe; tamaño y SHA-256 se calculan sobre los artefactos finales. | **Cerrado** |
| APF2-06 | Media | CA y RNF que dependen de RP se reclasifican como "Condicionado". | **Cerrado** |
| APF2-07 | Media | §9.3 y CU-26 formulan el cierre como condicional a RP-19; no se afirma bilateralidad. | **Cerrado** |
| APF2-08 | Baja | Se añaden O-28 garantía, O-29 soporte y O-30 alerta; O-27 separa la exportación de reporte de la consulta. | **Cerrado** |
| APF2-09 | Baja | Se añade enmascaramiento de terceros en O-19 y CU-22. | **Cerrado** |

## 4. Correcciones de la revisión de seguridad v0.2

| ID | Sev. | Corrección aplicada | Estado |
|---|---|---|---|
| RSF2-01 | Alta | Máquina de estados (§9.6) y CV-19: edición solo en borrador; tras aprobación o conciliación, solicitud, versión nueva o ajuste registrado. | **Cerrado** |
| RSF2-02 | Alta | Propiedad por parte (§9.7) y CV-20: cada parte edita solo sus datos, representantes y obligaciones; la contraparte lee. | **Cerrado** |
| RSF2-03 | Alta | Prohibición de doble representación (§3.1) y CV-16: dos usuarios distintos por acto bilateral. El cierre queda condicionado a RP-19. | **Cerrado en bilateralidad**; cierre en RP-19 |
| RSF2-04 | Alta | Limitación declarada (§9.8): el MVP no habilita derechos del titular; riesgo R-08 y RP-20. | **Limitación declarada**; no apto para producción con derechos |

## 5. Pendientes que la aprobación debe asumir

| ID | Pendiente | Efecto |
|---|---|---|
| RP-25 | Separar roles y permisos de administración funcional y de seguridad | AF-07 sigue parcial; el doble control es compensatorio |
| RP-26 | Mapear AUD-01 a AUD-13 | AF-01 sigue parcial; la cita depende de los informes que leyeron el DOCX |
| RP-20 | Flujo de derechos del titular | El MVP no es apto para tratamientos que exijan derechos |
| RP-19 | Cierre bilateral o regulación del cierre unilateral | El cierre no se declara bilateral |
| RP-16 | Enmienda de RF-12 y RF-14 para firma simple | La firma queda sujeta a confirmación |
| VP2-02 | 403 auditable o 404 en denegación por membresía | Decisión de producto pendiente |
| VP3-01 | Decisión sin AC-02 miembro | Decisión de producto pendiente |

## 6. Límites

- Esta verificación es interna y documental. **No sustituye** la auditoría ni la
  revisión de seguridad independientes.
- Las revisiones independientes de la v0.3 siguen **NO VERIFICABLES** por el
  límite de uso del proveedor.
- No se verificó la exactitud jurídica de las normas citadas.
- No se renderizó el `.docx` visualmente; se verificó el paquete OOXML y el
  contenido textual.

## 7. Resultado

| Dimensión | Resultado |
|---|---|
| Correcciones APF2-01, 04, 05, 06, 07, 08, 09 | **CONFORME** |
| Correcciones RSF2-01, 02, 03 | **CONFORME** |
| APF2-02 (AF-01) y APF2-03 (AF-07) | **PARCIAL DECLARADO** |
| RSF2-04 (derechos del titular) | **LIMITACIÓN DECLARADA** |
| Revisión independiente | **NO VERIFICABLE** |

La v0.3 es una base documental más consistente y trazable que la v0.2, pero **no
está aprobada**. La aprobación debe aceptar expresamente las dos parcialidades y
la limitación sobre datos personales, o esperar a que se resuelvan.

**Fin del informe.**

## 8. Adenda — 23 de noviembre de 2026

El usuario aprobó la propuesta v0.3, la arquitectura v0.1, las decisiones
técnicas de los módulos 1-3 y los módulos 1-3 como base para continuar el MVP,
con la opción A del paquete de aprobación. La aprobación acepta expresamente
AF-01 y AF-07 como parciales y RSF2-04 como limitación declarada.

Ver `resultados/aprobaciones/acta_aprobacion_definitiva_v1.1.md`. El resultado
técnico de este informe no cambia: la revisión independiente sigue **NO
VERIFICABLE** y no se declara conformidad de Auditoría ni de Seguridad.

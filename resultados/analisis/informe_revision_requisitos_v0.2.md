# Informe independiente de revisión de requisitos

## Proyecto ContratoTech — revisión de la versión 0.1 y generación de la versión 0.2

| Campo | Valor |
|---|---|
| Proyecto | ContratoTech — Gestión de contratos de desarrollo de software |
| Documento revisado | `resultados/informes/ContratoTech_investigacion_gestion_contratos_v0.1.md` (673 líneas, 10 secciones, anexos A–E) |
| Documento generado | `resultados/informes/ContratoTech_investigacion_gestion_contratos_v0.2.md` |
| Fecha | 12 de noviembre de 2026 |
| Autor | Agente Analista |
| Estado | **Requisitos revisados, NO aprobados; pendiente de decisión del usuario.** |
| Autorización | El usuario autorizó la revisión formal y la generación de la v0.2. No existe registro en `resultados/aprobaciones`. |

## 1. Identificación

La revisión se practicó sobre la versión 0.1 del informe académico y catálogo preliminar de ContratoTech. La versión 0.1 no fue modificada: se conservó intacta y se verificó su integridad mediante SHA-256 antes y después del trabajo. La versión 0.2 es un documento nuevo, con el mismo alcance funcional y sin requisitos inventados.

El estado de la versión 0.2 es **“Revisada, pendiente de aprobación del usuario. No aprobada.”** Este informe tampoco aprueba requisitos: documenta hallazgos, correcciones y decisiones que corresponden al usuario.

## 2. Alcance y método de revisión

### 2.1 Alcance

Se revisaron:

- Las 10 secciones y los anexos A–E de la v0.1.
- Las 36 necesidades: 14 funcionales (NF), 9 no funcionales (NNF), 7 de información (NI) y 6 de seguridad (NS).
- Los 27 requisitos funcionales (RF-01 a RF-27) y los 16 no funcionales (RNF-01 a RNF-16).
- Los 4 actores (AC-01 a AC-04), la matriz de permisos y la separación de funciones.
- Las 12 reglas de negocio (RN-01 a RN-12).
- La priorización del MVP y la tabla de iteraciones.
- Las citas, referencias y notas de verificación.

No se revisaron arquitectura, tecnologías, diseño, código ni pruebas, porque no existen en esta fase. No se amplió el alcance funcional ni se crearon módulos, actores o requisitos nuevos.

### 2.2 Método

Para cada requisito se evaluaron ocho atributos: claridad, verificabilidad, coherencia, completitud, trazabilidad, prioridad, duplicidad y supuestos no confirmados. Cada hallazgo recibió:

- **Severidad:** Alta, Media o Baja.
- **Tratamiento:** Corregido, Precisado, Pendiente de decisión o Sin cambio.
- **Estado final:** texto corregido, criterio precisado o requisito condicionado a una DP.

Las decisiones que dependen del usuario no se respondieron. Cuando un criterio no podía cerrarse sin una decisión, el requisito se mantuvo y se marcó como condicionado. No se convirtió una decisión pendiente en un requisito nuevo.

### 2.3 Fuentes y verificación

Se contrastaron el documento revisado y la fuente jurídica `resultados/analisis/investigacion_gestion_contratos_software_v0.1.md`. Para la corrección del Anexo E se consultaron:

- Función Pública, ficha del Decreto 1377 de 2013: https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=53646
- Cancillería, compilación del Decreto 1074 de 2015, Capítulo 25: https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/decreto_1074_2015_pr025.htm

La ficha de Función Pública se verificó directamente el 12 de noviembre de 2026 y registra “Derogado Parcialmente por el Decreto 1081 de 2015”. La página de Cancillería devolvió HTTP 403 al acceso automatizado; su contenido se corroboró en compilaciones oficiales del mismo normograma, que anotan los artículos del Decreto 1377 como compilados en los artículos 2.2.2.25.1.1 y siguientes del Decreto 1074 de 2015. Esta limitación se declara en el apartado 10.

## 3. Resumen ejecutivo

| Indicador | Resultado |
|---|---|
| Requisitos funcionales revisados | 27 |
| Requisitos no funcionales revisados | 16 |
| Necesidades revisadas | 36 |
| Actores revisados | 4 |
| Reglas de negocio revisadas | 12 |
| Hallazgos documentados | 49 |
| Hallazgos de severidad Alta | 11 |
| Hallazgos de severidad Media | 27 |
| Hallazgos de severidad Baja | 11 |
| Hallazgos corregidos | 7 |
| Hallazgos precisados | 22 |
| Hallazgos pendientes de decisión | 20 |
| Requisitos sin hallazgo | 4 (RF-13, RF-24, RNF-02, RNF-12) |
| Decisiones pendientes registradas | 26 (DP-01 a DP-26) |
| Requisitos condicionados | 26 (23 en estado Pendiente y 3 precisados con parámetro pendiente) |
| Requisitos precisados | 15 |
| Requisitos corregidos | 1 |

**Hallazgos por tipo:** citas, referencias o atribuciones 4; contradicciones 5; incompletitud 12; ambigüedad o redacción 10; duplicidad o solapamiento 4; criterio no verificable 6; supuesto no confirmado 4; clasificación de necesidades 1; trazabilidad o convención 3.

**Cambios principales.** Se corrigió la atribución falsa al usuario en el Anexo E y se documentó la derogatoria parcial del Decreto 1377 y su compilación en el Decreto 1074. Se corrigió la referencia ISO/IEC/IEEE 12207:2026. Se identificaron contradicciones de permisos y separación de funciones. Se precisaron criterios de RF-01, RF-03, RF-06, RF-07, RF-09, RF-12, RF-14, RF-17, RF-18, RF-21, RF-25, RF-26, RF-27, RNF-01, RNF-03, RNF-09 y RNF-16. Se actualizó la trazabilidad de NF-10 y se añadieron los anexos F, G y H.

**Conclusión anticipada.** La v0.2 es más clara y trazable que la v0.1, pero no está aprobada. Persisten decisiones de alcance, permisos, plazos, retención y umbrales que solo el usuario puede resolver.

## 4. Matriz de hallazgos

La matriz completa se reproduce en el Anexo F de la v0.2. Se incluye aquí con descripción resumida para que este informe sea autónomo.

| ID | Ubicación | Tipo | Descripción | Severidad | Tratamiento | Estado final |
|---|---|---|---|---|---|---|
| H-01 | Anexo E, num. 5 | Cita/Atribución | Atribuye al usuario la incorporación del Decreto 1377 al Decreto 1074. | Alta | Corregido | Corregido con fuentes oficiales. |
| H-02 | §10 | Cita/Referencia | La referencia ISO 2026 usa la URL de la edición 2017 retirada. | Alta | Corregido | URL IEEE SA y nota de retiro. |
| H-03 | Tabla 3.1 | Cita/Referencia | Fila del Decreto 1377 desactualizada. | Media | Corregido | Derogatoria y compilación añadidas. |
| H-04 | §3.4 | Cita/Atribución | Remite al informe del investigador y mantiene la atribución al usuario. | Alta | Corregido | Párrafo reescrito. |
| H-05 | §7.1–§7.2 | Contradicción | AC-01 dice lectura, pero la matriz le da edición de contratos. | Alta | Pendiente | Condicionado a DP-02. |
| H-06 | §7.1–§7.3 | Contradicción | AC-04 “reporta”, pero no tiene permiso de creación ni módulo. | Alta | Pendiente | Condicionado a DP-03. |
| H-07 | §7.3 | Contradicción | La matriz no garantiza la separación que el texto afirma. | Alta | Pendiente | Condicionado a DP-04. |
| H-08 | RF-12 | Incompletitud | No se define quiénes son las “partes facultadas”. | Alta | Pendiente | Condicionado a DP-01. |
| H-09 | RF-12 | Ambigüedad | “Plazo o precio” no cubre cambios solo de alcance. | Media | Precisado | Términos afectados. |
| H-10 | RF-14, RN-06 | Contradicción | “Criterios o justificación” vs. “criterios cumplidos”. | Media | Precisado | RF-14 alineado. |
| H-11 | RF-14 | Incompletitud | Plazo y silencio no definidos. | Alta | Pendiente | Condicionado a DP-07. |
| H-12 | RF-26, RN-09 | Incompletitud | Liquidación y “estado de obligaciones” ambiguos. | Alta | Pendiente | Condicionado a DP-09. |
| H-13 | RF-27 | Incompletitud | Plazo obligatorio u opcional no definido. | Media | Pendiente | Condicionado a DP-08. |
| H-14 | RF-17 | Redacción | Doble negación en la condición de completitud. | Media | Corregido | Redacción positiva. |
| H-15 | RF-06, RF-07 | Duplicidad | Ambos exigen criterio de aceptación. | Media | Precisado | Frontera delimitada. |
| H-16 | RF-22, RNF-09, RNF-16 | Duplicidad | Auditoría, inmutabilidad, sello e integridad solapados. | Media | Precisado | Responsabilidades delimitadas. |
| H-17 | NF-09, NS-04, NNF-08, NS-02 | Duplicidad | Necesidades de evidencia y auditoría solapadas. | Media | Precisado | Delimitación en §5.5. |
| H-18 | RF-01 | Criterio no verificable | Sesión sin plazo. | Media | Pendiente | Condicionado a DP-25. |
| H-19 | RNF-01 | Criterio no verificable | Intentos y hash sin parámetro. | Media | Precisado | Remisión a DP-25. |
| H-20 | RF-03 | Incompletitud | Secciones obligatorias no enumeradas. | Media | Pendiente | Condicionado a DP-05. |
| H-21 | RF-04, RF-05 | Incompletitud | Duplicidad de partes e inmutabilidad de versión. | Baja | Precisado | Criterios añadidos. |
| H-22 | RF-07 | Ambigüedad | Formato del criterio no definido. | Baja | Precisado | Condición y método. |
| H-23 | RF-08 | Criterio no verificable | “Próximos” sin ventana. | Baja | Precisado | Ventana configurable. |
| H-24 | RF-09, RN-07 | Ambigüedad | Pago individual vs. acumulado; moneda. | Media | Precisado | Pago acumulado y moneda. |
| H-25 | RF-10 | Ambigüedad | Asociación pago–factura opcional. | Media | Pendiente | Condicionado a DP-06. |
| H-26 | RF-11 | Incompletitud | “Tipo” sin catálogo. | Baja | Precisado | Tipos definidos. |
| H-27 | RF-15, RF-19 | Duplicidad | Alertas duplicadas. | Media | Precisado | RF-19 gobierna. |
| H-28 | RF-16 | Incompletitud | Nivel de servicio sin calendario. | Baja | Precisado | Fecha compromiso. |
| H-29 | RF-18, RNF-12 | Incompletitud | Falta rol y categorías de datos. | Media | Precisado | Campos añadidos. |
| H-30 | RF-19 | Ambigüedad | “En la fecha” y canal no definidos. | Media | Pendiente | Condicionado a DP-26. |
| H-31 | RF-20 | Criterio no verificable | “Formato abierto” y “refleja” no medibles. | Media | Pendiente | Condicionado a DP-24. |
| H-32 | RF-21 | Criterio no verificable | No prueba estado ni fecha. | Baja | Precisado | Criterio ampliado. |
| H-33 | RF-22 | Incompletitud | Acciones críticas y campos no definidos. | Alta | Pendiente | Condicionado a DP-10. |
| H-34 | RF-23 | Criterio no verificable | Paquete sin formatos ni índice. | Baja | Pendiente | Condicionado a DP-24. |
| H-35 | RF-25 | Ambigüedad | “Pendientes” y “una sola vista”. | Media | Precisado | Pendientes enumerados. |
| H-36 | RNF-03 | Incompletitud | TLS y cifrado en reposo sin alcance. | Media | Precisado | TLS mínimo y prueba. |
| H-37 | RNF-04, 05, 06 | Supuesto no confirmado | 99,5 %, p95 y volumen sin validar. | Media | Pendiente | Condicionado a DP-12/13. |
| H-38 | RNF-07 | Supuesto no confirmado | 15 minutos y cinco participantes. | Media | Pendiente | Condicionado a DP-18. |
| H-39 | RNF-08 | Supuesto no confirmado | WCAG 2.1 AA sin validar. | Media | Pendiente | Condicionado a DP-17. |
| H-40 | RNF-09 | Incompletitud | Retención sin plazo. | Alta | Pendiente | Condicionado a DP-11. |
| H-41 | RNF-10 | Ambigüedad | API sin formato, autenticación ni versión. | Media | Pendiente | Condicionado a DP-24. |
| H-42 | RNF-11 | Ambigüedad | “Flujos críticos” no definidos. | Baja | Precisado | Remisión a definición. |
| H-43 | RNF-13, 14, 15 | Supuesto no confirmado | RPO/RTO, navegadores y localización. | Media | Pendiente | Condicionado a DP-14/15/16. |
| H-44 | RNF-16 | Ambigüedad | Sincronización y hash sin tolerancia. | Media | Precisado | Tolerancia documentada. |
| H-45 | §5.2, §5.5 | Clasificación | Necesidades formuladas como soluciones. | Media | Precisado | Nota y §5.6. |
| H-46 | Anexo B | Trazabilidad | NF-10 no incluía RF-15. | Baja | Corregido | NF-10: RF-15, RF-19. |
| H-47 | §2.5 | Contradicción | MVP “concilia” pero RF-10 es segunda iteración. | Media | Precisado | Conciliación delimitada. |
| H-48 | §2.6, Tabla 2.3; §4.2 | Trazabilidad | Numeración discontinua de tabla y P-xx. | Baja | Corregido | Tabla 2.3; P-xx documentados. |
| H-49 | Anexo D y G | Trazabilidad | PD y DP sin regla de uso. | Baja | Precisado | Nota de identificadores. |

## 5. Cambios realizados

Los cambios son verificables en la v0.2 y no amplían el alcance:

1. **Portada y control documental.** Se añadieron versión revisada, estado “Revisada, pendiente de aprobación. No aprobada”, control de versiones, resumen ejecutivo y registro de cambios.
2. **Anexo E numeral 5.** Se eliminó la atribución al usuario y se reescribió la nota con las fuentes oficiales. Se añadieron las referencias del Decreto 1074 de 2015 y del Decreto 1081 de 2015.
3. **§3.1 y §3.4.** Se actualizó la fila del Decreto 1377 y se corrigió el párrafo que decía “según el informe del investigador” y “fue indicada por el usuario”.
4. **§10.** Se corrigió la referencia ISO/IEC/IEEE 12207:2026 para que no apunte a la ficha de la edición 2017 retirada; se añadió la ficha de IEEE SA y se marcó la edición 2017 como retirada.
5. **Permisos y actores.** No se cambiaron las decisiones, pero se documentaron las contradicciones: Administrador con edición de contratos (DP-02), Revisor/Auditor sin permiso para emitir observaciones (DP-03) y ausencia de regla de autoaprobación (DP-04). Se corrigió la afirmación de §7.3.
6. **Criterios de RF.** Se precisaron RF-01, RF-03, RF-04, RF-05, RF-06, RF-07, RF-08, RF-09, RF-10, RF-11, RF-12, RF-14, RF-15, RF-16, RF-18, RF-19, RF-20, RF-21, RF-22, RF-23, RF-25, RF-26 y RF-27. Los cambios consisten en condiciones, estados, campos o remisiones a DP; no crean funcionalidades nuevas.
7. **RF-17.** Se sustituyó la doble negación por una redacción positiva con dos condiciones y una declaración de ausencia de terceros.
8. **Criterios de RNF.** Se precisaron RNF-01, RNF-03, RNF-04, RNF-05, RNF-06, RNF-07, RNF-08, RNF-09, RNF-10, RNF-11, RNF-13, RNF-14, RNF-15 y RNF-16. Se identificaron los umbrales no confirmados.
9. **Reglas de negocio.** Se alinearon RN-04, RN-08, RN-09, RN-10 y RN-12 con los requisitos condicionados.
10. **Trazabilidad.** Se corrigió NF-10 para incluir RF-15 y RF-19; se verificó la cobertura bidireccional y se añadió la tabla B.5.
11. **Numeración.** Se renumeró la tabla de problemas de 2.4 a 2.3 y se documentó que los códigos P-02, P-03 y P-07 no existen; no se renumeraron los P-xx.
12. **Anexos nuevos.** Se añadieron el Anexo F (matriz de hallazgos), el Anexo G (decisiones pendientes) y el Anexo H (checklist y resultado por requisito).

## 6. Corrección del Anexo E, numeral 5

### 6.1 Error corregido

La v0.1 afirmaba: “La incorporación al Decreto 1074 de 2015 fue indicada por el usuario y queda como [PEND]”. Esa afirmación es incorrecta: el usuario no indicó la incorporación. La revisión sustituye la atribución por fuentes oficiales y elimina el [PEND] genérico.

### 6.2 Fuentes verificadas

- **Función Pública, ficha del Decreto 1377 de 2013:** https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=53646. La ficha registra “Derogado Parcialmente por el Decreto 1081 de 2015” y la fecha de expedición del Decreto 1377 (27 de junio de 2013).
- **Cancillería, compilación del Decreto 1074 de 2015, Capítulo 25:** https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/decreto_1074_2015_pr025.htm. La compilación reproduce el contenido del Decreto 1377, con artículos 2.2.2.25.1.1 y siguientes y la anotación “(Decreto 1377 de 2013, artículo 1o)”.

La ficha de Función Pública se verificó directamente. La URL de Cancillería devolvió HTTP 403 al acceso automatizado el 12 de noviembre de 2026; la correspondencia de los artículos compilados se corroboró en compilaciones oficiales del mismo normograma. No se inventaron números de artículo del Decreto 1081 de 2015 ni fechas distintas de las registradas.

### 6.3 Redacción final incorporada

> **Decreto 1377 de 2013.** La ficha oficial de Función Pública registra que el Decreto 1377 de 2013 fue derogado parcialmente por el Decreto 1081 de 2015 (Presidencia de la República de Colombia, 2013). Su contenido fue incorporado al Decreto 1074 de 2015, Capítulo 25, que reglamenta parcialmente la Ley 1581 de 2012; la compilación oficial de la Cancillería reproduce sus artículos, entre ellos el 2.2.2.25.1.1 y siguientes, con la anotación “(Decreto 1377 de 2013, artículo 1o)” (Presidencia de la República de Colombia, 2015a). Para el análisis se cita el Decreto 1377 con la precisión de su derogatoria parcial y se remite al Decreto 1074 de 2015 como texto compilado (Presidencia de la República de Colombia, 2015b). No se atribuye al usuario la verificación de esta incorporación. No se verificaron aquí números de artículo del Decreto 1081 de 2015 ni fechas distintas de las registradas en las fichas consultadas. La verificación de la parte vigente y aplicable al caso concreto corresponde a la revisión jurídica.

## 7. Requisitos condicionados a decisiones del usuario

Quedan condicionados 26 requisitos: 23 en estado “Pendiente de decisión” y 3 precisados con un parámetro pendiente (RF-08, RF-18 y RNF-01). No se resolvió ninguno por cuenta del analista.

| DP | Requisitos condicionados | Motivo |
|---|---|---|
| DP-01 | RF-12 | No se sabe si aprueba una o ambas partes. |
| DP-02 | RF-02 | El Administrador podría editar contratos. |
| DP-03 | RF-02 | El Revisor/Auditor no tiene permiso para emitir observaciones. |
| DP-04 | RF-02, RF-12 | Falta regla de separación y autoaprobación. |
| DP-05 | RF-03 | Faltan las secciones obligatorias. |
| DP-06 | RF-10 | La asociación pago–factura es opcional. |
| DP-07 | RF-14 | Faltan plazo y efecto del silencio. |
| DP-08 | RF-27 | Faltan plazo obligatorio y estados. |
| DP-09 | RF-26 | Faltan liquidación y definición de obligaciones. |
| DP-10 | RF-22 | Faltan las acciones críticas. |
| DP-11 | RNF-09 | Falta el plazo de retención. |
| DP-12 | RNF-05, RNF-06 | Falta confirmar el volumen. |
| DP-13 | RNF-04 | Falta confirmar la disponibilidad. |
| DP-14 | RNF-13 | Faltan RPO y RTO. |
| DP-15 | RNF-14 | Faltan navegadores y dispositivos. |
| DP-16 | RNF-15 | Falta el alcance de localización. |
| DP-17 | RNF-08 | Falta confirmar WCAG y su versión. |
| DP-18 | RNF-07 | Falta el protocolo de usabilidad. |
| DP-23 | RF-18 | Falta definir responsable o encargado y categorías. |
| DP-24 | RF-20, RF-23, RNF-10 | Faltan formatos e integraciones. |
| DP-25 | RF-01, RNF-01 | Faltan parámetros de sesión, intentos y TLS. |
| DP-26 | RF-08, RF-15, RF-19 | Faltan anticipación, canal y calendario de alertas. |

## 8. Decisiones pendientes priorizadas

No se responden. Las opciones completas están en el Anexo G de la v0.2.

| ID | Pregunta | Requisitos afectados | Prioridad |
|---|---|---|---|
| DP-01 | ¿Quién aprueba un cambio y se exige una o ambas partes? | RF-12, RF-02, RN-04 | Alta |
| DP-02 | ¿El Administrador edita contratos o solo los lee? | AC-01, RF-02, RN-11 | Alta |
| DP-03 | ¿El Revisor/Auditor emite observaciones en el sistema? | AC-04, RN-12, RF-22 | Alta |
| DP-04 | ¿Se prohíbe la autoaprobación por usuario? | RF-02, RF-12, RF-14 | Alta |
| DP-05 | ¿Qué secciones y campos son obligatorios? | RF-03, RF-06, RN-02 | Alta |
| DP-06 | ¿La asociación pago–factura es obligatoria? | RF-10, RF-09, RN-07 | Media |
| DP-07 | ¿Qué plazo de aceptación y qué efecto tiene el silencio? | RF-14, RF-19, RN-06 | Alta |
| DP-08 | ¿Toda obligación debe tener plazo y qué estados se usan? | RF-27, RF-26, RN-09 | Media |
| DP-09 | ¿Qué compone la liquidación y el “estado de obligaciones”? | RF-26, RN-09 | Alta |
| DP-10 | ¿Qué acciones son críticas para auditoría? | RF-22, RN-10, RNF-09 | Alta |
| DP-11 | ¿Qué plazo de retención aplica? | RNF-09, RNF-12, RF-18 | Alta |
| DP-12 | ¿Cuál es el volumen esperado? | RNF-05, RNF-06, AS-06 | Alta |
| DP-13 | ¿Qué disponibilidad mensual se requiere? | RNF-04 | Media |
| DP-14 | ¿Qué RPO y RTO se aceptan? | RNF-13 | Media |
| DP-15 | ¿Qué navegadores y dispositivos son obligatorios? | RNF-14 | Media |
| DP-16 | ¿La localización se limita a español y Colombia? | RNF-15, AS-01 | Baja |
| DP-17 | ¿Se exige WCAG 2.1 AA o una versión posterior? | RNF-08 | Media |
| DP-18 | ¿Qué protocolo de usabilidad y criterio de éxito se usará? | RNF-07 | Media |
| DP-19 | ¿Se requiere firma electrónica o digital en el MVP? | RF-12, RF-14, AS-05 | Alta |
| DP-20 | ¿El cliente puede ser una entidad pública? | AS-03, §3.5 | Alta |
| DP-21 | ¿Los pagos solo se registran o también se procesan? | RF-09, RF-10, AS-07 | Alta |
| DP-22 | ¿El Revisor/Auditor es un actor obligatorio? | AC-04, AS-10 | Media |
| DP-23 | ¿ContratoTech es responsable o encargado y qué categorías trata? | RF-18, RNF-12, NI-05 | Alta |
| DP-24 | ¿Qué formatos de exportación e integraciones son obligatorios? | RF-20, RF-23, RNF-10 | Media |
| DP-25 | ¿Qué parámetros de sesión, intentos y TLS se adoptan? | RF-01, RNF-01, RNF-03 | Media |
| DP-26 | ¿Con qué anticipación, canal y calendario se generan las alertas? | RF-08, RF-15, RF-19 | Media |

## 9. Verificación de trazabilidad y no duplicidad

### 9.1 Trazabilidad

- Las 14 NF, 9 NNF, 7 NI y 6 NS tienen al menos un requisito asociado (Anexo B.1–B.4).
- Los 27 RF y los 16 RNF declaran una necesidad de origen en las tablas 6.1–6.3.
- No hay requisitos huérfanos ni referencias rotas tras corregir NF-10.
- No se reutilizaron identificadores con otro significado. No se crearon RF, RNF, necesidades, actores ni reglas nuevos.
- Los únicos identificadores nuevos son DP-01 a DP-26, propios de la revisión, y se mapean a PD y a hallazgos.

### 9.2 Duplicidad y solapamiento

- **RF-06/RF-07:** se delimitó. RF-06 estructura el entregable; RF-07 define el criterio. La regla “todo entregable tiene criterio” queda en RF-07.
- **RF-13/RF-14:** no son duplicados. RF-13 registra la entrega y su evidencia; RF-14 decide la aceptación o el rechazo.
- **RF-22/RNF-09/RNF-16/NS-04:** se delimitó. RF-22 registra la acción crítica; RNF-09 protege inmutabilidad y retención; RNF-16 aporta sello de tiempo e integridad; NS-04 es la necesidad de auditoría.
- **NF-09/NS-04:** se delimitó. NF-09 es trazabilidad del expediente; NS-04 es auditoría de seguridad.
- **NNF-08/NS-02:** se delimitó. NNF-08 es cumplimiento y retención; NS-02 son controles técnicos.
- **RF-15/RF-19:** se delimitó. RF-19 gobierna el mecanismo de alertas; RF-15 aporta el vencimiento de garantías.
- No se detectaron dos requisitos con el mismo criterio y la misma finalidad después de las precisiones.

## 10. Limitaciones y confirmación sobre la v0.1

1. **Sin entrevistas ni documentos del proceso real.** `Documentos/entrada` está vacía. El análisis sigue siendo documental y exploratorio.
2. **Sin aprobación del usuario.** No existe registro en `resultados/aprobaciones` y no se creó ninguno.
3. **Sin arquitectura ni tecnología.** No se seleccionaron tecnologías, no se diseñó arquitectura y no se escribió código.
4. **Acceso a la fuente de Cancillería.** La URL oficial devolvió HTTP 403 al acceso automatizado; el contenido se corroboró en compilaciones oficiales del mismo normograma. No se inventaron artículos ni fechas.
5. **Umbrales no confirmados.** Disponibilidad, rendimiento, RPO/RTO, accesibilidad, usabilidad y volumen siguen siendo propuestas.
6. **Alcance jurídico.** Este informe no es asesoría jurídica y no declara cumplimiento normativo.

**Confirmación de integridad.** La v0.1 se conservó intacta. Su SHA-256 antes y después de la revisión es `3145060C4A3DDBF5148607903EED95A51BFAB8A01F56FE2F0ADE66497E69142B`. La fuente jurídica conserva el hash `0C1EC196428FC6D6662A330FAF2254C21F0807E162FF4998396AFD2B1C329833`. No se modificaron `Documentos/entrada`, el informe del investigador, archivos de código, configuración de agentes ni registros de aprobación.

## 11. Conclusión

**Requisitos revisados, NO aprobados; pendiente de decisión del usuario.** La v0.2 corrige errores documentales y jurídicos, precisa criterios y deja 26 decisiones pendientes. No se avanzó a arquitectura, tecnologías, diseño ni desarrollo. La aprobación corresponde exclusivamente al usuario.

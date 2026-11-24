# Auditoría independiente de la organización funcional de ContratoTech

## Informe de auditoría documental — v1.0

| Campo | Valor |
|---|---|
| Identificador | AUD-OF-CT-2026-11-21-01 |
| Tipo | Auditoría documental independiente, solo lectura |
| Fecha | 21 de noviembre de 2026 |
| Auditor | Agente Auditor |
| Documento auditado | resultados/propuestas/ContratoTech_Organizacion_Funcional_y_Estructura_v0.1.md |
| Versión auditada | 0.1 (535 líneas; 43.246 bytes) |
| SHA-256 verificado | 33A8026A06753920F2937965DAA3D323800E9C3B5F891CC0BBF49F6AF4B9E7FF |
| Estado del documento | Propuesta de trabajo. No aprobada. Sin registro de aprobación. |
| Resultado | **NO CONFORME** como base para aprobación. No es una aprobación. |

> Este informe no modifica la propuesta, no aprueba requisitos, módulos, MVP, arquitectura ni desarrollo, y no sustituye al tester, a la revisión de seguridad ni la decisión del usuario.

## 1. Objetivo, alcance, metodología y limitaciones

### 1.1 Objetivo

Determinar si la propuesta funcional v0.1 es internamente coherente, trazable a los requisitos v0.2, respetuosa de la organización funcional que ella misma propone y consistente con la revisión independiente de seguridad, con evidencia suficiente para aceptarla como base de discusión y aprobación.

### 1.2 Alcance

Incluye: catálogo F-01 a F-22; módulos MOD-01 a MOD-09; estructura y navegación; MVP y prioridades; roles y matriz de permisos; seguridad funcional declarada; auditoría; DP-01 a DP-26; trazabilidad RF-F-MOD. Se usan como referencia los 27 RF, 16 RNF, 12 RN, 4 actores, 36 necesidades y 26 DP de la v0.2, AGENTS.md y configuracion/estandares_calidad_seguridad.md.

Excluye: arquitectura técnica, tecnologías, diseño de base de datos, código, pruebas dinámicas, verificación jurídica y aprobación de requisitos. No se audita la v0.2 ni el informe de seguridad como objetos independientes; se usan como contraste.


### 1.3 Metodología

1. Lectura completa de la propuesta (535 líneas) y de las fuentes citadas.
2. Recalculo de SHA-256 y tamaño antes y después de la revisión.
3. Conteo y verificación de IDs RF, F, MOD, prioridades y DP.
4. Contraste de la matriz de permisos con la Tabla 7.2 de la v0.2.
5. Extracción en memoria del DOCX de auditoría (OOXML, solo lectura) para verificar AUD-01 a AUD-13.
6. Contraste con los 23 hallazgos RSF de la revisión de seguridad.
7. Verificación de que no existe registro de aprobación.

No se ejecutó la aplicación, no se instalaron dependencias, no se modificó ningún archivo fuente y no se inventaron resultados.

### 1.4 Limitaciones

| ID | Limitación | Efecto |
|---|---|---|
| L-01 | No hay implementación ni código. | No se verifican controles técnicos; solo coherencia documental. |
| L-02 | La propuesta no está aprobada y las 26 DP siguen abiertas. | Varios hallazgos son condicionados, no incumplimientos definitivos. |
| L-03 | No hubo entrevistas ni documentos del proceso real. | No se valida la operación real. |
| L-04 | La revisión de seguridad es coetánea y no fue incorporada por la propuesta. | Los RSF se contrastan como referencia; no se exige implementarlos en esta fase. |
| L-05 | No se emitió juicio jurídico. | Las referencias normativas son de contraste funcional. |
| L-06 | El DOCX se leyó extrayendo su XML; no se renderizó visualmente. | Se verifica contenido, no maquetación. |


### 1.5 Comprobaciones ejecutadas

| ID | Comprobación | Resultado verificable |
|---|---|---|
| C-01 | SHA-256 y tamaño de la propuesta | 33A8...E7FF; 43.246 bytes; coincide con el valor entregado. |
| C-02 | Conteo de líneas | 535 líneas. |
| C-03 | Conteo de RF en la v0.2 | 27 (RF-01 a RF-27), en las tablas 6.1 y 6.2. |
| C-04 | Conteo de F, MOD y prioridades | 22 F; 9 MOD; 16 P0 + 5 P1 + 1 P2 = 22. |
| C-05 | Conteo de DP | 26 (DP-01 a DP-26), sin duplicados y todas abiertas. |
| C-06 | DOCX de auditoría | Existe; 21.991 bytes; SHA-256 53D8...AB18; contiene AUD-01 a AUD-13. |
| C-07 | Registros de aprobación | resultados/aprobaciones existe y no contiene archivos. |
| C-08 | Auditoría previa de la propuesta | auditoria_propuesta_funcional_v0.1.md existe: 390 bytes, 11 líneas, sin hallazgos ni conclusión. |

## 2. Documentos revisados y hash

| Documento | Ruta | SHA-256 | Uso |
|---|---|---|---|
| Propuesta auditada | resultados/propuestas/ContratoTech_Organizacion_Funcional_y_Estructura_v0.1.md | 33A8026A...4B9E7FF | Objeto de la auditoría. |
| Investigación y requisitos v0.2 | resultados/informes/ContratoTech_investigacion_gestion_contratos_v0.2.md | EA97F350...2D3C6590 | RF, RNF, RN, actores, necesidades y DP. |
| Revisión de requisitos v0.2 | resultados/analisis/informe_revision_requisitos_v0.2.md | 52FA1EAF...EB95A3A8 | Hallazgos H-01 a H-49 y estados. |
| Patrones funcionales CLM | resultados/analisis/patrones_funcionales_gestion_contratos_v0.1.md | 75697C84...FF5B44 | Contraste de agrupación y navegación. |
| Revisión de seguridad | resultados/auditorias/revision_seguridad_propuesta_funcional_v0.1.md | A4215374...C69977C | RSF-01 a RSF-23. |
| Informe de auditoría DOCX | resultados/informes/ContratoTech_Informe_Auditoria_v0.1.docx | 53D8187C...8F42AB18 | AUD-01 a AUD-13, solo lectura. |
| Reglas del proyecto | AGENTS.md | EF08768A...2490336F | Flujo, responsabilidades y aprobaciones. |
| Política de calidad y seguridad | configuracion/estandares_calidad_seguridad.md | 11BE8ACA...3F89C14D | Criterios obligatorios. |

**Hash de la propuesta:** el valor completo es 33A8026A06753920F2937965DAA3D323800E9C3B5F891CC0BBF49F6AF4B9E7FF; coincide exactamente con el entregado y se recalculó al cierre sin cambios.

## 3. Hallazgos

No se identificó severidad crítica. Se registran seis hallazgos altos y dos medios. Todos están en estado **abierto**: no se corrigió nada y no se verificó ninguna corrección.

| ID | Sev. | Ubicación | Evidencia | Impacto | Recomendación | DP/RF |
|---|---|---|---|---|---|---|
| AF-01 | Alta | §12.1; §12 tabla; fuentes de la portada | La propuesta afirma que AUD-01 a AUD-13 "no fueron localizados" y que "no existe informe independiente". El DOCX ContratoTech_Informe_Auditoria_v0.1.docx existe (21.991 bytes; SHA-256 53D8...AB18) y contiene AUD-01 a AUD-13, incluido AUD-08 sobre contradicciones actor-permiso. El DOCX no figura entre las fuentes. Además existe auditoria_propuesta_funcional_v0.1.md (390 bytes), incompleto. | Se rompe la trazabilidad requisitos -> propuesta; se ignora AUD-08, directamente aplicable a §10; el usuario recibe información inexacta sobre la evidencia disponible. | Citar el DOCX; mapear AUD-01 a AUD-13, en especial AUD-08 -> DP-02/03/04 y §10.1; distinguir la auditoría de requisitos v0.2 de la auditoría de esta propuesta; corregir §12.1 y la fila "Auditor"; declarar el stub como incompleto. | AUD-01 a AUD-13; NS-01; RF-02; DP-02/03/04 (RSF-22). |
| AF-02 | Media | §3.1 F-22; §3.3; §13.1 DP-05 | F-22 (administración, plantillas, parámetros y respaldos) es P0 y no tiene RF propio; se justifica como soporte de RF-01/02/03, pero "parámetros" y "respaldos" no se mapean a RF/RNF. Respaldos corresponde a RNF-13/NS-05, que no se citan. "Condicionado DP-05" solo cubre plantillas. | Funcionalidad P0 sin trazabilidad completa; el usuario no puede verificar si es necesidad existente o alcance nuevo; el MVP incluye una capacidad no aprobada como RF. | Dividir F-22 en administración de usuarios/roles (RF-02), plantillas (RF-03/DP-05) y respaldos/parámetros (RNF-13/NS-05); mapear cada parte; obtener aprobación expresa o retirarla del MVP. | RF-01/02/03; RNF-13; NS-05; DP-05. |
| AF-03 | Alta | §8.1 AJ-01; §3.4; §3.1 F-15; RF-25 | AJ-01 reduce el panel a "cambios pendientes, entregas por aceptar, contratos con obligaciones vencidas y contratos por vencer". RF-25 exige cinco pendientes: hitos vencidos, cambios pendientes, entregas por aceptar, pagos sin soporte y garantías por vencer. AJ-01 elimina tres y añade dos que RF-25 no enumera. §3.4 afirma cobertura de los 27 RF sin advertir que RF-25 no se cumple en el MVP. | El MVP no satisfaría el criterio de RF-25; la cobertura es nominal, no efectiva; el usuario podría aprobar un MVP que no cumple un RF de prioridad Alta. | No afirmar cobertura plena de RF-25; declarar cobertura parcial en §3.4 y §8; o mantener los cinco pendientes con datos P0; o tramitar una enmienda formal a RF-25 y obtener aprobación del usuario. | RF-25; RF-08/19; RF-09/10; RF-15/16; DP-26; DP-06. |
| AF-04 | Media | §4 MOD-06/MOD-07; §7; §8.1 | MOD-06 se define "sin crear datos propios", pero F-16 crea hitos y alertas. MOD-07 se define transversal, pero F-21 crea actas y F-20 produce exportación. §7 afirma que MOD-06/07 "leen y consolidan, no son dueños de los datos contractuales". La lista de "qué no se debe duplicar" no incluye hitos, alertas ni actas. | Dos fuentes de verdad posibles para hitos y actas; riesgo de estados paralelos y de que la evidencia no sea única; contradicción interna de la arquitectura funcional. | Declarar hitos como dato contractual de MOD-01 (o de MOD-02 si son entregables) y actas como objeto versionado de MOD-01; dejar en MOD-06/07 solo derivación, indexación, sellado y exportación; añadirlos a la lista de "no duplicar". | RF-08/19; RF-24; NF-01/NF-10; DP-26 (RSF-15/16). |
| AF-05 | Alta | §10.1 matriz; §6; Tabla 7.2 de la v0.2 | La condensación amplía permisos respecto de la Tabla 7.2: MOD-02 da al Cliente C,R,E,A* (v0.2: en entregas solo R,A; en aceptación A,R) y al Desarrollador C,R,E (v0.2: en aceptación solo R); MOD-05 da al Cliente C,R,E,A* también en PI (v0.2: R,A*); MOD-01 da al Administrador E* en obligaciones (v0.2: R). Además MOD-03 permite C+A al mismo rol y §6 prohíbe que AC-03 apruebe sus propios cambios; RF-12 ya prohíbe que apruebe quien registró la solicitud. No hay alcance por contrato u organización. | Autoaprobación y edición de aceptación/entrega por quien no debe; acceso cruzado entre clientes; contradicción con NS-01, DP-04 y RSF-01/03; la matriz no es una simple condensación. | Separar permisos por objeto (alcance, entrega, aceptación) y por contrato; impedir por usuario la autoaprobación; quitar C/E al Cliente en entregas y al Desarrollador en aceptación; alinear MOD-05/MOD-01 con la Tabla 7.2; resolver DP-01/02/03/04 antes del MVP. | NS-01; RF-02/07/09/12/14; DP-01/02/03/04 (RSF-01/03). |
| AF-06 | Alta | §3.1 F-10/F-11; §8 MVP; §2 P-06; RF-09/RF-10 | F-10 (pagos) es P0; F-11 (facturas y soportes) es P1; RF-09 solo exige advertencia por exceso y RF-10 hace opcional la asociación pago–factura (DP-06). El problema P-06 es "pagos sin soporte"; el MVP registra pagos sin soporte obligatorio y no puede mostrar "pagos sin soporte" (RF-25). | El MVP reproduce el problema que dice resolver; saldos y evidencia financiera débiles; riesgo de disputa y de que el panel no cumpla RF-25. | Incluir en el MVP un soporte mínimo obligatorio (recibo, factura o acta) o marcar el pago como "no soportado" y excluirlo del saldo definitivo; separar registro de confirmación; resolver DP-06/DP-21; declarar el riesgo en §8.2. | RF-09/10; RN-07; NS-03/04; DP-06/21 (RSF-09). |
| AF-07 | Alta | §3.1 F-22; §4 MOD-08; §6; §10.1; §11 | El Administrador concentra usuarios, roles, plantillas, parámetros y respaldos con C,R,E,A en MOD-08, E* en MOD-01 (incluidas obligaciones) y consulta de contratos para soporte; no hay doble control, MFA, acceso temporal registrado ni prohibición de autoasignación. Las plantillas no se versionan ni aprueban (RSF-23). | Exceso de poder administrativo; autoasignación de permisos; restauración de respaldos sin control; alteración de plantillas que afecta contratos nuevos; contradicción con NS-01/NS-05/NS-06 y RN-11. | Separar administración de seguridad y administración contractual; doble control para roles, parámetros y restauración; acceso de soporte temporal y auditado; prohibir autoasignación; MFA para privilegiados; versionar y aprobar plantillas. | NS-01/05/06; RNF-01/02/13; RN-11; DP-02/25 (RSF-06/23). |
| AF-08 | Alta | §3.1 F-19; §4 MOD-07; §6 regla 4; §10.1 | F-19 dice "Todos (R)"; MOD-07 da R a los cuatro roles; §6.4 dice que "el historial y la bitácora son de solo lectura para todos los roles". RF-22 limita la consulta y exportación al administrador y al revisor autorizado. No hay alcance por contrato ni registro del acceso a la bitácora. | Exposición de actividad y datos de otros clientes; contradicción directa con RF-22 y NS-04; la bitácora deja de ser evidencia confiable si todos la leen. | Restringir F-19 a AC-01 y AC-04 autorizado; acotar por contrato; enmascarar terceros; registrar el acceso a la bitácora; alinear §6.4 y §10.1 con RF-22. | RF-22; RNF-09; NS-04; DP-03/10/11 (RSF-04). |


### 3.1 Lectura de los hallazgos

- **AF-01 se confirma:** el DOCX existe y contiene AUD-01 a AUD-13. La búsqueda de la propuesta fue incompleta porque se limitó a texto y no abrió el DOCX; además, el DOCX no está en la lista de fuentes. La afirmación "no existe informe independiente" confunde "no existe auditoría de esta propuesta" con "no existe ninguna auditoría".
- **AF-02:** F-22 no es un requisito nuevo en sustancia para usuarios, roles y plantillas, pero sí es un contenedor funcional P0 sin RF y con trazabilidad incompleta para parámetros y respaldos. La justificación es razonable, pero no suficiente para el estándar de "no inventar funcionalidades".
- **AF-03:** AJ-01 es transparente en §8.1 y §8.2, pero la tabla de cobertura §3.4 no refleja la pérdida. RF-25 es Alta y está en el MVP; un panel con cuatro pendientes distintos no cumple su criterio.
- **AF-04:** la contradicción es literal: MOD-06 "sin crear datos propios" y MOD-07 "transversal" frente a F-16, F-21 y F-20. No se define el dueño de hitos, alertas ni actas.
- **AF-05:** los sobrepermisos son concretos frente a la Tabla 7.2. La nota "es una condensación, no una redefinición" no se sostiene: al fusionar objetos se pierden restricciones por objeto.
- **AF-06:** la prioridad es coherente con la v0.2 (RF-09 Alta, RF-10 Media), pero la solución no es coherente con el problema P-06 ni con el valor de evidencia del MVP.
- **AF-07 y AF-08:** son riesgos heredados y abiertos; la propuesta reconoce DP-02/DP-04, pero no la contradicción de la bitácora ni la concentración administrativa.


## 4. Verificación de cobertura

| Elemento | Esperado | Verificado | Resultado |
|---|---|---|---|
| RF | 27 (RF-01 a RF-27) | 27; 19 cubiertos por F P0, 7 por F P1 y 1 por F P2 | CUMPLE con salvedad AF-03 (RF-25 parcial en el MVP). |
| F | 22 (F-01 a F-22) | 22; IDs contiguos; sin duplicados; cada F asignada a un solo MOD | CUMPLE. |
| MOD | 9 (MOD-01 a MOD-09) | 9; IDs contiguos; 22 F asignadas; MOD-09 fuera del MVP | CUMPLE con salvedad AF-04 (propiedad de hitos/actas). |
| Prioridades | 16 P0, 5 P1, 1 P2 | 16 + 5 + 1 = 22; coincide con Alta/Media/Baja de la v0.2 para las 21 F con RF | CUMPLE; F-22 no es comparable (sin RF); AJ-01 no cambia prioridad pero sí alcance (AF-03). |
| DP | 26 (DP-01 a DP-26) | 26; sin duplicados; todas abiertas; ninguna respondida | CUMPLE. |
| RF a F | 27/27, sin RF huérfano | 27/27; F-03, F-14, F-15, F-16 y F-18 cubren dos RF cada una | CUMPLE nominal; F-22 no tiene RF y RF-25 es parcial (AF-03). |
| F a MOD | 22/22, sin F sin módulo | 22/22; MOD-01 (3), MOD-02 (3), MOD-03 (2), MOD-04 (2), MOD-05 (2), MOD-06 (3), MOD-07 (3), MOD-08 (3), MOD-09 (1) | CUMPLE. |
| Problemas | 8 (P-01/04/05/06/08/09/10/11) | 8; coincide con la Tabla 4.1 de la v0.2; no existen P-02, P-03 ni P-07 | CUMPLE. |
| Necesidades | 36 (14 NF, 9 NNF, 7 NI, 6 NS) | 36; coincide con la v0.2 | CUMPLE. |
| RN | 12 (RN-01 a RN-12) | 9 citadas (RN-02/04/05/06/07/09/10/11/12); RN-01/03/08 no se citan | PARCIAL: la sustancia está en F-04/F-05/F-13, pero no hay trazabilidad explícita. |


### 4.1 Observaciones de trazabilidad

- F-10 figura como "Propuesta", pero DP-21 afecta F-10/F-11; F-13 cita DP-23, pero §13.4 indica que DP-11 también la afecta; F-22 cita DP-05, que solo cubre plantillas. Las condiciones DP están incompletas.
- F-22 cita NS-05, pero no RNF-13; el mapa RF a F no incluye RNF y no hay tabla F a RNF.
- La afirmación "27 RF cubiertos exactamente una vez" es correcta en el mapa, pero no mide profundidad ni cumplimiento efectivo en el MVP.
- No hay trazabilidad a pruebas o código porque no existen; no aplica en esta fase. No se debe confundir una propuesta documental con software verificado.

## 5. Contradicciones con seguridad (RSF-01 a RSF-23)

La revisión RSF-CT-2026-11-19-01 registra 23 hallazgos: 10 altos (RSF-01 a RSF-10), 12 medios (RSF-11 a RSF-22) y 1 bajo (RSF-23). La propuesta declara la seguridad como pendiente y no incorpora los RSF. Se contrastan los más relevantes:

| RSF | Hallazgo de seguridad | Qué hace la propuesta | Estado | AF |
|---|---|---|---|---|
| RSF-01 | Autoaprobación permitida porque la separación se define por rol y no por usuario. | La matriz da C+A en MOD-03/04/05; §6 prohíbe que AC-03 apruebe sus propios cambios; DP-04 sigue abierta. | Contradicción interna y con NS-01/DP-04. | AF-05. |
| RSF-03 | No se define pertenencia usuario-contrato ni separación entre organizaciones. | F-02 dice "por rol y contrato", pero la matriz es módulo x rol; F-15/F-17/F-19 usan "Todos"; no hay F de asignación. | Omisión. | AF-05. |
| RSF-04 | Bitácora y auditoría ofrecidas a todos los roles, sin alcance por contrato. | F-19 "Todos (R)"; MOD-07 R a los cuatro; §6.4; RF-22 restringe a administrador y revisor autorizado. | Contradicción directa con RF-22. | AF-08. |
| RSF-06 | El Administrador concentra usuarios, roles, respaldos y lectura, sin doble control. | MOD-08 C,R,E,A; §6 permite consulta para soporte; §11 reconoce el riesgo pero no lo controla. | Omisión y riesgo abierto. | AF-07. |
| RSF-22 | La propuesta afirma que AUD-01 a AUD-13 no existen, pero el DOCX los contiene. | §12.1 y §12; el DOCX existe y AUD-08 aplica a permisos. | Contradicción documental. | AF-01. |
| RSF-09 | El MVP registra pagos sin soporte obligatorio ni verificación independiente. | F-10 P0, F-11 P1; RF-09 solo advierte por exceso. | Coherencia deficiente. | AF-06. |
| RSF-15/16 | MOD-06/07 se declaran transversales, pero crean hitos, alertas, actas y exportaciones. | F-16, F-21 y F-20 contradicen "sin datos propios". | Contradicción con §7. | AF-04. |
| RSF-23 | Plantillas y parámetros sin versionado, aprobación ni historial. | F-22 incluye plantillas; no hay control. | Omisión. | AF-07. |


Los RSF restantes (02, 05, 07, 08, 10, 11 a 14 y 17 a 21) no se incorporan. Varios son funcionales y afectan el MVP: RSF-05 (registro de lecturas y descargas), RSF-07 (exportación), RSF-08 (derechos del titular) y RSF-10 (representantes facultados) son de severidad Alta. La propuesta no los registra como restricciones abiertas, a diferencia de lo que hizo con AUD. No se exige implementar controles técnicos en esta fase, pero sí declarar estos riesgos y resolverlos antes de aprobar el MVP.

## 6. Correcciones necesarias y asuntos no verificables

### 6.1 Correcciones necesarias, en orden de prioridad

1. Corregir §12.1 y §12: citar el DOCX, mapear AUD-01 a AUD-13 (especialmente AUD-08 a DP-02/03/04) y distinguir la auditoría de requisitos v0.2 de la auditoría de esta propuesta (AF-01).
2. Corregir §3.4 y §8: declarar cobertura parcial de RF-25 o tramitar una enmienda formal; no afirmar cobertura plena (AF-03).
3. Corregir §10.1: separar permisos por objeto y por contrato, eliminar los C/E indebidos, impedir la autoaprobación y alinear con la Tabla 7.2 (AF-05).
4. Resolver F-22: dividirla y mapearla a RF-02, RF-03 y RNF-13, o retirarla del MVP (AF-02).
5. Resolver hitos y actas: asignar un dueño contractual y dejar MOD-06/07 como vistas (AF-04).
6. Resolver F-10/F-11: soporte mínimo obligatorio o pago marcado como no soportado; resolver DP-06/DP-21 (AF-06).
7. Resolver la administración: doble control, MFA, acceso temporal auditado y plantillas versionadas (AF-07).
8. Alinear la bitácora con RF-22 y restringirla por contrato (AF-08).
9. Registrar los RSF como restricciones abiertas y no afirmar que no existe revisión de seguridad.
10. Completar la trazabilidad DP en F-10/F-11/F-13/F-22 y la trazabilidad RN-01/03/08.

### 6.2 Asuntos no verificables

- No hay código, pruebas, arquitectura ni implementación: no se verifica comportamiento, rendimiento, seguridad técnica, base de datos ni cobertura de pruebas.
- No hay registro de aprobación: no se puede afirmar que requisitos, módulos o MVP estén aprobados.
- No se verificó el contenido de Documentos/entrada; no se auditó.
- No se verificó la exactitud jurídica de las normas citadas.
- No se renderizó el DOCX visualmente; solo se extrajo y leyó su texto.
- No se verificó la autoría de la propuesta ni la fecha real de sus fuentes; se audita el artefacto entregado.
- No se verificó si el DOCX de auditoría fue emitido antes o después de la propuesta; se verificó su existencia, tamaño, hash y contenido.
- El archivo auditoria_propuesta_funcional_v0.1.md está incompleto y no se puede usar como evidencia de auditoría.


## 7. Pruebas ejecutadas y resultados verificables

No se ejecutaron pruebas dinámicas porque no existe software. Las comprobaciones fueron documentales y de archivo:

| Prueba | Método | Resultado |
|---|---|---|
| P-AUD-01 | Recalcular SHA-256 de la propuesta | 33A8...E7FF; coincide; sin cambios al cierre. |
| P-AUD-02 | Abrir el DOCX como archivo ZIP y extraer word/document.xml | AUD-01 a AUD-13 presentes; sin daño al archivo. |
| P-AUD-03 | Contar IDs con expresiones regulares | 27 RF, 22 F, 9 MOD, 26 DP; sin duplicados. |
| P-AUD-04 | Comparar matriz §10.1 con Tabla 7.2 | Discrepancias de permisos documentadas en AF-05. |
| P-AUD-05 | Buscar archivos en resultados/aprobaciones | Sin archivos; no hay aprobación registrada. |
| P-AUD-06 | Leer el stub de auditoría previa | 390 bytes; sin hallazgos ni conclusión. |

Todas las comprobaciones son reproducibles con los archivos citados. No se declara ninguna prueba funcional como superada.


## 8. Resultado de la auditoría

**NO CONFORME** como base para aprobación de la propuesta funcional v0.1.

Justificación: la propuesta es sólida en organización, separación modular y cobertura nominal, y no presenta errores críticos. Sin embargo, existen seis incumplimientos altos que afectan la validez de la base de aprobación: (1) AF-01, la afirmación de que no existe auditoría es inexacta y omite AUD-01 a AUD-13, lo que rompe la trazabilidad y oculta el hallazgo AUD-08; (2) AF-03, el MVP no cumple RF-25 pese a declarar cobertura plena; (3) AF-05, la matriz de permisos amplía permisos y permite autoaprobación, en contradicción con NS-01 y con la Tabla 7.2. Los otros tres altos son AF-06, AF-07 y AF-08. Se suman dos medios: AF-02 y AF-04.

Esta conclusión no rechaza el proyecto ni los requisitos: rechaza la propuesta v0.1 como base suficiente para aprobar el MVP. Corregidos los ocho hallazgos y verificada la corrección, la propuesta puede volver a auditarse. No se modificó ningún archivo fuente ni se emitió juicio jurídico.

**Firma:** Auditor independiente. **Fecha:** 21/11/2026. **Estado de la propuesta:** no aprobada. **Estado de la auditoría:** cerrada con hallazgos abiertos.

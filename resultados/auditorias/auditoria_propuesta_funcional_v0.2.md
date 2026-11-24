# Auditoría independiente de la propuesta funcional v0.2

| Campo | Valor |
|---|---|
| Identificador | AUD-PF-CT-2026-11-22-01 |
| Tipo | Auditoría documental independiente, solo lectura |
| Fecha | 22/11/2026 |
| Auditor | Agente Auditor independiente |
| Documento auditado | `resultados/documentacion/Propuesta_Funcional_ContratoTech_v0.2.md` y `.docx` |
| Versión auditada | 0.2 |
| Estado del documento | Propuesta de trabajo. **NO aprobada.** Sin registro de aprobación. |
| Resultado | **NO CONFORME** (equivalente a RECHAZADO como base de aprobación; no rechaza el proyecto ni los requisitos) |

> Este informe no modifica la propuesta ni la v0.1, no aprueba requisitos, módulos, MVP, arquitectura ni desarrollo, y no sustituye la revisión jurídica, la revisión de seguridad ni la decisión del usuario.

## 1. Objetivo, alcance, método y limitaciones

### 1.1 Objetivo

Determinar si la propuesta funcional v0.2: (a) incorpora las 26 decisiones aprobadas sin reinterpretarlas; (b) trata los hallazgos AF-01 a AF-08, en especial AF-05, AF-06 y AF-07; (c) mantiene trazabilidad completa RF → F → MOD → RN → CU → CA; (d) conserva coherencia con RN-01 a RN-12; (e) no inventa requisitos, decisiones ni aprobaciones; (f) no modifica la v0.1; y (g) no avanza a arquitectura, tecnologías, diseño técnico ni desarrollo.

### 1.2 Alcance

Incluye: los dos artefactos de la v0.2; las 26 DP; los 27 RF, 16 RNF, 12 RN y 4 actores de la investigación v0.2; los AF-01 a AF-08; los RSF-01 a RSF-23; la matriz de permisos, los 15 controles CV, los 27 CU, los 27 CA, las 23 reglas pendientes RP y los riesgos R-01 a R-06.

Excluye: verificación jurídica, auditoría de seguridad independiente, pruebas dinámicas, rendimiento, accesibilidad real, arquitectura, código y aprobación de la propuesta.

### 1.3 Método

1. Lectura completa del `.md` (1.141 líneas) y extracción OOXML del `.docx`.
2. Recalculo de tamaño y SHA-256 de todos los artefactos.
3. Conteo y verificación de IDs: DP, AF, RSF, RF, RNF, RN, CU, CA, CV, RP.
4. Contraste literal de las 26 decisiones con el registro del usuario.
5. Contraste de la matriz de permisos con los RF de origen y con la Tabla 7.2 de la v0.2.
6. Contraste de AF-01 a AF-08 con las recomendaciones de la auditoría v1.0.
7. Verificación de ausencia de registro de aprobación y de avance técnico.
8. Comprobación de que la v0.1 conserva el SHA-256 registrado en la auditoría v1.0.

No se ejecutó la aplicación, no se instalaron dependencias, no se modificó ningún archivo auditado y no se inventaron resultados.

### 1.4 Limitaciones

| ID | Limitación | Efecto |
|---|---|---|
| L-01 | No existe código, arquitectura ni pruebas ejecutables. | Solo se verifica coherencia documental; no comportamiento. |
| L-02 | El `.docx` se abrió como paquete OOXML y se extrajo su XML; no se renderizó visualmente. | Se verifica contenido, tablas e integridad del paquete; no maquetación ni paginación. |
| L-03 | No se emitió juicio jurídico. | Las normas citadas se contrastan solo como referencias funcionales. |
| L-04 | No hubo entrevistas ni documentos del proceso real. | Los problemas P-01 a P-11 siguen sin validación operativa. |
| L-05 | No existe una línea base anterior a la auditoría v1.0 para la v0.1. | La inmovilidad de la v0.1 se verifica contra el hash registrado el 21/11/2026, no contra un original previo. |
| L-06 | El DOCX de auditoría v0.1 se leyó para verificar AUD-01 a AUD-13; la propuesta declara no haberlo releído (R-05). | La auditoría suple esa lectura, pero no valida la autoría ni la fecha de emisión. |

## 2. Documentos y huellas verificadas

| Documento | Ruta | Tamaño | SHA-256 | Uso |
|---|---|---|---|---|
| Propuesta v0.2 (MD) | `resultados/documentacion/Propuesta_Funcional_ContratoTech_v0.2.md` | 100.670 bytes; 1.141 líneas | `1D1E8009...A18679C` | Objeto auditado |
| Propuesta v0.2 (DOCX) | `resultados/documentacion/Propuesta_Funcional_ContratoTech_v0.2.docx` | 47.211 bytes; 39 tablas | `0D512E7E...ACA73A9B` | Objeto auditado |
| Propuesta v0.1 | `resultados/propuestas/ContratoTech_Organizacion_Funcional_y_Estructura_v0.1.md` | 43.246 bytes; 535 líneas | `33A8026A...4B9E7FF` | Contraste de inmovilidad |
| Registro de decisiones | `resultados/registro_decisiones_usuario_v0.1.md` | 15.241 bytes | `D419AD9C...8426A4F` | 26 DP aprobadas |
| Auditoría v1.0 | `resultados/auditorias/Auditoria_Organizacion_Funcional_ContratoTech_v1.0.md` | 23.669 bytes | `D133FB66...5F310EDF` | AF-01 a AF-08 |
| Revisión de seguridad | `resultados/auditorias/revision_seguridad_propuesta_funcional_v0.1.md` | 30.071 bytes | `A4215374...8C69977C` | RSF-01 a RSF-23 |
| Investigación v0.2 | `resultados/informes/ContratoTech_investigacion_gestion_contratos_v0.2.md` | 101.408 bytes | `EA97F350...2D3C6590` | RF, RNF, RN, AC |
| Auditoría de requisitos (DOCX) | `resultados/informes/ContratoTech_Informe_Auditoria_v0.1.docx` | 21.991 bytes | `53D8187C...8F42AB18` | AUD-01 a AUD-13 |

**Verificación de la v0.1.** El SHA-256 `33A8026A06753920F2937965DAA3D323800E9C3B5F891CC0BBF49F6AF4B9E7FF` coincide exactamente con el registrado en la auditoría v1.0; el tamaño (43.246 bytes) y las 535 líneas también coinciden. No se detectó modificación.

## 3. Comprobaciones ejecutadas

| ID | Comprobación | Resultado verificable |
|---|---|---|
| V-01 | Existencia y apertura del `.docx` | Existe; ZIP íntegro; 6 partes OOXML; `word/document.xml` bien formado. |
| V-02 | Tablas y secciones del `.docx` | 39 tablas; 467 filas; 2.562 párrafos; secciones 1 a 22 presentes. |
| V-03 | Coincidencia `.docx` ↔ `.md` | 755 líneas sustantivas contrastadas; 0 diferencias de contenido tras desescapar `&lt;`/`&gt;`; cobertura 99,33 % (el resto son marcas Markdown y viñetas). |
| V-04 | Conteo de DP | 26 bloques en §5 y 26 filas en §19; IDs DP-01 a DP-26 únicos. |
| V-05 | Contraste de las 26 decisiones | 26/26 coinciden en opción y sentido con el registro; no se detectó reinterpretación de la opción elegida. |
| V-06 | AF tratados | 8 subsecciones §17.1 a §17.8; 8/8 con texto de corrección y estado. |
| V-07 | RSF clasificados | 23 filas; 17 incorporados, 2 mitigados, 1 pendiente de diseño, 3 pendientes de decisión; suma 23. |
| V-08 | Trazabilidad RF | 27 filas; 8 columnas; sin celdas vacías; sin RF huérfano; 27 CU y 27 CA. |
| V-09 | Correspondencia CU ↔ RF ↔ CA | 27 CU únicos; uno por RF; numeración CU-01..27 y CA-RF-01..27 coherente. |
| V-10 | RN, CV y RP | 12 RN; 15 CV; 23 RP; IDs completos y sin duplicados. |
| V-11 | Coherencia RN con decisiones | RN-01 a RN-12 conservan la sustancia de la v0.2 y citan la DP que las parametriza; sin contradicción detectada. |
| V-12 | Registro de aprobación | `resultados/aprobaciones` existe y está vacío; §22 declara que no existe registro; no hay afirmación de aprobación de la propuesta. |
| V-13 | Avance técnico | No se encontraron tecnologías, arquitectura, modelo de datos físico, API detallada ni código; el documento excluye expresamente esos aspectos. |
| V-14 | DOCX de auditoría | Contiene AUD-01 a AUD-13; AUD-08 se refiere a contradicciones actor-permiso; tamaño y hash coinciden con lo citado. |
| V-15 | CA-CTRL | Se detectaron referencias CA-CTRL-06/07/08 que no corresponden a CV-06/07/08 y no existe catálogo CA-CTRL. |
| V-16 | Estados "Cerrado" | Varios CA y RNF se declaran "Cerrado" aunque dependen de RP no resueltas, contra la definición de §12.1. |
| V-17 | Permisos "A" frente a RF | Seis objetos reciben "A" sin que su RF de origen exija aprobación (alcance, criterios, PI, datos, cierre/liquidación). |
| V-18 | Fechas y tamaño del DOCX | §21 declara 47.051 bytes; el artefacto real tiene 47.211. El documento se fecha 21/11/2026 y el archivo se generó el 22/11/2026. |

## 4. Hallazgos

### 4.1 Resumen

Se identifican **9 hallazgos**: 1 de severidad Alta, 6 Medias y 2 Bajas. No se identificó severidad crítica. Todos quedan **abiertos**: la auditoría no corrige nada.

### 4.2 Detalle

| ID | Sev. | Evidencia | Impacto | Recomendación |
|---|---|---|---|---|
| APF2-01 | **Alta** | §9.2 asigna "A" a AC-02 en O-04 (alcance), O-05 (criterios), O-14 (PI), O-15 (datos), O-16 (liquidación) y O-17 (cierre); O-04 además exige firma simple. §11.1 CU-06, CU-07, CU-17 y CU-26 describen aprobación o firma. §5.1 DP-19 extiende la firma a "aceptación o rechazo, aprobación de cambio, cierre". Los RF de origen no exigen aprobación: RF-06 y RF-07 (alcance y criterios), RF-17 (PI), RF-18 (datos) y RF-26 (cierre). RP-16 solo cubre RF-12 y RF-14; RP-19 declara pendiente la bilateralidad del cierre. CV-01 no incluye el alcance y O-04 permite C+A al mismo usuario. | Se añaden actos de aprobación y firma sin RF, DP o RP que los autoricen; la matriz de permisos y los CA dejan de ser trazables; se infringe la regla del proyecto de no inventar requisitos. Es el hallazgo que más afecta la base de aprobación. | Crear nuevas RP (RP-24 y siguientes) para aprobar cada acto (o retirar "A" y firma de esos objetos); alinear CA-RF-06/07/17/18/26, F-05/F-12/F-13/F-14, CU-06/07/17/26 y O-04/05/14/15/16/17; si la firma del cierre se mantiene, ampliar RP-16 y R-02; si el cierre es bilateral, resolver RP-19 antes de afirmarlo. |
| APF2-02 | Media | §17.1 cita el DOCX y mapea AUD-08 a §9 y DP-02/03/04, pero no mapea AUD-01 a AUD-07 ni AUD-09 a AUD-13; §2 afirma "8 de 8 AF tratados"; R-05 reconoce que el binario no se releyó. El DOCX contiene AUD-01 a AUD-13 (verificado) y AUD-06 cuestiona la medibilidad de RNF-05, RNF-06 y RNF-11. | AF-01 queda **parcial**: la corrección central (citar y distinguir artefactos) está hecha, pero la recomendación de mapear los 13 AUD no se cumple y AUD-06 sigue sin tratamiento en RNF-05/06/11. La afirmación "cerrado documentalmente" es más fuerte que la evidencia. | Mapear AUD-01 a AUD-13 o reclasificar AF-01 como parcial; releer el DOCX; incorporar AUD-06 a RNF-05/06/11 con umbrales medibles o marcarlos condicionados. |
| APF2-03 | Media | §9.4 separa "administración funcional" y "administración de seguridad", pero no crea actores ni roles nuevos: O-21 (usuarios/roles), O-23 (parámetros) y O-24 (respaldos) siguen asignados a AC-01. Los controles CV-03/04/05/07/14 son verificables, pero la separación es de funciones, no de permisos. R-04 reconoce que con una sola persona el doble control no es operable. | AF-07 queda **parcial**: se sustituye la separación de funciones por control compensatorio de dos personas. Un mismo AC-01 puede ejercer ambas funciones; la concentración de poder se mitiga, no se elimina. | Crear roles o permisos separados para seguridad y administración contractual, o declarar AF-07 como parcial con control compensatorio explícito y prueba "un solo administrador no completa un cambio crítico". |
| APF2-04 | Media | §5.3 DP-03 verifica las anotaciones con "CA-CTRL-06"; §7.1 verifica hitos y alertas con "CA-CTRL-07" y actas con "CA-CTRL-08"; §12.1 afirma que CA-CTRL-01 a CA-CTRL-15 son, uno a uno, CV-01 a CV-15. Pero CV-06 es soporte/conciliación de pagos, CV-07 es plantillas y CV-08 es registro de accesos; no existe catálogo CA-CTRL. | La trazabilidad de los controles de anotaciones, hitos y actas está rota; un tester podría verificar el control equivocado; el cierre de AF-04 queda debilitado. | Definir el catálogo CA-CTRL o corregir las referencias; crear un CV específico para anotaciones y otro para hitos/actas, o remitir a CV-01/08 correctamente. |
| APF2-05 | Media | §21 declara "Verificado (47.051 bytes...)" para el DOCX; el archivo real tiene 47.211 bytes. El documento se fecha 21/11/2026, pero el `.md` y el `.docx` tienen fecha de archivo 22/11/2026 (12:09). §21 no incluye SHA-256 del DOCX. | La única evidencia de integridad del artefacto no es reproducible; la diferencia sugiere regeneración posterior a la verificación. Afecta la identificación exacta del entregable. | Recalcular tamaño y SHA-256, actualizar §21, alinear la fecha y añadir la huella del DOCX. |
| APF2-06 | Media | §12.1 define "Cerrado" como "el criterio ya puede verificarse" y "condicionado" como dependiente de un parámetro o decisión. Sin embargo, CA-RF-03, CA-RF-10, CA-RF-14, CA-RF-18, CA-RF-19, CA-RF-23, CA-RF-24 y CA-RF-27, y RNF-01/03/04/05/06/07/09/12/14/15/16 se declaran "Cerrado" con residual en RP-01 a RP-14. | Se sobrestima la madurez: varios criterios no pueden ejecutarse hasta que el usuario o el diseño fijen parámetros. El usuario podría interpretar como cerrado lo que sigue condicionado. | Reclasificar como "Condicionado" o separar "definido" de "verificable"; aplicar la definición de §12.1 de forma uniforme. |
| APF2-07 | Media | §9.3 afirma como regla que "Cambio y cierre requieren dos partes"; RP-19 dice "Exigir decisión bilateral en el cierre; RF-26 no la exige; Usuario"; CU-26 admite "cierre unilateral: pendiente de confirmación"; RF-26 no exige bilateralidad. | Se presenta como norma una decisión que el propio documento declara pendiente; contradicción interna y riesgo de reabrir RSF-02. | Alinear §9.3 con RP-19 (formulación condicional) o elevar la decisión al usuario antes de afirmarla; actualizar CU-26 y CA-RF-26. |
| APF2-08 | Baja | La matriz O-01 a O-27 no contiene objetos para garantías (RF-15), solicitudes de soporte (RF-16) ni alertas (RF-19). O-27 da "R" a todos los roles sobre reportes, mientras §5.8 DP-24 afirma que "exportar es un permiso distinto de leer" y CU-20 exige permiso de exportación. | Los permisos de F-18 y F-16 quedan indefinidos; con denegación por defecto, CU-15/CU-16 no tendrían permiso. La exportación de reportes contradice la regla de permiso propio. | Añadir objetos para garantías/soporte y alertas; separar "consultar reporte" de "exportar reporte"; alinear CU-20 y O-27. |
| APF2-09 | Baja | §17.8 afirma que se añade "enmascaramiento de datos de terceros" en la bitácora; solo §5.8 DP-24 y CU-23 lo exigen para la exportación del expediente. O-19 y CU-22 no contienen regla de enmascaramiento. | La afirmación de cierre de AF-08 es más amplia que la regla escrita; la bitácora podría exponer datos de terceros. | Añadir la regla de enmascaramiento a O-19/CU-22 o retirar la afirmación de §17.8. |

### 4.3 Lectura de los hallazgos

- **APF2-01 es el hallazgo decisivo.** La v0.2 corrige los sobrepermisos de AF-05, pero al reorganizar la matriz introduce permisos de aprobación y firma en objetos cuyos RF no los prevén. No es un error de redacción: cambia quién decide y qué evidencia se genera. Debe resolverse antes de cualquier aprobación.
- **AF-01 y AF-07 no están cerrados.** AF-01 se queda en la citación y en AUD-08; AF-07 sustituye la separación de funciones por doble control. Ambos son avances reales, pero no cumplen literalmente la recomendación de la auditoría v1.0.
- **AF-04 se cierra en el modelo de propiedad, pero no en la verificación.** Hitos y actas pasan a MOD-01, pero las referencias CA-CTRL-07/08 no permiten probarlo.
- **AF-05 y AF-06 sí tienen controles verificables.** CV-01 y CV-06 describen pruebas concretas; el residual de AF-05 es O-04 y el de AF-06 es RP-02/RP-10, ambos declarados.

## 5. Estado de AF-01 a AF-08

| AF | Estado en la v0.2 | Verificación de la auditoría | Conclusión |
|---|---|---|---|
| AF-01 | Cerrado documentalmente | Cita el DOCX, distingue auditorías y mapea AUD-08; no mapea AUD-01..13; R-05 | **Parcial** (APF2-02) |
| AF-02 | Cerrado documentalmente | F-22.1/22.2/22.3 con trazabilidad; F-22.3 condicionada a RP-17 | **Cerrado** con residual declarado |
| AF-03 | Cerrado documentalmente | Cobertura parcial de RF-25 declarada; R-01/RP-18 | **Cerrado** con riesgo declarado |
| AF-04 | Cerrado | Hitos y actas en MOD-01; MOD-06/07 solo derivan/sellan | **Cerrado**, con defecto de trazabilidad CA-CTRL (APF2-04) |
| AF-05 | Cerrado con control verificable | Matriz por objeto/contrato; CV-01; sobrepermisos retirados | **Cerrado** con observación O-04 (APF2-01) |
| AF-06 | Cerrado con control verificable | CV-06: soporte mínimo, estado `no soportado`, saldo conciliado | **Cerrado**; prueba completa depende de RP-02 |
| AF-07 | Cerrado con control verificable | CV-03/04/05/07/14; dos funciones, mismo AC-01; R-04 | **Parcial** (APF2-03) |
| AF-08 | Cerrado con control verificable | O-19 restringida; CV-08/11; registro de acceso | **Cerrado**; enmascaramiento no regulado (APF2-09) |

## 6. Requisitos y criterios incumplidos

No hay implementación, por lo que no se puede afirmar incumplimiento de RF de producto. Se incumplen criterios de la auditoría y reglas del proyecto:

1. **AF-01:** no se mapean AUD-01 a AUD-13; la recomendación de la auditoría v1.0 queda parcial.
2. **AF-07:** no se separan roles/permisos de administración de seguridad y administración contractual; se sustituye por control compensatorio.
3. **Regla "no inventar requisitos":** APF2-01 añade aprobaciones y firmas sin RF/DP/RP.
4. **Trazabilidad RF → F → MOD → RN → CU → CA:** estructuralmente completa, pero semánticamente rota para los permisos "A" de APF2-01 y para CA-CTRL-06/07/08 de APF2-04.
5. **Evidencia verificable:** APF2-05 (tamaño del DOCX) y APF2-06 (estados "Cerrado").
6. **Coherencia interna:** APF2-07 (cierre bilateral) y APF2-08 (permisos de P1/exportación).

## 7. Correcciones necesarias, en orden

1. Resolver APF2-01: crear RP para las aprobaciones/firmas de alcance, criterios, PI, datos y cierre, o retirarlas; alinear CA, F, CU y matriz.
2. Completar AF-01: mapear AUD-01 a AUD-13 o reclasificarlo como parcial; tratar AUD-06 en RNF-05/06/11.
3. Resolver AF-07: separar roles/permisos administrativos o declarar el cierre parcial con control compensatorio y prueba específica.
4. Corregir CA-CTRL-06/07/08 y definir el catálogo CA-CTRL o eliminarlo.
5. Recalcular tamaño y SHA-256 del DOCX; actualizar §21 y la fecha.
6. Reclasificar los criterios "Cerrado" que dependen de RP como "Condicionado".
7. Alinear §9.3, CU-26 y CA-RF-26 con RP-19.
8. Añadir objetos de permiso para garantías/soporte y alertas; separar consulta y exportación de reportes.
9. Añadir la regla de enmascaramiento de terceros en la bitácora o retirar la afirmación de §17.8.

## 8. Asuntos no verificables

- No hay código, arquitectura, pruebas ejecutables ni entorno: no se verifica comportamiento, seguridad técnica, rendimiento, accesibilidad real ni cobertura de pruebas.
- No se renderizó el `.docx` visualmente; solo se verificó el paquete OOXML, el XML y el contenido textual.
- No se verificó la exactitud jurídica de las normas citadas.
- No se verificó la autoría real ni la fecha de emisión de los documentos; se audita el artefacto entregado.
- No existe registro de aprobación del usuario para la propuesta v0.2; las 26 DP aprobadas no aprueban este documento.
- No se verificó la operación real ni las necesidades del proceso; los problemas siguen siendo propuestos.

## 9. Resultado

**NO CONFORME** como base para aprobación de la propuesta funcional v0.2.

La v0.2 es una mejora sustantiva: incorpora correctamente las 26 decisiones, declara la cobertura parcial de RF-25, corrige los sobrepermisos de AF-05, introduce el soporte mínimo de pago de AF-06, restringe la bitácora de AF-08 y resuelve la propiedad de hitos y actas de AF-04. Sin embargo, no puede declararse conforme porque:

1. AF-01 y AF-07 quedan parciales.
2. APF2-01 introduce aprobaciones y firmas sin RF de origen, lo que afecta la matriz de permisos y la trazabilidad.
3. Persisten seis hallazgos medios de evidencia, estados y coherencia interna.
4. El propio §21 contiene una cifra de tamaño que no coincide con el artefacto entregado.

Estas correcciones son documentales y acotadas; no exigen rehacer el modelo funcional. Corregidas y verificadas, la propuesta puede volver a auditarse. Este informe no modifica ningún archivo, no emite juicio jurídico y no autoriza arquitectura ni desarrollo.

**Firma:** Auditor independiente. **Fecha:** 22/11/2026. **Estado de la propuesta:** no aprobada. **Estado de la auditoría:** cerrada con hallazgos abiertos.

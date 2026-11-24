# Revisión independiente de seguridad y privacidad
## Propuesta funcional ContratoTech - Organización funcional, módulos, navegación y MVP (v0.1)

| Campo | Valor |
|---|---|
| Identificador del informe | RSF-CT-2026-11-19-01 |
| Tipo | Revisión documental independiente de seguridad y privacidad, solo lectura |
| Fecha | 19 de noviembre de 2026 |
| Autor | Agente de Seguridad |
| Documento revisado | ContratoTech - Organización funcional, módulos, navegación y MVP |
| Versión revisada | 0.1 (Markdown) |
| Ruta revisada | resultados/propuestas/ContratoTech_Organizacion_Funcional_y_Estructura_v0.1.md |
| Tamaño verificado | 43.246 bytes (42,23 KiB) |
| SHA-256 verificado | 33A8026A06753920F2937965DAA3D323800E9C3B5F891CC0BBF49F6AF4B9E7FF |
| Estado del documento revisado | Propuesta de trabajo. No aprobada. Sin registro de aprobación. |
| Resultado | **NO CONFORME** desde seguridad funcional |
| Clasificación | Uso interno - informe de seguridad |

> **Advertencia.** Este informe no modifica la propuesta revisada, no aprueba requisitos, no certifica seguridad, no sustituye la aprobación del usuario y no autoriza arquitectura, tecnología, diseño, código ni desarrollo. Es una revisión documental de riesgos funcionales de seguridad y privacidad. No se ejecutó análisis dinámico, no se revisó código y no se probó ningún control.

---

## 1. Identificación y alcance

### 1.1 Documento revisado

Se revisó la propuesta funcional v0.1 de ContratoTech, que organiza el sistema en 9 módulos (MOD-01 a MOD-09), 22 funcionalidades (F-01 a F-22), una estructura de navegación y un MVP de 16 funcionalidades P0. El documento se declara a sí mismo como propuesta no aprobada y reconoce que su revisión de seguridad está pendiente. Esa declaración es correcta y se mantiene: este informe no la convierte en aprobación.

La revisión se hizo sobre el archivo real, en solo lectura. El hash y el tamaño se registran en la tabla anterior para identificar el artefacto exacto. Al cierre se recalculó el hash para confirmar que no cambió.
### 1.2 Fuentes consultadas y contraste

| Fuente | Uso en esta revisión | SHA-256 verificado |
|---|---|---|
| AGENTS.md | Reglas del proyecto, responsabilidades y flujo de revisión independiente. | EF08768A0FC603F2F81891AD46EA052BB71F4825ABF3E2E340844BCD2490336F |
| configuracion/estandares_calidad_seguridad.md | Política obligatoria de seguridad y calidad. | 11BE8ACA79613F94BA8104A8A84F314477641E415D1D42CF048AC32B3F89C14D |
| resultados/informes/ContratoTech_investigacion_gestion_contratos_v0.2.md | Requisitos RF/RNF/RN, necesidades NS, actores, matriz de permisos y DP-01 a DP-26. | EA97F350D9BE9F0CE78C50E7196DA78EE3E92ADAC62B0CEDB8F1927B2D3C6590 |
| resultados/analisis/patrones_funcionales_gestion_contratos_v0.1.md | Contraste con patrones CLM y recomendaciones de separación de funciones. | 75697C84001B284169027D90C446EB90C6BAAF40EFD06374048A790D25FF5B44 |
| resultados/analisis/informe_revision_requisitos_v0.2.md | Hallazgos H-01 a H-49 y decisiones condicionadas. | 52FA1EAF9418DC99F678213DEF8010F4A7F2924C3CAB32F6068C0A0DEB95A3A8 |
| resultados/informes/ContratoTech_Informe_Auditoria_v0.1.docx | Hallazgos AUD-01 a AUD-13, leídos en solo lectura. | 53D8187CC63625A1B61B183F944EF7D7E29165D89CD6FF87D1F2E16D8F42AB18 |

Ninguna fuente fue modificada. El DOCX de auditoría se abrió extrayendo una copia temporal fuera del proyecto, únicamente para lectura; el original no se alteró.

### 1.3 Alcance incluido

La revisión evalúa la propuesta funcional, no una implementación, en estos frentes:

1. Protección de contratos y documentos: confidencialidad, integridad, versiones, descargas y exportación.
2. Privacidad y datos personales: finalidad, autorización, minimización, retención, derechos del titular, rol de responsable o encargado y datos sensibles.
3. Usuarios, roles y permisos: mínimo privilegio, separación de funciones, autoaprobación, acceso de soporte, administrador y revisor/auditor.
4. Separación de información entre clientes y desarrolladores; acceso por contrato y por usuario, no solo por rol.
5. Funciones sensibles: aprobación de cambios, aceptación o rechazo, pagos y saldos, propiedad intelectual, datos personales, cierre, exportación y auditoría.
6. Trazabilidad: bitácora no editable, autor, fecha, objeto, resultado, sello de tiempo, integridad, consulta y exportación de la bitácora.
7. Riesgos de MOD-06 (seguimiento y reportes) y MOD-07 (evidencia y auditoría) como vistas transversales; evitar estados o datos paralelos.
8. Riesgos de MOD-08 (administración) y del acceso de soporte.
9. Controles funcionales faltantes: segregación de funciones, límites de aprobación, doble control, registro de lecturas y descargas, enmascaramiento, retención, exportación segura, respaldo y restauración, gestión de incidentes y terceros.
10. Coherencia con NS-01 a NS-06, RNF-01, RNF-02, RNF-03, RNF-09, RNF-12, RNF-13, RNF-16 y DP-02, DP-03, DP-04, DP-10, DP-11, DP-23 y DP-25.
### 1.4 Exclusiones

No forman parte de esta revisión:

- Arquitectura técnica, selección de tecnologías, diseño de base de datos, código, configuración de infraestructura y dependencias.
- Pruebas dinámicas, penetración, análisis de vulnerabilidades de software, revisión de código y escaneo de dependencias.
- Verificación de controles técnicos concretos: hashing de contraseñas, TLS, cifrado en reposo, gestión de claves, protección contra inyección, XSS o CSRF. La propuesta no contiene código y no permite verificarlos.
- Asesoría jurídica o certificación de cumplimiento de la Ley 1581 de 2012, la Ley 527 de 1999 u otras normas.
- Aprobación de requisitos, módulos, MVP, arquitectura o desarrollo.
- Aceptación de riesgos en nombre del usuario.

### 1.5 Criterio de severidad aplicado

| Nivel | Criterio funcional |
|---|---|
| Crítica | Permitiría comprometer gravemente todo el sistema o todos los datos, sin condiciones relevantes. |
| Alta | Vulnerabilidad funcional importante que puede producir acceso indebido, exposición de datos, decisiones no autorizadas o pérdida de evidencia, con condiciones plausibles. |
| Media | Debilidad que requiere condiciones adicionales o tiene impacto limitado, pero debe resolverse antes de cerrar el diseño. |
| Baja | Riesgo menor o mejora preventiva. |

La severidad es **riesgo funcional**, no una puntuación CVSS. No mide explotabilidad real porque no hay sistema implementado. Un hallazgo alto puede no ser explotable hoy y, aun así, impedir que la propuesta se acepte como base de seguridad.

---

## 2. Metodología y limitaciones

### 2.1 Método

1. Lectura completa de la propuesta (535 líneas) y de la v0.2 de requisitos (987 líneas).
2. Contraste de cada funcionalidad F con su RF, su módulo, su prioridad y su DP.
3. Revisión de la matriz de permisos por módulo y de las reglas de navegación.
4. Análisis de casos de mal uso: acceso cruzado entre clientes, autoaprobación, cierre unilateral, descarga masiva, exportación con datos de terceros, abuso de administrador, restauración de respaldos y alteración de evidencia.
5. Comprobación de que cada riesgo tiene una funcionalidad, regla o criterio de aceptación que lo trate; cuando no lo tiene, se registra como hallazgo.
6. Contraste con NS-01 a NS-06, los RNF indicados y las DP indicadas.
7. Verificación de los hallazgos AUD-01 a AUD-13 en el DOCX de auditoría, para no repetir la afirmación de que no existen.

La revisión es **documental y estática**. No se ejecutó la aplicación, no se instalaron dependencias y no se inspeccionó código.
### 2.2 Distinción entre riesgo funcional y control técnico

- **Riesgo funcional:** la propuesta no define una regla, un permiso, un flujo o un criterio de aceptación necesario para proteger el contrato, la decisión o el dato. Es lo que este informe puede afirmar.
- **Control técnico:** la implementación concreta (cifrado, hashing, TLS, consultas parametrizadas, antimalware, etc.). No se verificó y no se declara implementado.

Cuando la propuesta enuncia un control técnico sin implementación, se registra como **no verificable**, no como control existente. Esto ocurre, por ejemplo, con RNF-03 (cifrado) y RNF-16 (sello de tiempo e integridad).

### 2.3 Limitaciones

| ID | Limitación | Efecto |
|---|---|---|
| L-01 | No existe implementación ni código. | No se puede verificar ningún control técnico; solo se evalúa el diseño funcional. |
| L-02 | No se ejecutaron pruebas dinámicas ni penetración. | No se afirma explotabilidad real ni ausencia de vulnerabilidades. |
| L-03 | No se revisaron arquitectura, tecnologías, base de datos, infraestructura ni dependencias. | Los riesgos de configuración, cifrado, claves, red y cadena de suministro quedan fuera. |
| L-04 | La propuesta no está aprobada y 26 DP siguen abiertas. | Varios hallazgos dependen de decisiones del usuario; se marcan como pendientes, no como incumplimientos definitivos. |
| L-05 | No hubo entrevistas, contratos reales ni documentos de proceso. | El análisis se basa en el documento y en las fuentes del proyecto; no valida la operación real. |
| L-06 | No se emitió juicio jurídico. | Las referencias a la Ley 1581 y a derechos del titular son de contraste funcional, no asesoría legal. |
| L-07 | El DOCX de auditoría es una auditoría documental, no una auditoría de seguridad. | Sus hallazgos se usan para trazabilidad; no sustituyen esta revisión. |
| L-08 | No se verificó el contenido de Documentos/entrada. | No se sabe si existen contratos, plantillas o datos reales que cambien el riesgo. |
| L-09 | La severidad es funcional y comparativa. | No equivale a CVSS ni a una estimación de probabilidad. |
| L-10 | No se evaluaron controles propios de la futura arquitectura. | La conclusión aplica a la propuesta funcional, no a un sistema construido. |

Todas las fichas de la sección 5 comparten L-01, L-02 y L-03. Las limitaciones específicas se indican solo cuando aportan información distinta.

---

## 3. Resumen ejecutivo

### 3.1 Resultado por severidad

| Severidad | Cantidad | Hallazgos |
|---|---|---|
| Crítica | 0 | Ninguno. No se identificó un compromiso total del sistema en la propuesta funcional. |
| Alta | 10 | RSF-01 a RSF-10. |
| Media | 12 | RSF-11 a RSF-22. |
| Baja | 1 | RSF-23. |
| Total | 23 | — |

No se declara que el sistema sea inseguro ni que exista una vulnerabilidad explotable: no hay sistema. Lo que se declara es que la propuesta, como base funcional de seguridad y privacidad, **no está lista para aceptarse como cerrada**.

### 3.2 Fortalezas verificadas

La propuesta tiene decisiones correctas que deben conservarse:

1. **Fuente única de verdad.** El expediente contractual concentra contrato, versiones, partes, obligaciones, cambios, pagos y evidencia; las bandejas y reportes se declaran vistas, no depósitos de datos (§1, §5, §7).
2. **Versión vigente única e historial inmutable.** F-04 y RF-05 exigen autor, fecha, motivo y conservación de la versión anterior.
3. **Separación entre entrega y aceptación.** F-06 y F-07 se mantienen separadas (AJ-04), lo que reduce el riesgo de que quien entrega se acepte a sí mismo.
4. **Panel acotado en el MVP.** AJ-01 evita mostrar pendientes que dependen de datos P1 y producir listas vacías o datos manuales no auditados.
5. **Límites explícitos.** La propuesta declara que no certifica validez contractual ni cumplimiento de la Ley 1581, y que no sustituye revisión jurídica (§8.2, §11, §14).
6. **Alcance controlado.** Excluye procesamiento de pagos, firma certificada, IA, ERP/CRM y contratación pública del MVP, lo que reduce superficie de riesgo.
7. **Seguridad declarada como pendiente.** No afirma que el sistema sea seguro ni que exista un informe de seguridad; esa transparencia es correcta.
8. **Evidencia y privacidad en P0.** F-19 y F-13 están en el MVP, no diferidas, lo que reconoce su importancia.
9. **Inventario de terceros en PI.** F-12 exige licencia o declaración de ausencia de componentes de terceros.
10. **Sin aprobación simulada.** El documento no afirma aprobación y no existe registro en resultados/aprobaciones.

Estas fortalezas no compensan los hallazgos siguientes, pero evitan un diagnóstico injusto: el problema no es la estructura general, sino la falta de reglas de seguridad y privacidad en los puntos de decisión y acceso.
---

## 4. Tabla de hallazgos

Convenciones: **F** = funcionalidad; **MOD** = módulo; **§** = sección de la propuesta revisada; **DP** = decisión pendiente de la v0.2. La columna Naturaleza distingue riesgo funcional de observación documental. Todas las filas están en estado **Pendiente**: no se corrigió nada y no se verificó ningún cambio.

### 4.1 Hallazgos de severidad alta

| ID | Sev. | Naturaleza | Ubicación | Riesgo | Evidencia | Recomendación funcional | Requisito/DP | Estado |
|---|---|---|---|---|---|---|---|---|
| RSF-01 | Alta | Funcional | §10.1 matriz; F-02, F-07, F-09, F-10, F-12; §13.2 | Una misma persona puede solicitar y aprobar cambios, registrar y validar pagos, o declarar y aceptar PI y datos, porque la separación se define por rol y no por usuario. | La matriz da A* a AC-02 y AC-03 en MOD-03; AC-02 tiene C,R,E,A* en MOD-04 y MOD-05; §10.1 dice que ningún permiso con * está cerrado; DP-04 sigue abierta; MOD-03 reconoce el riesgo de autoaprobación. | Prohibir por usuario la autoaprobación en F-07, F-09, F-10, F-12 y F-14; exigir aprobador distinto y registrar ambas identidades; resolver DP-04 antes del MVP. | NS-01, RNF-02, RF-02, RF-09, RF-12, RF-14, DP-01, DP-04 | Pendiente |
| RSF-02 | Alta | Funcional | F-14; MOD-01; §5 árbol, nodo Cierre; §10.1 | El cierre contractual se modela como edición del contrato y no como decisión de ambas partes; una parte podría cerrar, alterar la liquidación o dejar obligaciones sin responsable. | F-14: cierre con causal y liquidación; árbol: Cierre [Detalle / Edición]; matriz MOD-01: AC-02 y AC-03 con C,R,E; RF-26 no exige aprobación de ambas partes; MOD-01 reconoce cierre prematuro. | Separar el cierre de la edición; exigir decisión de ambas partes o de representantes facultados; congelar liquidación y obligaciones al cerrar; reapertura solo por enmienda controlada y auditada. | RF-26, RN-09, NS-03, NS-04, DP-09 | Pendiente || RSF-03 | Alta | Funcional | F-02, F-15, F-19; §10.1; §11 | No se define la pertenencia usuario-contrato ni la separación entre organizaciones; los roles globales y el revisor/auditor pueden ver contratos ajenos si la asignación no se implementa. | F-02 enuncia permisos por rol y contrato, pero la matriz solo expresa módulo y rol; no hay F de asignación usuario-contrato; §11 afirma permisos por usuario y contrato, pero remite a DP-04, que trata separación de funciones; F-15, F-17 y F-19 usan Todos. | Crear una regla funcional de organización, contrato y membresía; denegar por defecto; aplicar el alcance a listados, búsqueda, panel, reportes, bitácora y exportación; probar con dos clientes y dos desarrolladores. | NS-01, RNF-02, RF-02, RF-21, DP-02, DP-03, DP-04, DP-22 | Pendiente |
| RSF-04 | Alta | Funcional | F-19; MOD-07; §5; §6 regla 4; §10.1 | La bitácora y la auditoría se ofrecen a todos los roles y sin alcance por contrato; se contradice RF-22 y se expone actividad de otros clientes. | F-19: Todos (R); MOD-07: R para los cuatro roles; §6: historial y bitácora de solo lectura para todos; RF-22 limita la consulta y exportación al administrador y al revisor autorizado. | Restringir la bitácora a administrador y revisor autorizado; acotarla por contrato; enmascarar datos de terceros; registrar el acceso a la propia bitácora; alinear F-19 con RF-22. | RF-22, RNF-09, NS-04, DP-10, DP-11 | Pendiente || RSF-05 | Alta | Funcional | F-19; F-17; F-20; §11 riesgo Contratos y documentos | No se exige registrar lecturas, descargas, impresiones ni exportaciones; no habría forma de detectar ni investigar una exfiltración de contratos o datos personales. | F-19 solo menciona acciones críticas, cuya lista depende de DP-10; §11 propone bitácora de consulta y descarga, pero no se traduce en F ni en criterio; F-17 y F-20 exportan sin requisito de registro. | Incluir en el MVP el registro de lectura, descarga, impresión, exportación y accesos denegados, con usuario, contrato, versión, objeto, resultado, origen y fecha; alertar por volumen anómalo. | RF-22, RNF-09, NS-04, DP-10 | Pendiente |
| RSF-06 | Alta | Funcional | F-22; MOD-08; §5 Administración y Configuración; §10.1; §11 | El administrador concentra usuarios, roles, parámetros, respaldos, lectura de contratos y bitácora, sin doble control, sin separación de funciones ni límites al acceso de soporte. | F-22 incluye usuarios, roles, plantillas, parámetros y respaldos; MOD-08 da C,R,E,A a AC-01; §6 admite consulta de contratos para soporte; §11 reconoce el exceso de poder y solo propone separar administración de decisión contractual. | Separar administración de seguridad y administración contractual; doble control para roles, parámetros y restauración; acceso de soporte temporal, justificado y registrado; prohibir la autoasignación de permisos; MFA para privilegiados. | NS-01, NS-05, NS-06, RNF-01, RNF-02, RNF-13, RN-11, DP-02, DP-25 | Pendiente || RSF-07 | Alta | Funcional | F-17; F-20; F-19; §11 riesgo Exportación | La exportación se controla solo por rol y no por contrato; no exige minimización, redacción de datos de terceros, cifrado, vencimiento ni registro de quién exportó. | F-20: paquete con documentos, metadatos e índice autónomo; F-17: reportes exportables para Todos (R); §11: control por rol, formatos e índice, y registro de quién exportó, pero sin F ni criterio que lo exija. | Permiso de exportación distinto del de lectura; exportar solo el contrato autorizado; excluir o enmascarar datos innecesarios; incluir manifiesto y aviso de confidencialidad; cifrar y limitar la vigencia; registrar la exportación. | NS-02, RNF-03, RNF-09, RF-20, RF-23, DP-10, DP-24 | Pendiente |
| RSF-08 | Alta | Funcional | F-13; MOD-05; §11 Datos personales; §13.4 | La privacidad se limita a registrar finalidad, base, categorías, rol, retención y responsable; no hay flujo para derechos del titular, revocatoria, prueba de autorización ni para actuar como encargado. | F-13 solo enumera metadatos; RF-18 y RNF-12 exigen finalidad, base, retención y responsable, pero no acceso, rectificación, supresión, revocatoria ni queja; DP-23 sigue abierta sobre responsable o encargado. | Añadir registro y flujo de solicitudes del titular, prueba de autorización, revocatoria y remisión al responsable; definir si ContratoTech es responsable o encargado antes del MVP; incluir el canal y los plazos. | NS-02, RNF-12, RF-18, DP-11, DP-23 | Pendiente || RSF-09 | Alta | Funcional | F-10; F-11; MOD-04; §8 MVP; §10.1 | El MVP registra pagos y calcula saldos sin soporte obligatorio ni verificación independiente; el cliente registra y aprueba, y la factura queda para P1. | F-10 es P0; F-11 es P1; la matriz da a AC-02 C,R,E,A* en MOD-04; RN-07 solo exige advertencia y justificación cuando el pago acumulado excede el valor; no hay confirmación de recepción ni historial inmutable del saldo. | Exigir en el MVP un soporte mínimo por pago o marcar el pago como no soportado; separar registro de confirmación; impedir que un pago sin soporte altere el saldo definitivo; conservar historial inmutable; doble revisión sobre umbral. | RF-09, RN-07, NS-03, NS-04, DP-06, DP-21 | Pendiente |
| RSF-10 | Alta | Funcional | F-03; F-07; F-09; F-14; §10.1 | Las decisiones contractuales se atribuyen al rol, no a un representante con facultad verificada; cualquier usuario del rol podría aceptar, aprobar o cerrar sin acreditar poder. | F-03 registra partes y representantes; la v0.2 advierte que AC-02 y AC-03 son partes organizacionales y no personas únicas; no hay validación de vigencia o alcance del poder; DP-01 y DP-04 no lo resuelven. | Registrar representantes autorizados, su alcance y vigencia; exigir que quien acepta, aprueba o cierra sea representante vigente de la parte; conservar la acreditación y revocar accesos al vencer. | RF-04, RF-12, RF-14, NS-03, DP-01, DP-04 | Pendiente |
### 4.2 Hallazgos de severidad media

| ID | Sev. | Naturaleza | Ubicación | Riesgo | Evidencia | Recomendación funcional | Requisito/DP | Estado |
|---|---|---|---|---|---|---|---|---|
| RSF-11 | Media | Funcional | F-13; MOD-05; §11 Datos personales; §13.4 | No se distingue el dato sensible ni se aplica minimización; el dato sensible quedaría con el mismo tratamiento que el ordinario. | F-13 exige categorías, pero no marca ni restringe datos sensibles; §11 solo menciona minimización como tratamiento propuesto; la v0.2 recuerda la protección reforzada del artículo 6 de la Ley 1581. | Marcar categorías sensibles; exigir justificación y base reforzada; restringir acceso y enmascarar por defecto; evitar texto libre innecesario; definir retención específica. | NS-02, RNF-12, RF-18, DP-11, DP-23 | Pendiente |
| RSF-12 | Media | Funcional | F-13; F-19; RNF-09; §11 Retención; §13.4 | La retención se registra como metadato, pero no hay proceso de revisión, borrado, anonimización ni bloqueo por litigio; tampoco hay respuesta a la supresión. | F-13 registra retención; DP-11 sigue abierta; RNF-09 exige inmutabilidad y retención documentada, pero no define ejecución; no hay F de disposición final ni de conservación por disputa. | Definir plazo por tipo; revisar y disponer al vencer; conservar por litigio con marca y autorización; documentar el borrado; conciliar retención de evidencia con derechos del titular. | RNF-09, RNF-12, RF-18, DP-11 | Pendiente || RSF-13 | Media | Funcional | F-09; MOD-03; §4 MOD-03; §13.2 | La aprobación de cambios no tiene umbrales por monto, plazo o tipo; un cambio material puede aprobarse con la misma regla que uno menor y sin doble control. | F-09 exige impacto y decisión facultada; MOD-03 ubica los límites por monto o tipo en Futuro; DP-01 y DP-04 siguen abiertas; no se exige evaluación de impacto completa antes de aprobar. | Definir umbrales y tipos; exigir impacto completo antes de decidir; doble aprobación o ambas partes sobre el umbral; bloquear la ejecución hasta la decisión; generar una sola versión enlazada. | RF-11, RF-12, RN-04, DP-01, DP-04 | Pendiente |
| RSF-14 | Media | Funcional | F-07; RN-06; §13.3 DP-07 | El silencio y el plazo de aceptación pueden producir aceptación sin prueba de notificación; no se exige constancia de que el cliente recibió la entrega y el plazo. | F-07 registra decisión, observaciones, plazo y estado; DP-07 no define el efecto del silencio; RN-06 exige criterios u observaciones, pero no notificación; no hay regla de aceptación automática condicionada a acuse. | Definir el silencio de forma conservadora; exigir notificación verificable y acuse; no presumir aceptación sin prueba de recepción; permitir rechazo motivado y conservar la evidencia. | RF-14, RN-06, DP-07 | Pendiente || RSF-15 | Media | Funcional | MOD-06; F-15; F-16; F-17; §1; §7 | MOD-06 se declara sin datos propios, pero F-16 crea hitos y alertas y el administrador edita alertas; los reportes pueden convertirse en una fuente paralela. | MOD-06: dar visibilidad sin crear datos propios; F-16: hitos con responsable y alertas con anticipación y canal; matriz: AC-01 con C,R,E en alertas; §7 dice que MOD-06 lee y consolida; no se define dueño del hito ni estado de la alerta. | Declarar el hito como dato contractual de MOD-01; mantener en MOD-06 solo la derivación y el estado de entrega de la alerta; impedir editar datos contractuales desde MOD-06; marcar reportes como vista no contractual con fecha y filtros. | NF-01, NF-10, NF-11, RF-08, RF-19, RF-20, RF-25 | Pendiente |
| RSF-16 | Media | Funcional | MOD-07; F-19; F-20; F-21; §7 | MOD-07 se presenta como transversal de lectura, pero también conserva actas y produce exportaciones; las actas pueden quedar como evidencia paralela sin inmutabilidad ni confirmación de participantes. | MOD-07: conservar bitácora, integridad, actas y exportación; F-21: acta con fecha, participantes y decisiones ligada a versión; §7: MOD-07 lee y consolida, no es dueño de datos contractuales; no se exige firma o confirmación de participantes. | Tratar el acta como objeto contractual versionado de MOD-01; MOD-07 solo la indexa, sella y exporta; exigir confirmación de participantes; impedir edición después del cierre; incluir versión y fecha en la exportación. | RF-22, RF-23, RF-24, NS-03, NS-04 | Pendiente || RSF-17 | Media | Funcional | F-06; F-20; §11 Contratos y documentos; §5 | El flujo de evidencia no define tipo, tamaño, revisión antimalware, cuarentena, hash de carga, clasificación ni autorización de descarga; un archivo malicioso o alterado puede distribuirse como evidencia. | F-06 solo vincula entrega, entregable, versión y evidencia; F-20 exporta documentos; §11 propone acceso por contrato y bitácora de descarga, pero no hay F que lo exija; no hay clasificación de confidencialidad. | Definir formatos y tamaños permitidos; revisar antes de publicar; cuarentena; hash al cargar; almacenamiento inmutable; autorización por contrato; marcar confidencialidad y agua digital con usuario y fecha; registrar descarga. | NS-02, NS-03, RNF-03, RNF-16, RF-13, RF-23 | Pendiente |
| RSF-18 | Media | Funcional | F-19; NS-03; RNF-16; §11 | La bitácora se declara no editable e íntegra, pero no se define cómo se verifica la integridad ni cómo se detecta una alteración o un sellado retroactivo. | F-19: bitácora no editable, sello de tiempo e integridad; §11: mecanismo pendiente, cita H-44; RNF-16: hash u otro mecanismo documentado; no hay requisito de verificación periódica ni de exportación con prueba. | Exigir un requisito funcional de integridad verificable; fuente de tiempo confiable; verificación periódica y al exportar; registro del resultado; procedimiento de investigación si falla; conservar la prueba con la exportación. | RNF-16, NS-03, NS-04, RF-22, DP-10, DP-11 | Pendiente || RSF-19 | Media | Funcional | F-01; F-02; F-22; §13.5 DP-25 | No se exige segundo factor para administración, exportación o cambio de roles, ni ciclo de vida de cuentas, recertificación o revocación inmediata al cambiar de rol. | F-01: credenciales y sesión controlada; F-22: usuarios y roles; DP-25 sigue abierta sobre sesión, intentos y TLS; no hay requisito de MFA, cuenta única, baja oportuna ni revisión periódica de accesos. | Exigir cuentas únicas; MFA para privilegiados y exportación; alta, cambio y baja con revocación inmediata; recertificación periódica; invalidar sesiones al cambiar rol; alertar por acceso anómalo. | NS-06, RNF-01, RF-01, RF-02, DP-25 | Pendiente |
| RSF-20 | Media | Funcional | F-16; F-19; §13.3 DP-26 | Las alertas pueden enviarse por canal externo con datos del contrato o de personas, sin verificación del destinatario ni minimización del contenido. | F-16: alertas con anticipación y canal; DP-26 no define contenido ni destinatario; no hay regla de mensaje genérico, enlace autenticado, verificación o registro de entrega; una alerta puede revelar una disputa o un dato personal. | Enviar avisos genéricos con enlace autenticado; no incluir datos sensibles en el mensaje; verificar destinatario; permitir configurar canal; registrar entrega y fallo; no reenviar a direcciones no verificadas. | NS-02, RF-19, DP-26 | Pendiente || RSF-21 | Media | Funcional | Transversal; §11; F-12; §13.4 | La propuesta no incluye registro de incidentes ni gestión de proveedores y encargados; no hay inventario de terceros, debido diligencia, acuerdo de tratamiento ni notificación de brechas. | Las 22 F no incluyen incidentes ni terceros; F-12 solo inventaría componentes de software y licencias; NS-02 y RNF-12 no tienen flujo operativo; DP-23 y DP-24 no cubren proveedores. | Añadir, aunque sea manual en el MVP, registro de incidentes con detección, contención, notificación y cierre; inventario de proveedores y encargados con finalidad, ubicación, contrato y revisión; enlazar con DP-23. | NS-02, RNF-12, NNF-08, DP-23, DP-24 | Pendiente |
| RSF-22 | Media | Documental | §12.1; §10.1; §11; DOCX de auditoría v0.1 | La propuesta afirma que AUD-01 a AUD-13 no fueron localizados, pero el DOCX de auditoría existe y los contiene; AUD-08 es directamente relevante para permisos y no se usa. | §12.1: no aparece ningún identificador AUD y el contenido no fue localizado; el DOCX resultados/informes/ContratoTech_Informe_Auditoria_v0.1.docx contiene AUD-01 a AUD-13; AUD-08 describe contradicciones actor-permiso; el DOCX no figura entre las fuentes de la propuesta. | Citar el DOCX de auditoría; mapear AUD-08 a DP-02, DP-03 y DP-04; aclarar que AUD-01 a AUD-13 son hallazgos documentales, no vulnerabilidades de seguridad; corregir la afirmación en la próxima versión. | AUD-01 a AUD-13, NS-01, DP-02, DP-03, DP-04 | Pendiente |
### 4.3 Hallazgo de severidad baja

| ID | Sev. | Naturaleza | Ubicación | Riesgo | Evidencia | Recomendación funcional | Requisito/DP | Estado |
|---|---|---|---|---|---|---|---|---|
| RSF-23 | Baja | Funcional | F-22; F-03; MOD-08; §13.1 DP-05 | Las plantillas y parámetros son administrados por una sola persona sin versionado, aprobación, comparación ni registro de cambio; una alteración puede introducir cláusulas o secciones obligatorias no revisadas en contratos nuevos. | F-22 incluye plantillas, parámetros y respaldos; F-03 crea contratos desde plantilla; DP-05 define secciones obligatorias; no hay F de aprobación o historial de plantilla. | Versionar plantillas; exigir aprobación y comparación antes de publicar; impedir borrar versiones usadas; registrar autor y motivo; permitir consultar qué contratos usaron cada versión. | RF-03, RN-02, DP-05 | Pendiente |

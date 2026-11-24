# ContratoTech — Propuesta funcional v0.3

## Usuarios, funcionalidades, reglas de negocio, casos de uso y trazabilidad

| Campo | Valor |
|---|---|
| Proyecto | ContratoTech — Gestión de contratos de desarrollo de software |
| Documento | Propuesta funcional: usuarios, problemas, objetivos, funcionalidades, módulos, reglas, casos de uso y trazabilidad |
| Versión | 0.3 |
| Fecha | 23 de noviembre de 2026 |
| Autor | Agente Analista |
| Estado | **Propuesta de trabajo v0.3. NO aprobada.** Corrige los hallazgos de la auditoría y de la revisión de seguridad sobre la v0.2. |
| Sustituye a | `resultados/documentacion/Propuesta_Funcional_ContratoTech_v0.2.md` (v0.2, que **permanece intacta** y no se modifica) |
| Ruta | `resultados/documentacion/Propuesta_Funcional_ContratoTech_v0.3.md` |
| Alcance | Organización funcional, requisitos funcionales, reglas de negocio, permisos, casos de uso y criterios de aceptación. **No** selecciona tecnologías, **no** diseña arquitectura, **no** autoriza desarrollo. |
| Decisiones incorporadas | 26 de 26 (DP-01 a DP-26), según `resultados/registro_decisiones_usuario_v0.1.md` |
| Registro de aprobación | **No existe.** Este documento no lo crea. |

> **Advertencia de estado.** Este documento es una **propuesta de trabajo**. No aprueba requisitos, módulos, MVP ni alcance; no declara aprobaciones del usuario; no sustituye la revisión jurídica ni la revisión de seguridad. Las 26 decisiones DP se incorporan porque el usuario las aprobó expresamente como decisiones iniciales para el MVP; su incorporación **no** aprueba este documento. Las reglas y controles marcados como **derivados** son propuestas del analista que implementan una decisión ya tomada y **requieren aprobación como requisitos**.

## Control de versiones

| Versión | Fecha | Autor | Descripción | Estado |
|---|---|---|---|---|
| 0.1 | 19/11/2026 | Agente Analista | Organización funcional F-01 a F-22, MOD-01 a MOD-09, estructura, navegación, MVP y 26 DP abiertas. Auditada: **NO CONFORME** (AF-01 a AF-08). | Propuesta, no aprobada. |
| 0.2 | 21/11/2026 | Agente Analista | Incorpora las 26 decisiones aprobadas, corrige AF-01 a AF-08, resuelve 4 tensiones, añade matriz por objeto, controles CV, catálogo CU y trazabilidad completa. | **Propuesta de trabajo. NO aprobada.** |
| 0.3 | 23/11/2026 | Agente Analista | Corrige APF2-01 a APF2-09 y RSF2-01 a RSF2-04: retira aprobaciones y firmas sin RF, añade máquina de estados, propiedad por parte, bilateralidad con usuarios distintos, objetos de garantía/soporte/alerta, catálogo CV ampliado y estados condicionados. | **Propuesta de trabajo. NO aprobada.** |

### Changelog v0.1 → v0.2

| ID | Cambio | Motivo | Sección |
|---|---|---|---|
| CH-01 | Se incorporan las 26 decisiones aprobadas, cada una con efecto, regla derivada, verificación y residual. | DP-01 a DP-26 aprobadas | §5 |
| CH-02 | Se sustituye la afirmación "no existe informe de auditoría ni de seguridad" por la citación de los informes existentes y su distinción. | AF-01, RSF-22 | §1.4, §17.1 |
| CH-03 | Se cita `ContratoTech_Informe_Auditoria_v0.1.docx` como fuente y se mapea AUD-08 a DP-02/03/04. | AF-01 | §17.1 |
| CH-04 | F-22 se desdobla en F-22.1 (usuarios y roles), F-22.2 (plantillas y parámetros) y F-22.3 (respaldos), con trazabilidad propia. | AF-02 | §6.2 |
| CH-05 | Se declara **cobertura parcial** de RF-25 en el MVP; se elimina la afirmación de cobertura plena. | AF-03 | §6.3, §12.3 |
| CH-06 | Hitos y actas pasan a ser datos contractuales de MOD-01; MOD-06 y MOD-07 solo derivan, indexan, sellan y exportan. | AF-04, RSF-15/16 | §7 |
| CH-07 | La matriz de permisos se reorganiza **por objeto y por contrato**; se retiran los C/E indebidos del Cliente en entregas, del Desarrollador en aceptación y del Administrador en obligaciones. | AF-05, RSF-01/03 | §9.2 |
| CH-08 | Se incorpora el soporte mínimo de pago al MVP y el estado de conciliación; un pago no soportado no computa en el saldo conciliado. | AF-06, RSF-09, DP-06, DP-21 | §5.4, §6.2 |
| CH-09 | Se añaden doble control administrativo, MFA privilegiado, prohibición de autoasignación, acceso de soporte temporal y plantillas versionadas. | AF-07, RSF-06/23, DP-02/25 | §9.4, §10 |
| CH-10 | La bitácora se restringe a AC-01 y AC-04 autorizado, acotada por contrato y con registro de acceso. | AF-08, RSF-04, RF-22 | §8, §9.2 |
| CH-11 | Nuevo catálogo de controles verificables CV-01 a CV-15, con método de verificación. | AF-05/06/07, RSF | §9.5 |
| CH-12 | Nuevo catálogo de casos de uso CU-01 a CU-27 derivado de los 27 RF, con flujo, alternativas y criterio. | Vacío de la v0.1 | §11 |
| CH-13 | Trazabilidad completa RF → F → MOD → RN → CU → CA (27 filas). | Vacío de la v0.1 | §12 |
| CH-14 | RN-01 a RN-12 alineadas con las decisiones; se citan RN-01, RN-03 y RN-08, ausentes en la v0.1. | Auditoría §4 | §10.1 |
| CH-15 | Nueva tabla de cobertura RSF-01 a RSF-23. | Auditoría §5 | §16 |
| CH-16 | Se resuelven documentalmente las 4 tensiones entre decisiones. | Registro §1.2 | §13 |
| CH-17 | RNF con los valores decididos (disponibilidad, RPO/RTO, navegadores, localización, accesibilidad, usabilidad). | DP-12 a DP-18, DP-25 | §14 |
| CH-18 | MVP: F-11 entra como soporte mínimo; F-22.3 queda condicionada; el recuento P0 pasa de 16 a 17. | AF-06, AF-02 | §6.3 |
| CH-19 | Nuevas secciones "Reglas pendientes", "Hallazgos abiertos" y "Lo que no autoriza este documento". | Vacíos de la v0.1 | §15, §18, §20 |
| CH-20 | Se conserva la v0.1 sin cambios; este documento es un archivo nuevo. | Instrucción del usuario | — |

### Changelog v0.2 → v0.3

| ID | Cambio | Motivo | Sección |
|---|---|---|---|
| CH-21 | Se retira "A" de O-04, O-05, O-14, O-15, O-16 y O-17; la firma queda solo en aceptación, decisión de cambio y cierre. | APF2-01 | §5.3, §9.2, §11.1, §12.1 |
| CH-22 | Se añade máquina de estados por objeto: E solo en borrador; tras aprobación o conciliación, cambio por solicitud y versión nueva; CV-19. | RSF2-01 | §4, §9.2, §9.6, §9.5 |
| CH-23 | Propiedad por parte: cada parte edita solo sus datos, representantes y obligaciones; CV-20. | RSF2-02 | §3.1, §9.2, §9.7, §9.5 |
| CH-24 | Prohibición de doble representación y bilateralidad con usuarios distintos; CV-16; cierre condicionado a RP-19. | RSF2-03 | §3.1, §9.3, §9.5, §11.1 |
| CH-25 | Se declara la limitación del MVP sobre derechos del titular; riesgo R-08; RP-20. | RSF2-04 | §9.8, §16, §18 |
| CH-26 | Nuevos objetos O-28 garantía, O-29 soporte y O-30 alerta; O-27 separa la exportación de reporte de la consulta. | APF2-08 | §9.2 |
| CH-27 | Se corrigen las referencias CA-CTRL-06/07/08 a CA-CTRL-17/18/21 y se amplía el catálogo CV a 21. | APF2-04 | §5.3, §7.1, §9.5, §12.1 |
| CH-28 | Se reclasifican como "Condicionado" los CA y RNF que dependen de RP. | APF2-06 | §12.1, §14 |
| CH-29 | AF-01 y AF-07 se declaran parciales; AUD-06 se incorpora como condicionado; se añaden RP-25 y RP-26. | APF2-02, APF2-03 | §17, §15, §18 |
| CH-30 | Se añade enmascaramiento de datos de terceros en O-19 y CU-22. | APF2-09 | §9.2, §11.1, §17.8 |
| CH-31 | Se elimina la afirmación de cierre bilateral como norma; se formula condicional a RP-19. | APF2-07 | §9.3, §11.1, §12.1 |
| CH-32 | Tamaño y huellas del artefacto se trasladan a un informe de verificación separado para evitar autorreferencia. | APF2-05 | §21 |

---

## 1. Objeto, alcance y método

### 1.1 Objeto

Definir la propuesta funcional de ContratoTech para el MVP y las iteraciones siguientes: qué usuarios intervienen, qué problemas se atienden, qué funcionalidades y módulos se proponen, qué reglas de negocio rigen las decisiones, qué permisos y controles las hacen verificables y cómo se traza cada requisito hasta un criterio de aceptación.

### 1.2 Alcance

Incluye: actores, problemas, objetivos derivados, 22 funcionalidades (F-01 a F-22, con F-22 desdoblada), 9 módulos (MOD-01 a MOD-09), 12 reglas de negocio (RN-01 a RN-12), 21 controles (CV-01 a CV-21), 27 casos de uso (CU-01 a CU-27), criterios de aceptación (CA), matriz de permisos por objeto y trazabilidad completa.

Excluye: arquitectura, tecnologías, modelo de datos físico, API, interfaz detallada, código, estimación de esfuerzo o costo, verificación jurídica y aprobación.

### 1.3 Método

1. Lectura del registro de decisiones aprobadas (26/26).
2. Contraste de la propuesta v0.1 con la auditoría independiente (AF-01 a AF-08) y la revisión de seguridad (RSF-01 a RSF-23).
3. Verificación de los 27 RF, 16 RNF, 12 RN, 4 actores y 36 necesidades de la v0.2.
4. Incorporación de cada decisión con su efecto normativo, regla derivada y verificación.
5. Construcción de la matriz por objeto, los controles, los casos de uso y la trazabilidad.
6. Registro separado de lo que no puede cerrarse sin diseño técnico o sin decisión del usuario.

### 1.4 Fuentes

| Fuente | Uso | Estado |
|---|---|---|
| `resultados/registro_decisiones_usuario_v0.1.md` | 26 decisiones aprobadas y 4 tensiones | Vigente |
| `resultados/informes/ContratoTech_investigacion_gestion_contratos_v0.2.md` | RF-01 a RF-27, RNF-01 a RNF-16, RN-01 a RN-12, AC-01 a AC-04, necesidades y Anexo G | Vigente, no aprobado |
| `resultados/propuestas/ContratoTech_Organizacion_Funcional_y_Estructura_v0.1.md` | Base funcional a corregir | Auditada, NO CONFORME |
| `resultados/auditorias/Auditoria_Organizacion_Funcional_ContratoTech_v1.0.md` | AF-01 a AF-08 | Cerrada con hallazgos abiertos |
| `resultados/auditorias/revision_seguridad_propuesta_funcional_v0.1.md` | RSF-01 a RSF-23 | NO CONFORME |
| `resultados/informes/ContratoTech_Informe_Auditoria_v0.1.docx` | AUD-01 a AUD-13 (citado por referencia; ver §17.1) | Existe; no releído en esta elaboración |
| `resultados/inventario_documental_v0.1.md` | Inventario y faltantes | Borrador |
| `AGENTS.md` | Reglas del proyecto | Vigente |

Ninguna fuente fue modificada.

---

## 2. Resumen ejecutivo

ContratoTech se organiza como un **expediente contractual único**: contrato, versiones, partes, obligaciones, alcance, entregables, hitos, cambios, entregas, aceptaciones, pagos y soportes, propiedad intelectual, datos personales, actas y evidencia. El expediente es la fuente de verdad; las bandejas, el panel, la búsqueda y los reportes son **vistas de trabajo**, no depósitos de datos nuevos.

Las 26 decisiones aprobadas no solo parametrizan el modelo: **cambian su alcance**. Las cinco que más lo modifican son:

1. **DP-04 (reglas por módulo)** convierte la separación de funciones en una prohibición de autoaprobación **por usuario**, no por rol. Sin ella, la matriz de la v0.1 permitía que la misma persona solicitara y aprobara.
2. **DP-21 (registrar y conciliar) + DP-06 (soporte por tipo)** obligan a separar *registro* de *conciliación* y a introducir el estado "no soportado", que excluye el pago del saldo conciliado.
3. **DP-02 (metadatos)** acota la edición del Administrador a una lista cerrada de metadatos operativos, con doble control y sin aprobación.
4. **DP-22 (auditor opcional) + DP-19 (firma simple)** dejan la revisión como función opcional y añaden firma electrónica simple a las decisiones contractuales.
5. **DP-25 (sesión/TLS estrictos) + DP-07 (silencio que no produce efecto)** endurecen el acceso y eliminan la aceptación tácita.

| Indicador | v0.1 | v0.3 |
|---|---|---|
| Decisiones incorporadas | 0 de 26 | **26 de 26** |
| Funcionalidades | 22 | 22 (F-22 desdoblada en 3) |
| Módulos | 9 | 9 |
| Reglas de negocio citadas | 9 de 12 | **12 de 12** |
| Casos de uso | 0 | **27** |
| Controles verificables | 0 | **21** |
| Hallazgos de auditoría tratados | 0 de 8 | **8 de 8** (6 cerrados; AF-01 y AF-07 parciales) |
| Hallazgos de seguridad tratados | 0 de 23 | **23 de 23** clasificados |
| Trazabilidad RF → CA | Nominal | **27/27 con RN, CU y CA** |

**Corrección principal.** La v0.1 afirmaba cobertura plena de los 27 RF. La v0.3 mantiene la declaración de la v0.2: **cobertura parcial de RF-25** (panel): en el MVP se muestran 3 de los 5 pendientes que enumera el requisito; los otros 2 dependen de RF-08 y RF-15 (segunda iteración). No se enmienda RF-25: la decisión queda al usuario.

---

## 3. Usuarios, problemas y objetivos

### 3.1 Usuarios y actores

| ID | Actor | Naturaleza | Función en el sistema | Límite explícito | Decisión aplicada |
|---|---|---|---|---|---|
| AC-01 | Administrador | Actor confirmado por la descripción inicial; sin aprobación registrada | Operación, usuarios, roles, plantillas, parámetros y respaldos | No aprueba contenido contractual; edita solo metadatos operativos; no se autoasigna roles | DP-02 (b), DP-04 (c) |
| AC-02 | Cliente | Parte organizacional; puede haber varias personas | Alcance, aceptación, pagos, PI, datos y aprobación de cambios | No registra entregas ni edita aceptaciones; no aprueba sus propias solicitudes | DP-01 (b), DP-04 (c), DP-20 (a) |
| AC-03 | Desarrollador | Parte organizacional; puede haber varias personas | Alcance propuesto, entregas, solicitudes de cambio, soporte y componentes de terceros | No acepta entregas ni edita aceptaciones; no aprueba sus propias solicitudes | DP-01 (b), DP-04 (c) |
| AC-04 | Revisor/Auditor | Actor **opcional** por contrato | Consulta, anotaciones y exportación de evidencia | No crea, edita ni aprueba; no modifica datos contractuales | DP-22 (b), DP-03 (b) |

**Distinción usuario / parte.** AC-02 y AC-03 son partes organizacionales, no personas únicas. El sistema distingue **usuario** (identidad autenticada), **parte** (organización) y **membresía** (vínculo usuario–contrato con un rol). Las decisiones se atribuyen al usuario, no al rol. Esta distinción es la que hace verificable la prohibición de autoaprobación (DP-04 c) y el alcance por contrato.

**Prohibición de doble representación.** Un mismo usuario no puede tener membresía decisoria en AC-02 y en AC-03 del mismo contrato. Si una persona colabora con ambas partes, solo una membresía puede tener voz y voto; la otra queda en lectura. Todo acto bilateral exige dos usuarios distintos, uno por parte (CV-16). Esta regla hace verificable DP-01 y evita que un usuario emita las dos aprobaciones (RSF2-03).

### 3.2 Problemas

Los problemas provienen de la Tabla 4.1 de la v0.2 y se formulan como **riesgos de práctica**, no como hechos medidos: no hay entrevistas ni documentos de proceso. Su estado es **propuesto y no validado**.

| ID | Problema | Manifestación | Objetivo asociado | Funcionalidades |
|---|---|---|---|---|
| P-01 | Información dispersa | Contrato, cambios y pagos en fuentes distintas | OB-01 | F-03, F-04, F-15, F-20 |
| P-04 | Cambios sin control | Solicitudes por mensajería sin cotización | OB-03 | F-08, F-09 |
| P-05 | Entregas sin criterios | Rechazo basado en percepciones | OB-04 | F-05, F-06, F-07 |
| P-06 | Pagos sin soporte | Anticipos sin recibo, factura o acta | OB-05 | F-10, F-11 |
| P-08 | Garantías vencidas | Soporte sin contrato ni control de vigencia | OB-07 | F-18 |
| P-09 | Datos sin control | Finalidades y autorizaciones no registradas | OB-06 | F-13 |
| P-10 | Evidencia débil | Aprobaciones en chats eliminados | OB-02 | F-19, F-04, F-07 |
| P-11 | Falta de visibilidad | Nadie sabe cuántos contratos están activos o vencidos | OB-07 | F-15, F-16, F-17 |

*Los códigos P-xx son discontinuos (no existen P-02, P-03 ni P-07). Se conservan para no romper referencias; no se renumeran.*

### 3.3 Objetivos

Los objetivos son **derivados** de las necesidades y los problemas existentes; no añaden alcance.

| ID | Objetivo | Se satisface con | Verificación |
|---|---|---|---|
| OB-01 | Concentrar el contrato y su historia en una fuente única consultable | Expediente MOD-01, versiones inmutables, búsqueda | CA-RF-05, CA-RF-21 |
| OB-02 | Producir evidencia bilateral de cada decisión contractual | Firma simple, bitácora íntegra, versiones | CA-RF-12, CA-RF-22, CV-15 |
| OB-03 | Impedir que un cambio se ejecute sin decisión registrada | Solicitud tipificada, evaluación, versión nueva | CA-RF-11, CA-RF-12, CV-01 |
| OB-04 | Verificar entregas contra criterios objetivos | Entregable con criterio y método, entrega con evidencia | CA-RF-07, CA-RF-13, CA-RF-14 |
| OB-05 | Registrar y conciliar el dinero con soporte trazable | Precio, pagos, soportes, estado de conciliación | CA-RF-09, CA-RF-10, CV-06 |
| OB-06 | Registrar finalidad, base, retención y rol del tratamiento | Declaración de datos personales, PI y licencias | CA-RF-17, CA-RF-18 |
| OB-07 | Dar visibilidad de vencimientos y pendientes sin duplicar datos | Panel, alertas, reportes | CA-RF-19, CA-RF-25 (parcial) |

---

## 4. Principios funcionales que gobiernan el modelo

1. **Fuente única.** Cada dato contractual vive en el expediente; las vistas no almacenan copias ni estados propios.
2. **Decisión atribuida a usuario.** Toda decisión registra usuario, parte, fecha, objeto, versión y resultado.
3. **Denegación por defecto.** Sin membresía activa en el contrato, no hay acceso, aunque el rol lo permita.
4. **Registro y decisión separados.** Registrar un hecho no es aprobarlo: entrega ≠ aceptación; pago ≠ conciliación; solicitud ≠ aprobación; plantilla editada ≠ plantilla publicada.
5. **Inmutabilidad de lo decidido.** Versiones, actas cerradas, pagos conciliados y bitácora no se editan; se corrigen por versión, acta nueva o ajuste registrado. Ningún permiso de edición prevalece sobre el estado del objeto (CV-19).
6. **Trazabilidad de la negativa.** Las acciones denegadas también se registran.
7. **Sin promesas de cumplimiento.** El sistema registra y evidencia; no certifica validez contractual ni cumplimiento normativo.

---

## 5. Decisiones del usuario incorporadas

Las 26 decisiones se incorporan al cuerpo del documento, no como anexo. Cada bloque indica el texto decidido, su efecto sobre el modelo, la regla derivada, cómo se verifica y qué queda residualmente pendiente. **Las reglas derivadas son propuestas que requieren aprobación como requisitos.**

### 5.1 Plantilla y alcance contractual

#### DP-05 · Secciones obligatorias — decisión (c) configurable por tipo

- **Efecto:** la plantilla deja de ser un formulario único. Cada tipo de contrato define su conjunto de secciones obligatorias; el tipo es un atributo del contrato y la plantilla se versiona.
- **Regla derivada:** un contrato no pasa a "completo" si falta una sección obligatoria de su tipo; el sistema lista los faltantes. Cambiar el tipo de un contrato ya creado exige nueva versión y reevaluación de completitud.
- **Verificación:** CA-RF-03 exige el listado de faltantes; CV-07 exige versión y aprobación de la plantilla usada.
- **Residual:** el catálogo de tipos y el mapa de secciones por tipo son parámetros a aprobar (RP-04). No se inventan aquí.

#### DP-19 · Firma — decisión (b) firma electrónica simple

- **Efecto:** las decisiones contractuales (aceptación o rechazo, aprobación de cambio, cierre) se formalizan con firma electrónica simple: identidad del firmante, fecha y hora, intención expresa, objeto firmado y versión, y evidencia asociada.
- **Regla derivada:** un acto de decisión sin firma registrada no produce efecto contractual dentro del sistema. La firma simple **no** se presenta como firma digital certificada ni como equivalente de escritura pública.
- **Verificación:** CV-15: el evento de firma queda en la bitácora con hash del objeto firmado y no puede alterarse; un acto sin firma permanece en estado "pendiente de firma".
- **Residual:** RF-12 y RF-14 no mencionan firma; su incorporación **modifica el alcance del MVP** y requiere enmienda o confirmación de esos requisitos (RP-16). La firma se aplica solo a actos que ya existen en la matriz (O-08 aceptación, O-10 decisión de cambio y O-17 cierre); no se añade firma a alcance, criterios, PI, datos ni liquidación, que no tienen acto de aprobación en su RF de origen.

#### DP-20 · Cliente público — decisión (a) solo privado

- **Efecto:** el sistema no modela entidades públicas, régimen de contratación estatal ni sus controles. El alta de contrato no ofrece la opción "entidad pública".
- **Regla derivada:** si una parte se identifica como entidad pública, el alta se bloquea con mensaje explícito de alcance no soportado; no se registra el contrato "a medias".
- **Verificación:** CA-RF-04 amplía su validación: rechazo registrado de partes de naturaleza pública.
- **Residual:** ninguna. La apertura a cliente público queda fuera de alcance y requeriría análisis normativo propio.

### 5.2 Dinero: registro, soporte y conciliación

#### DP-21 · Pagos — decisión (b) registrar y conciliar

- **Efecto:** el sistema no mueve dinero. Registra pagos y, además, permite **conciliarlos** contra su soporte. Se separan tres estados: `registrado`, `conciliado` y `no soportado`.
- **Regla derivada:** todo pago registra fecha, monto, moneda, medio, referencia y soporte. La conciliación es un acto distinto del registro, con usuario, fecha y resultado. Un pago sin soporte exigible no pasa a `conciliado`.
- **Verificación:** CV-06: el saldo se muestra en dos cifras — **saldo registrado** y **saldo conciliado**; un pago `no soportado` solo afecta al primero.
- **Residual:** el umbral de doble revisión para conciliar queda como parámetro (RP-10). No se procesa dinero ni se integra pasarela.

#### DP-06 · Pago–factura — decisión (c) por tipo de contrato

- **Efecto:** la obligatoriedad del soporte no es global. Cada tipo de contrato declara si exige soporte (recibo, factura o acta) para conciliar.
- **Regla derivada:** si el tipo exige soporte y no se adjunta, el pago queda `no soportado` y se muestra en el pendiente "pagos sin soporte". Si el tipo no lo exige, el pago puede conciliarse con referencia y justificación registrada.
- **Verificación:** CA-RF-10 y CV-06: se prueba un tipo con soporte obligatorio y otro sin él; el estado y el saldo cambian según la regla.
- **Residual:** qué tipos exigen soporte es una configuración pendiente (RP-02). No se decide aquí.

### 5.3 Permisos y separación de funciones

#### DP-01 · Quién aprueba un cambio — decisión (b) Cliente y Desarrollador

- **Efecto:** la aprobación de un cambio es **bilateral**. Se registran dos decisiones; el cambio solo se aplica cuando ambas existen y son favorables.
- **Regla derivada:** un cambio con una sola aprobación permanece "pendiente"; el rechazo de cualquiera de las partes lo cierra con motivo. La versión nueva se genera solo al completarse la aprobación bilateral.
- **Verificación:** CA-RF-12: se prueba aprobación unilateral (no genera versión) y bilateral (genera versión).
- **Residual:** ninguna funcional. DP-01 (c) "según tipo o monto" no se adoptó; no se prevén umbrales por monto para cambios.

#### DP-02 · Administrador — decisión (b) edición de metadatos

- **Efecto:** el Administrador deja de ser solo lectura y pasa a editar **metadatos operativos**, nunca términos contractuales.
- **Regla derivada:** lista cerrada de metadatos editables (contacto, etiquetas, responsable interno, referencia de soporte, estado de soporte). No puede editar partes con efecto contractual, alcance, criterios, precios, plazos, PI, datos personales ni liquidación. Toda edición registra valor anterior, valor nuevo y motivo; sobre contratos no borrador exige segunda persona.
- **Verificación:** CV-03 y §9.2: intento de editar un término contractual desde el perfil administrativo → denegado y registrado.
- **Residual:** la lista cerrada de metadatos es un parámetro a aprobar (RP-03).

#### DP-03 · Revisor/Auditor — decisión (b) anotaciones

- **Efecto:** AC-04 puede emitir **anotaciones** vinculadas a un objeto y versión. No modifica datos contractuales ni cambia estados.
- **Regla derivada:** la anotación es un objeto propio, versionado por fecha, visible para las partes del contrato y para AC-01; no altera el estado del objeto anotado ni cuenta como aprobación.
- **Verificación:** CA-CTRL-17: crear una anotación no cambia el estado del objeto; el objeto anotado conserva su versión.
- **Residual:** el módulo de hallazgos (opción c) no se adopta; no hay flujo de cierre de hallazgos.

#### DP-04 · Separación de funciones — decisión (c) reglas por módulo

- **Efecto:** la separación se define **por módulo y por usuario**. Cada objeto con decisión declara quién no puede decidir.
- **Regla derivada (matriz de no autoaprobación):**

| Objeto | Quien registra no puede… | Verificación |
|---|---|---|
| Entrega | aceptarla | CV-01 |
| Solicitud de cambio | aprobarla | CV-01 |
| Pago | conciliarlo cuando el tipo o el umbral lo exija | CV-06 |
| Acta | confirmarla en solitario | CV-01 |
| Cierre y liquidación | confirmarlo en solitario si RP-19 exige bilateralidad | CV-02 |
| Plantilla | publicarla | CV-07 |
| Rol o permiso | asignárselo a sí mismo | CV-05 |
| Alcance, criterios, PI y datos | modificarlos tras su cierre sin solicitud de cambio y versión nueva | CV-19 |

- **Verificación:** CV-01: por cada fila se ejecuta un intento de autoaprobación; el sistema deniega, registra el intento y conserva el objeto en su estado previo.
- **Residual:** ninguna funcional. La aplicación técnica de la regla es responsabilidad del diseño.

### 5.4 Revisor/Auditor y responsabilidad de la revisión

#### DP-22 · Revisor/Auditor obligatorio — decisión (b) opcional

- **Efecto:** AC-04 no es obligatorio. Se asigna por contrato y es revocable.
- **Regla derivada:** si un contrato no tiene AC-04 asignado, el expediente muestra "sin revisor asignado" y la consulta y exportación de la bitácora queda en AC-01, con registro de cada acceso y con integridad verificable que impide la alteración. La asignación de AC-04 no puede recaer en un usuario que sea parte del mismo contrato.
- **Verificación:** CV-11 y CV-08: se prueba un contrato sin AC-04 (solo AC-01 consulta, con registro) y otro con AC-04 (consulta acotada al contrato).
- **Residual:** el riesgo de concentración en AC-01 no se elimina; se mitiga y se registra como riesgo abierto R-03 (§18).

### 5.5 Plazos y cierre

#### DP-07 · Plazo y silencio en aceptación — decisión (c) configurable; el silencio no produce efecto

- **Efecto:** cada contrato (o tipo) define el plazo de aceptación. El vencimiento del plazo **no** acepta ni rechaza: la entrega permanece "pendiente de decisión" y se marca "plazo vencido".
- **Regla derivada:** la aceptación solo existe por acto expreso del Cliente con firma simple. El sistema registra la notificación de la entrega y su acuse; sin notificación registrada no corre plazo.
- **Verificación:** CA-RF-14 y CV-15: se deja vencer el plazo y se comprueba que el estado no cambia y que el panel lo muestra como pendiente vencido.
- **Residual:** el plazo por defecto es un parámetro a aprobar (RP-01).

#### DP-08 · Plazo de obligaciones — decisión (c) por tipo

- **Efecto:** la exigencia de plazo depende del tipo de obligación, no de una regla única.
- **Regla derivada:** cada tipo de obligación declara si el plazo es obligatorio u opcional. Si es opcional y se omite, se exige declaración "sin plazo" con justificación registrada. Los estados son: pendiente, en curso, cumplida, incumplida.
- **Verificación:** CA-RF-27: se prueban ambos tipos; sin plazo y sin justificación el registro se rechaza.
- **Residual:** el catálogo de tipos de obligación y su regla de plazo es configuración pendiente (RP-04, misma familia que DP-05).

#### DP-09 · Liquidación — decisión (b) detallada

- **Efecto:** el cierre exige una liquidación detallada y trazable, no una cifra única.
- **Regla derivada:** la liquidación contiene, como mínimo: valor pactado, pagos registrados, pagos conciliados, saldo registrado, saldo conciliado, ajustes con motivo, obligaciones en estado definido y causal de terminación. Al cerrar, la liquidación se congela y no se edita.
- **Verificación:** CV-02: intento de editar la liquidación de un contrato cerrado → denegado; la reapertura solo procede por enmienda versionada y auditada.
- **Residual:** ninguna funcional; el detalle exacto de campos es diseño.

### 5.6 Auditoría, retención y datos personales

#### DP-10 · Acciones críticas de auditoría — decisión (b) toda escritura

- **Efecto:** toda escritura sobre objetos contractuales genera registro. Las lecturas se registran cuando son sensibles: documentos, evidencia, datos personales, bitácora y exportaciones.
- **Regla derivada:** el registro incluye autor, fecha y hora, contrato, objeto, versión, acción, resultado (incluida la denegación), origen y referencia de integridad. La bitácora es de solo lectura y no admite borrado.
- **Verificación:** CV-08 y CV-11: se ejecuta una escritura y una lectura sensible, y se comprueba que ambas generan registro; se intenta alterar el registro y se detecta.
- **Residual:** el volumen derivado de "toda escritura" debe dimensionarse en el piloto (RP-09); no se estima aquí.

#### DP-11 · Retención — decisión (b) plazo legal aplicable

- **Efecto:** la retención se rige por el plazo legal aplicable a cada categoría, con parámetro configurable, no por un valor único.
- **Regla derivada:** se definen categorías con plazo propio: evidencia contractual, bitácora de auditoría, datos personales y datos de cuenta. Al vencer el plazo se dispone del dato con registro; si existe disputa, reclamación o requerimiento, se aplica bloqueo por litigio y no se elimina.
- **Verificación:** CV-10: se prueba una categoría vencida (disposición registrada) y una con bloqueo (no se elimina).
- **Residual:** los plazos legales concretos por categoría requieren revisión jurídica (RP-06). No se fijan aquí.

#### DP-23 · Rol frente al tratamiento — decisión (c) ambos según el caso

- **Efecto:** el rol no es único para toda la plataforma. Se determina por contrato y por tratamiento, y se registra en el expediente.
- **Regla derivada:** cuando ContratoTech trata datos por cuenta del Cliente, actúa como **encargado** y la retención sigue la instrucción del Cliente dentro del plazo legal. Cuando usa datos para fines propios (soporte, analítica, seguridad), actúa como **responsable** de ese tratamiento y debe declararlo. El campo "rol frente al tratamiento" de RF-18 pasa a ser obligatorio y no puede quedar vacío.
- **Verificación:** CA-RF-18 ampliado: no se marca "completo" si el rol no está declarado; el expediente muestra la base de la determinación.
- **Residual:** el inventario de tratamientos propios y las categorías sensibles requieren definición jurídica (RP-07).

### 5.7 Operación y umbrales no funcionales

#### DP-12 · Volumen — decisión (c) piloto inicial

- **Efecto:** no se dimensiona para 500 contratos y 2.000 usuarios. Se dimensiona para un piloto medible.
- **Regla derivada:** el piloto define su volumen objetivo y sus métricas antes de operar; los objetivos de rendimiento se evalúan contra ese volumen y no contra un supuesto.
- **Verificación:** CA-RNF-05/06 con el volumen del piloto declarado.
- **Residual:** el volumen y las métricas del piloto deben fijarse (RP-09).

#### DP-13 · Disponibilidad — decisión (b) 99 %

- **Efecto:** RNF-04 pasa de 99,5 % a **99 % mensual**.
- **Regla derivada:** el objetivo se mide con monitoreo y ventana definida; las indisponibilidades planificadas se registran y se excluyen solo si están anunciadas y aceptadas.
- **Verificación:** reporte mensual de disponibilidad con la ventana de medición declarada.
- **Residual:** la ventana de exclusión y el proceso de reporte son operativos (RP-11).

#### DP-14 · RPO/RTO — decisión (a) 24 h / 8 h

- **Efecto:** RNF-13 se fija en RPO ≤ 24 h y RTO ≤ 8 h.
- **Regla derivada:** se exige prueba de restauración documentada, no solo respaldo configurado.
- **Verificación:** CA-RNF-13: evidencia de restauración con fecha, alcance y resultado.
- **Residual:** la frecuencia de respaldo concreta es diseño técnico.

#### DP-15 · Navegadores — decisión (a) dos últimas versiones

- **Efecto:** la matriz de compatibilidad se define por familia y por las dos últimas versiones, de escritorio y móvil, en anchos de 360 a 1920 px.
- **Verificación:** CA-RNF-14 con la matriz declarada y probada.
- **Residual:** la lista nominal de navegadores mayoritarios se fija al iniciar pruebas (RP-12).

#### DP-16 · Localización — decisión (b) español con moneda configurable

- **Efecto:** interfaz en español; moneda y formato de fecha configurables por contrato. El multiidioma no se incluye.
- **Regla derivada:** el precio se registra en la moneda del contrato y no se convierte; los reportes declaran la moneda. No se mezclan monedas en un mismo saldo.
- **Verificación:** CA-RF-09 y CA-RNF-15 con dos monedas distintas en dos contratos.
- **Residual:** la lista de monedas soportadas es configuración (RP-12).

#### DP-17 · Accesibilidad — decisión (a) WCAG 2.1 AA

- **Efecto:** RNF-08 exige WCAG 2.1 AA en los flujos críticos: alta de contrato, entrega, aceptación, cambio, pago y consulta de evidencia.
- **Verificación:** CA-RNF-08: auditoría de accesibilidad de los flujos críticos sin fallos de nivel A ni AA.
- **Residual:** el alcance exacto de "flujo crítico" se fija en el plan de pruebas.

#### DP-18 · Usabilidad — decisión (a) cinco participantes / 15 minutos

- **Efecto:** RNF-07 se valida con 5 participantes que completan la creación guiada de un contrato de prueba en 15 minutos o menos.
- **Verificación:** CA-RNF-07 con protocolo, guion y registro de resultados.
- **Residual:** el perfil de los participantes y el contrato de prueba se definen en el protocolo (RP-12).

### 5.8 Seguridad de acceso y salida de información

#### DP-25 · Sesión, intentos y TLS — decisión (b) estrictos

- **Efecto:** política estricta de sesión e intentos, TLS obligatorio y **MFA para roles privilegiados** (administración, revisor autorizado y exportación de expediente).
- **Regla derivada:** sesión con expiración por inactividad y por tiempo absoluto; bloqueo tras intentos fallidos; invalidación de sesiones al cambiar rol o revocar membresía; MFA no omitible para funciones privilegiadas.
- **Verificación:** CV-04: se prueba el acceso administrativo sin segundo factor (denegado) y con segundo factor (permitido); se revoca un rol y se comprueba la invalidación de sesión.
- **Residual:** los valores numéricos (minutos de inactividad, número de intentos, versión mínima de TLS) son parámetros de seguridad (RP-05).

#### DP-24 · Exportación — decisión (b) PDF y CSV

- **Efecto:** la exportación de evidencia se hace en PDF (legible, con sello de generación) y en CSV (análisis). JSON no se adopta como formato de entrega.
- **Regla derivada:** exportar es un permiso distinto de leer. La exportación se limita al contrato autorizado, incluye manifiesto de contenido y aviso de confidencialidad, excluye o enmascara datos de terceros y se registra. El CSV no incluye datos personales innecesarios.
- **Verificación:** CV-13: se exporta con y sin permiso; se comprueba el alcance, el manifiesto y el registro.
- **Residual:** el cifrado del paquete y la vigencia del enlace son diseño técnico (RP-13).

#### DP-26 · Alertas — decisión (c) configurable por evento

- **Efecto:** la anticipación, el canal y el calendario se configuran **por evento**, no de forma global.
- **Regla derivada:** cada evento (hito, vencimiento de obligación, garantía, pago sin soporte, plazo de aceptación) tiene su propia regla. El mensaje es genérico, con enlace autenticado, sin datos sensibles ni nombres de contraparte; se registra entrega y fallo.
- **Verificación:** CV-12: se configura un evento con anticipación distinta y se comprueba el envío, el contenido minimizado y el registro.
- **Residual:** los valores por defecto de anticipación y los canales habilitados deben aprobarse (RP-14).
---

## 6. Funcionalidades

### 6.1 Catálogo F-01 a F-22

| ID | Nombre | RF | MOD | Prioridad | Decisión aplicada | Estado en v0.3 |
|---|---|---|---|---|---|---|
| F-01 | Autenticación y sesión | RF-01 | MOD-08 | P0 | DP-25 (b) | Cerrada; parámetros numéricos pendientes (RP-05) |
| F-02 | Roles, permisos y membresías | RF-02 | MOD-08 | P0 | DP-02, DP-04, DP-22 | Cerrada funcionalmente |
| F-03 | Alta de contrato desde plantilla | RF-03, RF-04 | MOD-01 | P0 | DP-05, DP-20 | Cerrada; catálogo de tipos pendiente (RP-04) |
| F-04 | Versionado e historial | RF-05 | MOD-01 | P0 | DP-19 | Cerrada |
| F-05 | Alcance, entregables y criterios | RF-06, RF-07 | MOD-02 | P0 | DP-04 | Cerrada |
| F-06 | Registro de entregas | RF-13 | MOD-02 | P0 | DP-04 | Cerrada |
| F-07 | Aceptación y rechazo | RF-14 | MOD-02 | P0 | DP-07, DP-19 | Cerrada; plazo por defecto pendiente (RP-01) |
| F-08 | Solicitud de cambios | RF-11 | MOD-03 | P0 | DP-04 | Cerrada |
| F-09 | Evaluación y aprobación de cambios | RF-12 | MOD-03 | P0 | DP-01, DP-04, DP-19 | Cerrada |
| F-10 | Precio, anticipos, pagos y saldos | RF-09 | MOD-04 | P0 | DP-21, DP-16 | Cerrada |
| F-11 | Facturas, soportes y conciliación | RF-10 | MOD-04 | **P0** (soporte mínimo) + P1 (conciliación detallada) | DP-06, DP-21 | Cerrada; tipos que exigen soporte pendientes (RP-02) |
| F-12 | PI y licencias | RF-17 | MOD-05 | P0 | DP-04 | Cerrada |
| F-13 | Datos personales y privacidad | RF-18 | MOD-05 | P0 | DP-23, DP-11 | Cerrada; categorías sensibles pendientes (RP-07) |
| F-14 | Obligaciones y cierre | RF-26, RF-27 | MOD-01 | P0 | DP-08, DP-09 | Cerrada; tipos de obligación pendientes (RP-04) |
| F-15 | Panel y búsqueda | RF-21, RF-25 | MOD-06 | P0 | — | **Cobertura parcial de RF-25** (3 de 5 pendientes) |
| F-16 | Cronograma y alertas | RF-08, RF-19 | MOD-06 | P1 | DP-26 | Cerrada; valores por defecto pendientes (RP-14) |
| F-17 | Reportes | RF-20 | MOD-06 | P1 | DP-24 | Cerrada |
| F-18 | Garantías y soporte | RF-15, RF-16 | MOD-09 | P1 | DP-26 | Cerrada |
| F-19 | Evidencia y auditoría | RF-22 | MOD-07 | P0 | DP-10, DP-11 | Cerrada; restringida a AC-01/AC-04 |
| F-20 | Exportación del expediente | RF-23 | MOD-07 | P2 | DP-24 | Cerrada; cifrado pendiente de diseño (RP-13) |
| F-21 | Actas | RF-24 | MOD-01 | P1 | DP-04 | Cerrada; confirmación de participantes pendiente (RP-15) |
| F-22.1 | Administración de usuarios y roles | RF-02 | MOD-08 | P0 | DP-02, DP-04, DP-25 | Cerrada |
| F-22.2 | Plantillas y parámetros | RF-03 | MOD-08 | P0 | DP-05, DP-02 | Cerrada; versión de plantilla aprobada (CV-07) |
| F-22.3 | Respaldos y restauración | RNF-13 (sin RF propio) | MOD-08 | **Condicionada** | DP-14 | Requiere aprobación del usuario para entrar al MVP |

*La tabla tiene 24 filas porque F-22 se desdobla en tres partes; el total de funcionalidades sigue siendo 22 (F-01 a F-22).*

### 6.2 Correcciones respecto de la v0.1

**F-22 desdoblada (AF-02).** La v0.1 incluía una sola F-22 P0 con "usuarios, roles, plantillas, parámetros y respaldos", sin RF propio y con trazabilidad incompleta. En la v0.2 se separa en tres partes con origen verificable:

| Parte | Contenido | Origen | Trazabilidad | Estado |
|---|---|---|---|---|
| F-22.1 | Usuarios, roles, membresías | RF-02 | RF-02 → CA-RF-02 | Cerrada |
| F-22.2 | Plantillas, secciones obligatorias y parámetros | RF-03, DP-05 | RF-03 → CA-RF-03 | Cerrada |
| F-22.3 | Respaldos y restauración | RNF-13, NS-05 | RNF-13 → CA-RNF-13 | **Sin RF propio; condicionada** |

F-22.3 no se declara requisito nuevo: se reconoce como **capacidad operativa** derivada de RNF-13 y NS-05. Su inclusión en el MVP **no está aprobada** y se somete al usuario (RP-17). Si no se aprueba, RNF-13 se verifica como requisito de operación, no como funcionalidad del producto.

**F-11 entra al MVP como soporte mínimo (AF-06).** La v0.1 dejaba F-11 en P1 y el MVP registraba pagos sin soporte, reproduciendo el problema P-06. La v0.2 incorpora al MVP: adjuntar soporte, marcar `no soportado` y separar saldo registrado de saldo conciliado. La conciliación detallada (cotejo factura–pago, diferencias y notas) sigue en P1.

**F-19 restringida (AF-08).** F-19 deja de ser "Todos (R)". Consulta y exportación de bitácora: AC-01 y AC-04 autorizado, acotadas por contrato, con registro de acceso.

**F-15 con cobertura parcial declarada (AF-03).** Ver §6.3.

### 6.3 MVP y cobertura de RF-25

| Categoría | Contenido | Justificación |
|---|---|---|
| Funcionalidades P0 (17 identificadores; 18 unidades con F-22 desdoblada) | F-01 a F-11, F-12, F-13, F-14, F-15, F-19, F-22.1, F-22.2 | Registro, decisión, prueba, dinero con soporte y acceso |
| P1 (4) | F-16, F-17, F-18, F-21 | Eficiencia y visibilidad sobre datos ya estabilizados |
| P2 (1) | F-20 | Portabilidad y continuidad |
| Condicionada | F-22.3 | Requiere decisión del usuario (RP-17) |

**Cobertura de RF-25 en el MVP (declaración explícita).** RF-25 enumera cinco pendientes. El MVP cubre **tres**:

| Pendiente de RF-25 | Datos que lo sustentan | ¿En MVP? |
|---|---|---|
| Cambios pendientes | RF-11, RF-12 (P0) | Sí |
| Entregas por aceptar | RF-13, RF-14 (P0) | Sí |
| Pagos sin soporte | RF-09, RF-10 (P0, con F-11 mínimo) | Sí |
| Hitos vencidos | RF-08 (P1) | **No** — se habilita con F-16 |
| Garantías por vencer | RF-15 (P1) | **No** — se habilita con F-18 |

Además, el MVP muestra **obligaciones vencidas** (RF-27, P0), que RF-25 no enumera. Por tanto: **el MVP no satisface RF-25 en su literalidad**. La v0.1 afirmaba cobertura plena; la v0.2 no lo hace. La decisión de enmendar RF-25 o aceptar la cobertura parcial corresponde al usuario (RP-18); este documento no la toma.

---

## 7. Módulos

| ID | Módulo | Responsabilidad | F | Dueño de los datos | Depende de |
|---|---|---|---|---|---|
| MOD-01 | Expediente contractual | Contrato, versiones, partes, obligaciones, **hitos**, **actas**, cierre y liquidación | F-03, F-04, F-14, F-21 | Sí: términos, versiones, obligaciones, hitos, actas, liquidación | MOD-08 |
| MOD-02 | Alcance, entregas y aceptación | Entregables, criterios, entregas y decisiones de aceptación | F-05, F-06, F-07 | Sí: alcance, criterios, entregas, aceptación | MOD-01 |
| MOD-03 | Cambios | Solicitud, evaluación de impacto y decisión bilateral | F-08, F-09 | Sí: solicitudes y decisiones de cambio | MOD-01 |
| MOD-04 | Gestión económica | Precio, pagos, soportes, conciliación y saldos | F-10, F-11 | Sí: pagos, soportes, conciliación, saldos | MOD-01 |
| MOD-05 | Cumplimiento y derechos | PI, licencias y tratamiento de datos personales | F-12, F-13 | Sí: declaraciones de PI y de datos | MOD-01 |
| MOD-06 | Seguimiento, alertas y reportes | Panel, búsqueda, alertas y reportes | F-15, F-16, F-17 | **No**: deriva de MOD-01 a MOD-05; solo conserva estado de entrega de alertas | MOD-01 a MOD-05 |
| MOD-07 | Evidencia y auditoría | Bitácora, integridad, sellado y exportación | F-19, F-20 | Sí: bitácora. **No** es dueño de actas ni de contratos | MOD-01 a MOD-05 |
| MOD-08 | Administración y seguridad | Identidad, roles, membresías, plantillas, parámetros y respaldos | F-01, F-02, F-22.1 a F-22.3 | Sí: usuarios, roles, membresías, plantillas, parámetros | — |
| MOD-09 | Garantías y soporte | Cobertura, vencimiento y niveles de servicio | F-18 | Sí: garantías y solicitudes de soporte | MOD-01, MOD-06 |

### 7.1 Corrección de propiedad de datos (AF-04)

La v0.1 declaraba MOD-06 y MOD-07 "sin datos propios" y, a la vez, les asignaba hitos, alertas, actas y exportaciones. La contradicción se resuelve así:

| Objeto | Dueño | Qué hacen los demás módulos | Regla verificable |
|---|---|---|---|
| Hito | **MOD-01** (dato contractual de la versión) | MOD-06 lo indexa y calcula vencimiento; no lo edita | Un hito creado desde una vista de seguimiento se registra como escritura en MOD-01 (CA-CTRL-18) |
| Alerta | **MOD-06** (estado de entrega) | No contiene datos contractuales; solo referencia, canal, envío y resultado | La alerta no puede modificar el objeto que la origina (CA-CTRL-18) |
| Acta | **MOD-01** (objeto versionado) | MOD-07 la indexa, sella y exporta; no la edita | Acta cerrada inmutable; corrección por acta nueva (CA-CTRL-21) |
| Exportación | **MOD-07** (artefacto derivado) | No crea datos contractuales; registra quién exportó y qué | El paquete no puede incluir datos fuera del contrato autorizado (CV-13) |

**Lista de "no duplicar" (actualizada):** versiones, partes, obligaciones, hitos, actas, criterios, entregas, aceptaciones, cambios, pagos, soportes, saldos, declaraciones de PI y de datos, liquidación, bitácora, usuarios y roles, plantillas. Cada uno tiene un único módulo dueño.

---

## 8. Estructura y navegación

```text
ContratoTech
├── Inicio / Panel ......................... [Detalle] pendientes y contratos recientes
│   ├── Mis pendientes ..................... [Listado] filtrado por membresía y rol
│   └── Contratos recientes ................ [Listado]
├── Contratos .............................. [Listado] filtros: ID, parte, estado, fecha
│   ├── Nuevo contrato ..................... [Creación] desde plantilla versionada
│   └── Contrato ........................... [Detalle] estado, versión vigente, revisor asignado
│       ├── Resumen, partes y representantes  [Detalle / Edición]
│       ├── Versiones e historial .......... [Listado / Detalle] inmutable
│       ├── Alcance y entregables .......... [Listado / Creación / Edición]
│       │   └── Criterios de aceptación .... [Listado / Edición]
│       ├── Hitos .......................... [Listado / Creación] (P1)
│       ├── Entregas ....................... [Listado / Creación / Detalle]
│       ├── Aceptación y rechazo ........... [Detalle] con firma simple
│       ├── Cambios ........................ [Listado / Creación / Detalle]
│       │   └── Decisión bilateral ......... [Detalle] dos firmas
│       ├── Obligaciones ................... [Listado / Creación / Edición]
│       ├── Pagos y saldos ................. [Listado / Creación / Detalle]
│       │   ├── Soportes de pago ........... [Listado / Creación] (P0, mínimo)
│       │   └── Conciliación ............... [Detalle] (P1)
│       ├── Cumplimiento
│       │   ├── PI y licencias ............. [Detalle / Edición]
│       │   └── Datos personales ........... [Detalle / Edición]
│       ├── Actas .......................... [Listado / Creación] (P1, versionadas)
│       ├── Garantías y soporte ............ [Listado / Detalle] (P1)
│       ├── Evidencia y auditoría .......... [Listado / Detalle] solo AC-01 y AC-04 autorizado
│       ├── Anotaciones de revisión ........ [Listado / Creación] solo AC-04
│       └── Cierre y liquidación ........... [Detalle] liquidación congelada
├── Bandejas transversales
│   ├── Cambios pendientes ................. [Listado] abre el contrato
│   ├── Entregas por aceptar ............... [Listado]
│   └── Pagos sin soporte .................. [Listado]
├── Seguimiento y reportes ................. [Listado] (P1)
│   ├── Cronograma e hitos ................. [Listado]
│   └── Reportes ........................... [Listado / Detalle] exportación PDF/CSV
├── Administración ......................... [Listado] función de seguridad
│   ├── Usuarios ........................... [Listado / Creación / Edición]
│   ├── Roles y membresías ................. [Listado / Edición] doble control
│   ├── Bitácora de auditoría .............. [Listado / Detalle] con registro de acceso
│   └── Accesos de soporte ................. [Listado] temporales y justificados
├── Configuración .......................... [Detalle / Edición] doble control
│   ├── Plantillas de contrato ............. [Listado / Creación / Edición] versionadas
│   ├── Parámetros ......................... [Detalle / Edición]
│   └── Respaldos .......................... [Listado / Detalle] restauración con doble control
└── Ayuda .................................. [Detalle] guías por tarea
```

**Reglas de navegación:**

1. Toda acción sobre un contrato se ejecuta dentro del expediente y se asocia a la versión vigente.
2. Las bandejas agrupan pendientes y son filtrables; no crean datos ni flujos paralelos.
3. La búsqueda y el panel respetan **membresía y rol**; sin membresía activa no hay resultados, aunque el rol lo permita.
4. El historial de versiones es de solo lectura para las partes. La **bitácora** solo es accesible para AC-01 y AC-04 autorizado, acotada por contrato, y cada acceso se registra (corrige la regla 4 de la v0.1, que la abría a todos).
5. Las aprobaciones no tienen módulo propio: son una acción sobre el objeto decidido.
6. El acceso de soporte del Administrador es temporal, justificado y visible en el expediente mientras está activo.

---

## 9. Permisos, separación de funciones y controles

### 9.1 Modelo de alcance

Tres niveles, evaluados en este orden:

1. **Organización** (parte): aísla los datos entre clientes y entre desarrolladores.
2. **Contrato**: la membresía vincula un usuario con un contrato y un rol funcional, con vigencia.
3. **Objeto**: el permiso concreto (crear, consultar, editar, aprobar) sobre un objeto contractual.

**Denegación por defecto:** si falta cualquiera de los tres niveles, la acción se deniega y se registra. Un rol global no concede acceso a contratos sin membresía. Esto corrige la omisión señalada en RSF-03 y en AF-05 (la matriz de la v0.1 era módulo × rol y permitía acceso cruzado).

### 9.2 Matriz de permisos por objeto

Convenciones: **C** crear, **R** consultar, **E** editar, **A** aprobar o decidir, **—** sin acceso, **(m)** solo metadatos operativos, **†** con registro de acceso. Toda celda se aplica **solo** dentro de contratos con membresía activa.

| ID | Objeto | AC-01 | AC-02 | AC-03 | AC-04 | Restricción específica |
|---|---|---|---|---|---|---|
| O-01 | Contrato (cabecera) | R, E(m) | C, R, E | C, R, E | R | AC-01 no edita términos (DP-02); cada parte edita solo sus datos; contraparte lectura (RSF2-02) |
| O-02 | Partes y representantes | R | C, R, E | C, R, E | R | Sin identificación duplicada; cada parte edita solo sus representantes; cambio de facultad confirmado por la parte representada (RSF2-02) |
| O-03 | Obligaciones | **R** | C, R, E | C, R, E | R | AC-01 sin E (AF-05); cada parte edita solo sus obligaciones (RSF2-02) |
| O-04 | Alcance y entregables | R | C, R, E | C, R, E | R | **Sin "A"**: RF-06 no exige aprobación. E solo en borrador; tras el cierre, cambio por solicitud y versión nueva (RSF2-01) |
| O-05 | Criterios de aceptación | R | C, R, E | C, R, E | R | **Sin "A"**: la aceptación se ejerce en O-08. E solo en borrador; cambio por solicitud y versión nueva (RSF2-01) |
| O-06 | Hitos | R | C, R, E | C, R, E | R | Dato de MOD-01; E solo en borrador |
| O-07 | Entrega | R | **R, A** | C, R, E | R | Cliente sin C/E (AF-05) |
| O-08 | Aceptación y rechazo | R | A, R | **R** | R | Desarrollador sin A (AF-05); firma simple (DP-19, RP-16) |
| O-09 | Solicitud de cambio | R | C, R | C, R | R | No modifica la versión vigente |
| O-10 | Decisión de cambio | R | A, R | A, R | R | Bilateral con usuarios distintos (CV-16); solicitante ≠ aprobador (CV-01) |
| O-11 | Pago (registro) | R | C, R, E | R | R | Exige soporte o marca `no soportado` (CV-06); inmutable tras conciliación (RSF2-01) |
| O-12 | Conciliación de pago | R | A | — | R | Usuario distinto del registrador cuando se exija |
| O-13 | Factura o soporte | R | C, R, E | R | R | Asociado a pago y a contrato; inmutable tras conciliación (RSF2-01) |
| O-14 | PI y licencias | R | **R** | C, R, E | R | **Sin "A"**: RF-17 no exige aprobación. AC-02 revisa y puede solicitar cambio; E solo en borrador (RSF2-01) |
| O-15 | Datos personales | R | C, R, E | R | R | **Sin "A"**: RF-18 no exige aprobación. Rol de tratamiento obligatorio (DP-23); E solo en borrador |
| O-16 | Liquidación | R | C, R, E | C, R, E | R | **Sin "A"**: se congela al cerrar (CV-02) |
| O-17 | Cierre | R | C, R, E | C, R, E | R | **Sin "A"**: cierre registrado con causal y liquidación; confirmación bilateral solo si RP-19; no hay aprobación separada |
| O-18 | Acta | R | C, R, E | C, R, E | R | Inmutable al cerrarse; corrección por acta nueva (CV-21) |
| O-19 | Bitácora | R† | **—** | **—** | R† | Solo por contrato; acceso registrado (AF-08); datos de terceros enmascarados (APF2-09) |
| O-20 | Anotación de revisión | R | R | R | C, R | No altera estado ni versión (DP-03, CV-17) |
| O-21 | Usuarios y roles | C, R, E, A | — | — | — | Doble control; prohibida la autoasignación (CV-05) |
| O-22 | Plantilla | C, R, E | R | R | R | Publicación con segunda firma y versión (CV-07) |
| O-23 | Parámetros | C, R, E | R | R | R | Doble control (CV-03) |
| O-24 | Respaldo y restauración | C, R, E | — | — | — | Doble control; restauración registrada (CV-03) |
| O-25 | Reporte (consulta) | R | R | R | R | Acotado por membresía; no es fuente de datos |
| O-26 | Exportación de expediente | C† | — | — | C† | Permiso propio, justificación y registro (CV-13) |
| O-27 | Exportación de reporte | C† | C† | C† | C† | **Permiso propio distinto de O-25**; PDF/CSV; minimización (DP-24) |
| O-28 | Garantía | R | C, R, E | C, R, E | R | RF-15; E solo en borrador; vencimiento visible |
| O-29 | Solicitud de soporte | R | C, R, E | C, R, E | R | RF-16; prioridad y fecha compromiso por nivel |
| O-30 | Alerta | R† | R | R | R† | RF-19; generada por el sistema, no editable; mensaje minimizado (CV-12) |

**Nota sobre AC-01.** Su lectura es de **soporte**: se ejerce con registro de acceso, sin descarga masiva y sin exportación salvo justificación. No consulta contenido contractual como parte ni opina sobre él.

### 9.3 Separación de funciones por módulo

La regla de DP-04 (c) se materializa en la tabla de §5.3 y en CV-01. Síntesis normativa:

- **Nadie decide sobre lo que registró.** Aplica a entrega, cambio, pago, acta y cierre; en alcance, criterios, PI y datos no hay acto de aprobación separado.
- **Nadie se otorga permisos.** La asignación de roles requiere otra persona (CV-05).
- **Nadie representa a ambas partes en un acto bilateral.** El cambio requiere dos usuarios de partes distintas (CV-16). El cierre requiere confirmación de ambas partes solo si se aprueba RP-19; mientras tanto se registra con causal, liquidación y auditoría y **no se declara bilateral**.
- **El Administrador no decide.** No aprueba contenido contractual ni sustituye a una parte.

### 9.4 Controles administrativos (AF-07)

El Administrador concentraba usuarios, roles, plantillas, parámetros y respaldos sin contrapeso. La v0.3 mantiene la separación de la v0.2 en **dos funciones administrativas** (no crea actores nuevos) y las somete a control:

| Función | Contenido | Control exigido |
|---|---|---|
| Administración funcional | Usuarios, membresías, plantillas, parámetros operativos | Doble control en roles y plantillas publicadas |
| Administración de seguridad | Política de acceso, MFA, respaldos y restauración, accesos de soporte | Doble control en restauración y cambios de política; MFA obligatorio |

Reglas verificables:

1. Ninguna persona puede asignarse a sí misma un rol ni ampliar sus propios permisos (CV-05).
2. Los cambios de rol, de parámetro crítico y la restauración de respaldos requieren **dos usuarios distintos** (CV-03).
3. Las funciones privilegiadas exigen **MFA** (CV-04).
4. El acceso de soporte es **temporal, justificado y registrado**; se muestra en el expediente mientras está activo (CV-14).
5. Las plantillas se **versionan y aprueban**; no se pueden borrar versiones usadas (CV-07).
6. La bitácora es inmutable y su integridad es verificable; el Administrador no puede alterarla (CV-11).

**Límite honesto.** Si la organización opera con una sola persona administrativa, el doble control no puede satisfacerse. En ese caso el sistema debe **bloquear** la operación en lugar de simular el control, y la limitación se registra como riesgo operativo (R-04).

### 9.5 Catálogo de controles verificables

| ID | Control | Verificación (prueba) | Origen |
|---|---|---|---|
| CV-01 | Prohibición de autoaprobación por usuario | Por cada objeto de §5.3: el usuario que registró intenta aprobar → denegado, registrado, estado sin cambio | DP-04, RSF-01, AF-05 |
| CV-02 | Cierre con liquidación congelada | Cerrar y luego intentar editar la liquidación → denegado; reapertura solo por enmienda versionada | DP-09, RSF-02 |
| CV-03 | Doble control administrativo | Cambio de rol, de parámetro crítico y restauración con un solo usuario → denegado; con dos → permitido y registrado | DP-02, AF-07, RSF-06 |
| CV-04 | MFA privilegiado | Acceso administrativo, de AC-04 y exportación de expediente sin segundo factor → denegado | DP-25, RSF-19 |
| CV-05 | Prohibición de autoasignación | Usuario intenta asignarse rol o ampliar permisos → denegado y registrado | DP-04, AF-07 |
| CV-06 | Soporte mínimo y conciliación | Pago sin soporte exigible → `no soportado`, fuera del saldo conciliado; con soporte → conciliable por usuario distinto | DP-06, DP-21, AF-06, RSF-09 |
| CV-07 | Plantillas versionadas | Editar plantilla no cambia la versión publicada; publicar exige segunda firma; se consulta qué contratos usaron cada versión | DP-05, AF-07, RSF-23 |
| CV-08 | Registro de accesos sensibles | Lectura, descarga, impresión, exportación y denegación generan registro con usuario, contrato, objeto, resultado, origen y fecha | DP-10, RSF-05 |
| CV-09 | Representante vigente y facultado | Decisión de usuario sin facultad vigente → denegado; facultad vencida revoca el acceso | RSF-10 |
| CV-10 | Retención con bloqueo por disputa | Categoría vencida → disposición registrada; con bloqueo → no se elimina | DP-11, RSF-12 |
| CV-11 | Integridad de bitácora | Alterar un registro → la verificación falla y queda constancia; la exportación incluye la prueba | DP-10, RNF-16, RSF-18 |
| CV-12 | Alertas minimizadas | Alerta configurada por evento: sin datos sensibles, con enlace autenticado, con registro de entrega y fallo | DP-26, RSF-20 |
| CV-13 | Exportación controlada | Exportar sin permiso → denegado; con permiso → solo el contrato autorizado, con manifiesto, minimización y registro | DP-24, RSF-07 |
| CV-14 | Acceso de soporte temporal | Acceso sin justificación o vencido → denegado; visible en el expediente y registrado | AF-07, RSF-06 |
| CV-15 | Firma electrónica simple | Acto de decisión sin firma → "pendiente de firma", sin efecto; con firma → evento íntegro con hash del objeto | DP-19, DP-07 |
| CV-16 | Bilateralidad con usuarios distintos | Acto bilateral intentado por el mismo usuario en ambas partes, o por un usuario con doble membresía decisoria → denegado y registrado | DP-01, RSF2-03 |
| CV-17 | Anotación sin efecto contractual | Crear una anotación no cambia el estado ni la versión del objeto anotado | DP-03, APF2-04 |
| CV-18 | Hito y alerta sin efecto contractual | Un hito o una alerta no modifican el objeto que los origina; la alerta no edita datos contractuales | RSF-15, APF2-04 |
| CV-19 | Edición posterior a aprobación o conciliación | Intento de editar alcance, criterios, PI, datos, pago, soporte, liquidación o acta cerrada fuera de borrador → denegado y registrado; la corrección exige solicitud, versión nueva o ajuste | RSF2-01 |
| CV-20 | Propiedad por parte | Una parte intenta editar identidad, contacto, representante, facultad u obligación de la contraparte → denegado; el cambio de facultad exige confirmación de la parte representada | RSF2-02 |
| CV-21 | Acta cerrada inmutable | Editar un acta cerrada → denegado; la corrección se hace por acta nueva vinculada | RSF-16, APF2-04 |

**Estado de los controles.** Son controles **funcionales verificables en pruebas de aceptación**, no controles técnicos implementados. Ninguno se declara implementado. Los que dependen de un mecanismo concreto (CV-11, cifrado de exportación, MFA real) requieren diseño técnico y se marcan como tales en §15.

### 9.6 Máquina de estados y edición posterior

Ningún permiso de edición prevalece sobre el estado del objeto. La regla se aplica en el servidor y se prueba con CV-19.

| Objeto | Editable mientras… | Después del cierre o la conciliación |
|---|---|---|
| Alcance y criterios (O-04, O-05) | el contrato está en borrador | solo por solicitud de cambio aprobada y versión nueva |
| PI y datos personales (O-14, O-15) | el contrato está en borrador | solo por versión nueva |
| Pago y soporte (O-11, O-13) | el pago está `registrado` | inmutables tras `conciliado`; corrección por ajuste registrado con motivo |
| Liquidación (O-16) | el contrato está abierto | congelada al cerrar; reapertura por enmienda versionada |
| Acta (O-18) | el acta está abierta | inmutable; corrección por acta nueva |
| Entregable y envío (módulo 3) | el entregable está `pending` | envío inmutable; decisión append-only |

### 9.7 Propiedad por parte

Los datos maestros no son de edición libre para ambas partes:

1. Cada parte edita **solo su** identidad, contactos, representantes y obligaciones (O-01, O-02, O-03).
2. La contraparte tiene **lectura** sobre esos datos; no puede alterarlos (CV-20).
3. El cambio de representante o de facultad lo **confirma la parte representada**; en campos críticos se exige doble confirmación.
4. Toda edición registra valor anterior, valor nuevo, autor, fecha y motivo.

### 9.8 Limitación declarada sobre datos personales (RSF2-04)

El MVP registra los datos personales de contacto necesarios para el contrato, pero **no habilita** el ejercicio de derechos del titular (acceso, rectificación, supresión, revocatoria, oposición ni queja). Mientras RP-20 no se resuelva:

- el sistema **no se declara apto** para tratamientos que exijan esos derechos;
- la limitación consta como riesgo **R-08** y debe aceptarse expresamente en la aprobación;
- el tratamiento se limita a los datos indispensables de identificación y contacto contractual.

---

## 10. Reglas de negocio

### 10.1 RN-01 a RN-12 alineadas con las decisiones

| ID | Regla | Requisitos | Decisión que la parametriza | Estado |
|---|---|---|---|---|
| RN-01 | Un contrato solo puede tener una versión vigente; las anteriores se conservan y no se editan. | RF-05 | — | **Cerrada** |
| RN-02 | Un contrato no se marca "completo" si faltan secciones obligatorias de su tipo. | RF-03 | DP-05 (c) | Cerrada; catálogo de tipos pendiente (RP-04) |
| RN-03 | Todo entregable debe tener al menos un criterio de aceptación con condición observable y método. | RF-06, RF-07 | — | **Cerrada** |
| RN-04 | Un cambio no se ejecuta sin decisión registrada de **ambas** partes facultadas, y no la otorga quien registró la solicitud. | RF-11, RF-12 | DP-01 (b), DP-04 (c) | **Cerrada** |
| RN-05 | Una entrega no se marca "entregada" sin evidencia asociada al entregable y a la versión. | RF-13 | — | **Cerrada** |
| RN-06 | La aceptación exige criterios cumplidos o justificación registrada y firma del Cliente; el rechazo exige observaciones; el silencio **no** produce efecto. | RF-14 | DP-07 (c + 3), DP-19 (b) | Cerrada; plazo por defecto pendiente (RP-01) |
| RN-07 | El pago acumulado no supera el valor pactado sin advertencia y justificación registrada; un pago sin soporte exigible queda `no soportado` y no computa en el saldo conciliado. | RF-09, RF-10 | DP-21 (b), DP-06 (c) | Cerrada; umbral de doble revisión pendiente (RP-10) |
| RN-08 | Si se tratan datos personales, se exigen finalidad, base, categorías, **rol declarado**, retención y responsable identificado. | RF-18 | DP-23 (c), DP-11 (b) | Cerrada; plazos y categorías pendientes (RP-06, RP-07) |
| RN-09 | El contrato no se cierra con obligaciones pendientes sin responsable y nueva fecha; la liquidación detallada se registra y se congela. | RF-26, RF-27 | DP-08 (c), DP-09 (b) | Cerrada; tipos de obligación pendientes (RP-04) |
| RN-10 | Toda escritura sobre objetos contractuales y toda lectura sensible se registra con autor, fecha, objeto, resultado y referencia de integridad. | RF-22 | DP-10 (b) | Cerrada; volumen a dimensionar (RP-09) |
| RN-11 | El Administrador no aprueba contenido contractual; edita solo metadatos operativos, con doble control y registro. | RF-02, RF-12 | DP-02 (b), DP-04 (c) | Cerrada; lista de metadatos pendiente (RP-03) |
| RN-12 | El Revisor/Auditor no crea, edita ni aprueba; consulta, anota y exporta evidencia dentro de su alcance. Es opcional por contrato. | RF-02, RF-22 | DP-03 (b), DP-22 (b) | **Cerrada** |

### 10.2 Vacíos de reglas detectados

RN-01 a RN-12 **no cubren** doce requisitos: RF-01 (sesión), RF-04 (partes), RF-08 (hitos), RF-15 y RF-16 (garantías y soporte), RF-17 (PI), RF-19 (alertas), RF-20 (reportes), RF-21 (búsqueda), RF-23 (exportación), RF-24 (actas) y RF-25 (panel). No se inventan reglas nuevas para cubrirlos: su comportamiento queda gobernado por el criterio de aceptación del RF y por los controles CV aplicables. El vacío se registra como hallazgo abierto H-V2-01 (§18).

---

## 11. Casos de uso

Catálogo derivado de los 27 RF existentes. No crea alcance: cada CU tiene exactamente un RF de origen.

### 11.1 Catálogo CU-01 a CU-27

| CU | Nombre | Actor principal | RF | Flujo principal | Alternativas y excepciones | CA |
|---|---|---|---|---|---|---|
| CU-01 | Iniciar sesión | Todos | RF-01 | Credenciales → segundo factor si es privilegiado → sesión con expiración → registro del acceso | Credenciales inválidas: error genérico y contador; bloqueo por intentos; sesión expirada | CA-RF-01, CV-04 |
| CU-02 | Administrar roles y membresías | AC-01 | RF-02 | Elegir contrato → asignar rol a usuario → segundo administrador confirma → registro | Autoasignación denegada; usuario que es parte del contrato no puede ser AC-04; doble membresía decisoria AC-02/AC-03 denegada (CV-16); sin segunda persona se bloquea | CA-RF-02, CV-03, CV-05, CV-16 |
| CU-03 | Crear contrato desde plantilla | AC-02, AC-03 | RF-03 | Elegir tipo → plantilla vigente → partes → secciones obligatorias → validación → borrador versionado | Falta sección: lista de faltantes; entidad pública: bloqueo (DP-20); parte duplicada: rechazo | CA-RF-03, CV-07 |
| CU-04 | Registrar partes y representantes | AC-02, AC-03 | RF-04 | Cada parte registra sus datos → representante con facultad y vigencia → confirmación de la parte representada → validación | Identificación duplicada: rechazo; contraparte intenta editar: denegado (CV-20); representante vencido: no puede decidir | CA-RF-04, CV-09, CV-20 |
| CU-05 | Versionar y consultar historial | AC-02, AC-03 | RF-05 | Cambio aprobado o enmienda → nueva versión con autor, fecha y motivo → anterior inmutable y consultable | Intento de editar versión anterior: denegado y registrado | CA-RF-05 |
| CU-06 | Definir alcance y entregables | AC-02, AC-03 | RF-06 | Registrar entregable (ID, descripción, exclusiones, supuestos) → criterios → cierre del borrador | Entregable sin criterio: bloqueado por RN-03; cambio tras cierre: solicitud y versión nueva (CV-19) | CA-RF-06, CV-19 |
| CU-07 | Definir criterios de aceptación | AC-02, AC-03 | RF-07 | Por entregable: condición observable y método → validación → cierre del borrador | Criterio vacío o sin método: rechazo; cambio tras cierre: versión nueva (CV-19) | CA-RF-07, CV-19 |
| CU-08 | Programar hitos y responsables | AC-02, AC-03 | RF-08 | Hito con fecha y responsable → registro en MOD-01 → alerta según configuración | Sin responsable: rechazo; fecha pasada: advertencia registrada | CA-RF-08 |
| CU-09 | Registrar precio, anticipos y pagos | AC-02 | RF-09 | Precio y moneda → pago (fecha, monto, medio, referencia) → saldo registrado → advertencia por exceso | Exceso sin justificación: bloqueado (RN-07); moneda distinta de la del contrato: rechazo | CA-RF-09 |
| CU-10 | Registrar soportes y conciliar pagos | AC-02 | RF-10 | Adjuntar soporte → estado `registrado` → conciliar con usuario distinto si se exige → saldo conciliado | Tipo sin soporte exigible: puede conciliar con justificación; sin soporte: `no soportado`; mismo usuario: denegado; pago conciliado: inmutable (CV-19) | CA-RF-10, CV-06, CV-19 |
| CU-11 | Solicitar cambio | AC-02, AC-03 | RF-11 | Tipo, justificación y alcance afectado → estado pendiente → no modifica la versión | Sin justificación: rechazo; contrato cerrado: no admite solicitud | CA-RF-11 |
| CU-12 | Evaluar y decidir cambio | AC-02 y AC-03 | RF-12 | Evaluación de impacto → decisión de cada parte con firma → ambas favorables: nueva versión; rechazo: cierre con motivo | Solicitante intenta aprobar: denegado; una sola aprobación: sigue pendiente | CA-RF-12, CV-01, CV-15 |
| CU-13 | Registrar entrega con evidencia | AC-03 | RF-13 | Elegir entregable y versión → adjuntar evidencia → estado entregada → notificación con acuse | Sin evidencia: no se marca entregada; sin acuse: no corre plazo | CA-RF-13 |
| CU-14 | Aceptar o rechazar entrega | AC-02 | RF-14 | Revisar criterios → aceptar (criterios cumplidos o justificación) o rechazar (observaciones) → firma → estado y fecha límite | Silencio al vencer: sin efecto, "plazo vencido"; Desarrollador intenta aceptar: denegado | CA-RF-14, CV-15 |
| CU-15 | Registrar garantías y vencimientos | AC-02, AC-03 | RF-15 | Cobertura, inicio y fin → vigente o vencida → alerta con anticipación del evento | Garantía sin fin: rechazo; vencida sin alerta configurada: se muestra en panel | CA-RF-15 |
| CU-16 | Gestionar solicitud de soporte | AC-02, AC-03 | RF-16 | Solicitud con prioridad → fecha compromiso por nivel → estado → reporte de incumplidas | Nivel no definido: no se calcula fecha compromiso | CA-RF-16 |
| CU-17 | Declarar PI y licencias | AC-03 declara; AC-02 revisa | RF-17 | Titularidad → inventario de terceros con licencia o declaración de ausencia → validación de completitud → completo | Terceros sin licencia: no completo; cambio tras cierre: versión nueva (CV-19) | CA-RF-17, CV-19 |
| CU-18 | Declarar tratamiento de datos | AC-02 | RF-18 | Marcar tratamiento → finalidad, base, categorías, rol, retención y responsable → validación de completitud | Rol sin declarar: no completo; retención vencida: disposición registrada; derechos del titular fuera del MVP (§9.8) | CA-RF-18, CV-10 |
| CU-19 | Generar y consultar alertas | Sistema | RF-19 | Evento → regla por evento → mensaje minimizado con enlace autenticado → envío y registro | Fallo de envío: registrado; destinatario no verificado: no se envía | CA-RF-19, CV-12 |
| CU-20 | Consultar y exportar reportes | Todos (con alcance) | RF-20 | Filtros → resultado acotado por membresía → exportación PDF/CSV → total comparado | Sin membresía: sin resultados; exportación sin permiso: denegada | CA-RF-20, CV-13 |
| CU-21 | Buscar contratos | Todos | RF-21 | Criterios ID, parte, estado y rango de fechas → resultados permitidos | Búsqueda sin coincidencias: vacío explícito; acceso denegado registrado | CA-RF-21 |
| CU-22 | Consultar y exportar bitácora | AC-01, AC-04 | RF-22 | Seleccionar contrato → consultar registros con datos de terceros enmascarados → exportar con prueba de integridad → registrar acceso | Sin autorización: denegado; alteración detectada: se registra y se alerta | CA-RF-22, CV-08, CV-11 |
| CU-23 | Exportar expediente completo | AC-04; AC-01 justificado | RF-23 | Permiso propio → alcance por contrato → paquete PDF/CSV con índice y manifiesto → registro | Contrato ajeno: denegado; datos de terceros: excluidos o enmascarados | CA-RF-23, CV-13 |
| CU-24 | Registrar acta | AC-02, AC-03 | RF-24 | Fecha, participantes y decisiones → vínculo a la versión vigente → cierre inmutable | Edición tras cierre: denegada; corrección por acta nueva | CA-RF-24 |
| CU-25 | Consultar panel de estado y pendientes | Todos | RF-25 | Estado del contrato y pendientes según rol y membresía → enlace al expediente | Pendiente sin datos: no se muestra; cobertura parcial declarada | CA-RF-25 (parcial) |
| CU-26 | Cerrar contrato con liquidación | AC-02, AC-03 | RF-26 | Causal y fecha → obligaciones en estado definido → liquidación detallada → confirmación bilateral si RP-19 → cierre congelado → auditoría | Obligación pendiente sin responsable: bloqueado; sin RP-19: cierre registrado con causal y auditoría, sin declararlo bilateral | CA-RF-26, CV-02, CV-16 |
| CU-27 | Gestionar obligaciones | AC-02, AC-03 | RF-27 | Responsable, descripción y plazo (o "sin plazo" con justificación) → estados → vencidas visibles | Sin plazo ni justificación: rechazo; incumplida: requiere nueva fecha | CA-RF-27 |

### 11.2 Flujos detallados de los casos críticos

**CU-12 · Evaluar y decidir cambio**

1. El solicitante registra la solicitud (CU-11); queda en estado `pendiente` y no altera la versión vigente.
2. El sistema calcula y muestra el impacto declarado: alcance, plazo y precio afectados.
3. Cada parte facultada registra su decisión con firma electrónica simple, en cualquier orden.
4. Si ambas decisiones son favorables, el sistema genera una versión nueva con autor, fecha y motivo, y actualiza los términos afectados.
5. Si una parte rechaza, el cambio se cierra con motivo y no se genera versión.
6. Toda decisión, incluida la denegación por autoaprobación, queda en la bitácora.

*Excepciones:* el solicitante intenta aprobar su propia solicitud → denegado (CV-01). Una parte no responde → el cambio sigue `pendiente`; no hay aprobación por silencio.

**CU-14 · Aceptar o rechazar entrega**

1. El Desarrollador registra la entrega con evidencia (CU-13); el sistema notifica al Cliente y registra el acuse.
2. El Cliente revisa los criterios del entregable.
3. Para aceptar: marca criterios cumplidos o registra justificación; firma.
4. Para rechazar: registra observaciones; firma.
5. El sistema fija el estado y muestra la fecha límite calculada según el plazo configurado.
6. Si el plazo vence sin decisión, el estado **no cambia**: se marca "plazo vencido" y el pendiente permanece.

*Excepciones:* sin acuse de notificación no corre el plazo (RN-06). El Desarrollador no puede aceptar su propia entrega (matriz O-08).

**CU-10 · Registrar soportes y conciliar pagos**

1. El Cliente registra el pago (CU-09). El pago nace en estado `registrado`.
2. El sistema consulta si el tipo de contrato exige soporte.
3. Si exige y no hay soporte: el pago pasa a `no soportado`; se muestra en "pagos sin soporte" y no entra en el saldo conciliado.
4. Si hay soporte: se adjunta y queda disponible para conciliación.
5. La conciliación la realiza un usuario distinto del registrador cuando el tipo o el umbral lo exigen; registra fecha y resultado.
6. El saldo se muestra en dos cifras: registrado y conciliado.

*Excepciones:* el mismo usuario intenta registrar y conciliar cuando se exige separación → denegado (CV-06). Pago que supera el valor pactado → advertencia y justificación obligatoria (RN-07).

**CU-22 · Consultar y exportar bitácora**

1. AC-01 o AC-04 autorizado selecciona un contrato con membresía o autorización vigente.
2. El sistema muestra los registros del contrato: autor, fecha, objeto, versión, acción, resultado.
3. El acceso queda registrado, incluida la consulta.
4. Al exportar, el sistema incluye la prueba de integridad del rango exportado.
5. Cualquier intento de alteración se detecta en la verificación y se registra.

*Excepciones:* AC-02 y AC-03 no acceden a la bitácora (O-19). AC-04 sin autorización vigente → denegado.

---

## 12. Criterios de aceptación y trazabilidad

### 12.1 Criterios de aceptación

Cada criterio conserva el enunciado de la v0.2 (Tabla 6.1 y 6.2); la v0.3 mantiene el enunciado y cambia solo el estado o la adición indicada. "Cerrado" significa que el criterio ya puede verificarse; "condicionado" que depende de un parámetro o de una decisión pendiente.

| CA | Criterio verificable | Adición v0.3 | Estado |
|---|---|---|---|
| CA-RF-01 | Credenciales válidas acceden solo a las funciones del rol; error genérico; sesión expira por inactividad | Política estricta y MFA privilegiado (DP-25) | Condicionado (RP-05) |
| CA-RF-02 | Acción no permitida se deniega en el servidor y se registra | Matriz por objeto y por contrato; sin autoasignación | **Cerrado** |
| CA-RF-03 | No se marca "completo" si falta sección obligatoria; se listan los faltantes | Secciones por tipo; plantilla versionada | Condicionado (RP-04) |
| CA-RF-04 | Al menos dos partes con identificación y representante; sin duplicados | Representante con facultad vigente; bloqueo de entidad pública | **Cerrado** |
| CA-RF-05 | Nueva versión con autor, fecha y motivo; anterior consultable e inmutable; vigente única | Nueva versión por cambio bilateral (DP-01) | **Cerrado** |
| CA-RF-06 | Entregable con ID, descripción, exclusiones y supuestos | — | **Cerrado** |
| CA-RF-07 | Al menos un criterio con condición observable y método; se rechazan vacíos | Criterios completos; la aceptación se ejerce en O-08 con no autoaprobación | **Cerrado** |
| CA-RF-08 | Hitos con fecha y responsable; panel muestra vencidos y próximos con ventana configurable | Hito como dato de MOD-01 | Cerrado (P1) |
| CA-RF-09 | Precio en la moneda del contrato; saldo calculado; exceso advierte y exige justificación | Saldo registrado y saldo conciliado; moneda configurable | **Cerrado** |
| CA-RF-10 | Cada pago puede asociarse a factura; se muestran pagos sin factura y facturas sin pago | Obligatoriedad por tipo; estado `no soportado`; conciliación separada | Condicionado (RP-02) |
| CA-RF-11 | Solicitud con ID, solicitante, fecha, tipo, justificación y estado pendiente; no modifica la versión | — | **Cerrado** |
| CA-RF-12 | Aprobación por partes facultadas; no la otorga quien registró; genera versión; rechazo con motivo; auditoría | Decisión bilateral con usuarios distintos; firma simple sujeta a RP-16 | **Cerrado** |
| CA-RF-13 | Entrega asociada a entregable y versión; sin evidencia no se marca entregada | Notificación con acuse registrado | **Cerrado** |
| CA-RF-14 | Aceptación con criterios cumplidos o justificación; rechazo con observaciones; fecha límite y estado | Silencio sin efecto; firma del Cliente | Condicionado (RP-01, RP-16) |
| CA-RF-15 | Garantías vigentes y vencidas; alerta con la anticipación definida | Anticipación configurable por evento | Cerrado (P1) |
| CA-RF-16 | Estado, prioridad y fecha compromiso por nivel; se reportan las incumplidas | — | **Cerrado** |
| CA-RF-17 | Titularidad más inventario de terceros con licencia, o declaración de ausencia | Sin acto de aprobación; cambio por versión nueva | **Cerrado** |
| CA-RF-18 | Finalidad, base, categorías, rol, retención y responsable identificado | Rol obligatorio por contrato (DP-23); retención por categoría | Condicionado (RP-06, RP-07) |
| CA-RF-19 | Alerta con anticipación configurada y canal al rol responsable; historial consultable | Configurable por evento; mensaje minimizado | Condicionado (RP-14) |
| CA-RF-20 | Reporte con filtros y exportación a formato abierto; total comparado con el conjunto filtrado | PDF y CSV; permiso de exportación y registro | **Cerrado** |
| CA-RF-21 | Encuentra por ID, parte, estado y rango de fechas; solo resultados permitidos | Membresía obligatoria; denegación registrada | **Cerrado** |
| CA-RF-22 | Toda acción crítica genera registro no editable; AC-01 y revisor autorizado consultan y exportan | Toda escritura más lecturas sensibles; por contrato; acceso registrado | **Cerrado** |
| CA-RF-23 | Paquete con documentos, metadatos e índice autónomo | PDF y CSV; manifiesto; permiso propio | Condicionado (RP-13) |
| CA-RF-24 | Acta vinculada a contrato y versión; fecha, participantes y decisiones | Inmutable al cerrar; dueño MOD-01 | Condicionado (RP-15) |
| CA-RF-25 | Panel con estado y los cinco pendientes definidos | **Cobertura parcial declarada: 3 de 5 en MVP** | **Condicionado** (RP-18) |
| CA-RF-26 | Solo "cerrado" con causal, fecha, liquidación y obligaciones en estado; pendientes con responsable y nueva fecha; auditoría | Liquidación detallada y congelada; cierre bilateral condicionado (RP-19) | **Condicionado** (RP-19) |
| CA-RF-27 | Obligación con responsable, descripción y plazo; "sin plazo" con justificación; vencidas y estado | Plazo por tipo de obligación | Condicionado (RP-04) |

**Criterios de control.** Los CA-CTRL-01 a CA-CTRL-21 son, uno a uno, las verificaciones de CV-01 a CV-21 (§9.5). No se duplican. CA-CTRL-17 sustituye la referencia anterior a CA-CTRL-06 (anotaciones); CA-CTRL-18 la de CA-CTRL-07 (hitos y alertas); CA-CTRL-21 la de CA-CTRL-08 (actas).

### 12.2 Trazabilidad completa RF → F → MOD → RN → CU → CA

| RF | F | MOD | RN | CU | CA | Decisión | MVP |
|---|---|---|---|---|---|---|---|
| RF-01 | F-01 | MOD-08 | — | CU-01 | CA-RF-01 | DP-25 | Sí |
| RF-02 | F-02, F-22.1 | MOD-08 | RN-11, RN-12 | CU-02 | CA-RF-02 | DP-02, DP-04, DP-22 | Sí |
| RF-03 | F-03, F-22.2 | MOD-01, MOD-08 | RN-02 | CU-03 | CA-RF-03 | DP-05 | Sí |
| RF-04 | F-03 | MOD-01 | — | CU-04 | CA-RF-04 | DP-20 | Sí |
| RF-05 | F-04 | MOD-01 | RN-01 | CU-05 | CA-RF-05 | DP-19 | Sí |
| RF-06 | F-05 | MOD-02 | RN-03 | CU-06 | CA-RF-06 | — | Sí |
| RF-07 | F-05 | MOD-02 | RN-03 | CU-07 | CA-RF-07 | DP-04 | Sí |
| RF-08 | F-16 | MOD-01, MOD-06 | — | CU-08 | CA-RF-08 | DP-26 | No (P1) |
| RF-09 | F-10 | MOD-04 | RN-07 | CU-09 | CA-RF-09 | DP-21, DP-16 | Sí |
| RF-10 | F-11 | MOD-04 | RN-07 | CU-10 | CA-RF-10 | DP-06, DP-21 | Sí (mínimo) |
| RF-11 | F-08 | MOD-03 | RN-04 | CU-11 | CA-RF-11 | DP-04 | Sí |
| RF-12 | F-09 | MOD-03 | RN-04 | CU-12 | CA-RF-12 | DP-01, DP-04, DP-19 | Sí |
| RF-13 | F-06 | MOD-02 | RN-05 | CU-13 | CA-RF-13 | DP-04 | Sí |
| RF-14 | F-07 | MOD-02 | RN-06 | CU-14 | CA-RF-14 | DP-07, DP-19 | Sí |
| RF-15 | F-18 | MOD-09 | — | CU-15 | CA-RF-15 | DP-26 | No (P1) |
| RF-16 | F-18 | MOD-09 | — | CU-16 | CA-RF-16 | — | No (P1) |
| RF-17 | F-12 | MOD-05 | — | CU-17 | CA-RF-17 | DP-04 | Sí |
| RF-18 | F-13 | MOD-05 | RN-08 | CU-18 | CA-RF-18 | DP-23, DP-11 | Sí |
| RF-19 | F-16 | MOD-06 | — | CU-19 | CA-RF-19 | DP-26 | No (P1) |
| RF-20 | F-17 | MOD-06 | — | CU-20 | CA-RF-20 | DP-24 | No (P1) |
| RF-21 | F-15 | MOD-06 | — | CU-21 | CA-RF-21 | — | Sí |
| RF-22 | F-19 | MOD-07 | RN-10, RN-12 | CU-22 | CA-RF-22 | DP-10, DP-22 | Sí |
| RF-23 | F-20 | MOD-07 | — | CU-23 | CA-RF-23 | DP-24 | No (P2) |
| RF-24 | F-21 | MOD-01 | — | CU-24 | CA-RF-24 | DP-04 | No (P1) |
| RF-25 | F-15 | MOD-06 | — | CU-25 | CA-RF-25 | — | **Parcial** |
| RF-26 | F-14 | MOD-01 | RN-09 | CU-26 | CA-RF-26 | DP-08, DP-09 | Sí |
| RF-27 | F-14 | MOD-01 | RN-09 | CU-27 | CA-RF-27 | DP-08 | Sí |

### 12.3 Verificación de cobertura

| Comprobación | Resultado |
|---|---|
| RF con F asignada | 27 de 27 |
| RF con CU | 27 de 27 (uno a uno) |
| RF con CA | 27 de 27 |
| RF con RN | 15 de 27; 12 sin regla (H-V2-01) |
| RF con cobertura plena en MVP | 19 de 27 (7 son P1 o P2; 1 es parcial) |
| RF con cobertura **parcial** en MVP | 1 (RF-25) |
| F sin RF | F-22.3 (respaldos, derivada de RNF-13; condicionada) |
| CU sin RF | 0 |
| DP sin incorporar | 0 de 26 |
| AF sin tratar | 0 de 8 |
| RSF sin clasificar | 0 de 23 |
---

## 13. Resolución de las tensiones entre decisiones

Las cuatro tensiones registradas no son contradicciones: son combinaciones que exigen una regla de articulación. Cada una se resuelve aquí de forma documental, con su estado declarado.

### 13.1 T-01 · DP-21 (registrar y conciliar) + DP-06 (soporte por tipo)

| Campo | Contenido |
|---|---|
| Tensión | La conciliación exige un soporte; si un tipo de contrato no lo exige, el pago no podría conciliarse por la misma vía. |
| Regla propuesta | Todo pago tiene dos dimensiones independientes: **existencia** (registrado) y **verificación** (conciliado). La exigibilidad del soporte la define el tipo de contrato. Si el tipo lo exige y falta, el pago queda `no soportado` y no entra en el saldo conciliado. Si el tipo no lo exige, se concilia con referencia y justificación registrada. |
| Verificación | CV-06: dos tipos de contrato, uno con soporte obligatorio y otro sin él; el estado y el saldo difieren según la regla. |
| Estado | **Cerrada funcionalmente.** Residual: qué tipos exigen soporte (RP-02) y el umbral de doble revisión (RP-10). |

### 13.2 T-02 · DP-02 (el Administrador edita metadatos) + DP-04 (reglas por módulo)

| Campo | Contenido |
|---|---|
| Tensión | Permitir edición administrativa puede reabrir la autoaprobación y la alteración de términos contractuales. |
| Regla propuesta | La edición administrativa se limita a una **lista cerrada de metadatos operativos** y nunca alcanza términos contractuales. Se aplica la regla por módulo: en los módulos con decisión (alcance, entregas, cambios, pagos, PI, datos, cierre) el Administrador solo consulta. Toda edición administrativa exige motivo, registra valor anterior y nuevo, y sobre contratos no borrador exige segunda persona. |
| Verificación | CV-03 y matriz §9.2: intento de editar un término contractual desde el perfil administrativo → denegado y registrado; intento de aprobar → denegado por RN-11. |
| Estado | **Cerrada funcionalmente.** Residual: la lista cerrada de metadatos (RP-03). |

### 13.3 T-03 · DP-22 (Revisor/Auditor opcional) + DP-03 / DP-10 (anotaciones y auditoría)

| Campo | Contenido |
|---|---|
| Tensión | Si AC-04 es opcional, la revisión y la auditoría pueden quedar sin responsable formal. |
| Regla propuesta | AC-04 se asigna por contrato y es revocable; no puede ser un usuario que sea parte del contrato. Sin AC-04: el expediente lo declara, la bitácora queda disponible solo para AC-01 con registro de cada acceso, y la integridad verificable impide la alteración. Las anotaciones de AC-04 son opcionales y nunca alteran estados. |
| Verificación | CV-08 y CV-11: contrato sin AC-04 (solo AC-01, con registro) y con AC-04 (alcance acotado); alteración de bitácora detectada. |
| Estado | **Cerrada funcionalmente con riesgo residual declarado (R-03).** No se elimina la concentración en AC-01. |

### 13.4 T-04 · DP-23 (rol dual) + DP-11 (retención legal)

| Campo | Contenido |
|---|---|
| Tensión | El rol cambia según el caso y, con él, las obligaciones de retención. |
| Regla propuesta | El rol se determina **por contrato y por tratamiento**, se registra en el expediente y es obligatorio. Como encargado, ContratoTech retiene según instrucción del Cliente dentro del plazo legal. Como responsable de tratamientos propios (soporte, seguridad, analítica), los declara y aplica su propio plazo. La retención opera por categoría, con disposición registrada y bloqueo por disputa. |
| Verificación | CA-RF-18 y CV-10: contrato sin rol declarado no se marca completo; categoría vencida se dispone; categoría en disputa no se elimina. |
| Estado | **Cerrada funcionalmente.** Residual: plazos legales por categoría (RP-06) e inventario de tratamientos propios (RP-07). |

---

## 14. Requisitos no funcionales con valores decididos

| RNF | Requisito | Valor decidido | Decisión | Verificación | Estado |
|---|---|---|---|---|---|
| RNF-01 | Autenticación robusta | Política estricta; MFA en roles privilegiados | DP-25 (b) | CV-04; revisión de configuración | Condicionado (RP-05) |
| RNF-02 | Autorización en servidor | Denegación aunque se manipule la interfaz | DP-04 (c) | Prueba de acceso directo a recurso ajeno | **Cerrado** |
| RNF-03 | Cifrado en tránsito y reposo | TLS obligatorio; reposo para datos personales y evidencia | DP-25 (b) | Prueba de cifrado en tránsito y en reposo | Condicionado (RP-05) |
| RNF-04 | Disponibilidad | **99 % mensual** | DP-13 (b) | Reporte mensual con ventana declarada | Condicionado (RP-11) |
| RNF-05 | Rendimiento | p95 < 2 s con el volumen del piloto | DP-12 (c) | Medición con el volumen declarado | Condicionado (RP-09) |
| RNF-06 | Capacidad | Sin degradación > 20 % sobre la línea base del piloto | DP-12 (c) | Prueba de carga con volumen del piloto | Condicionado (RP-09) |
| RNF-07 | Usabilidad | 5 participantes; alta guiada en ≤ 15 min | DP-18 (a) | Protocolo documentado con resultados | Condicionado (RP-12) |
| RNF-08 | Accesibilidad | **WCAG 2.1 AA** en flujos críticos | DP-17 (a) | Auditoría de accesibilidad sin fallos A/AA | **Cerrado** |
| RNF-09 | Auditabilidad e integridad | Registro no modificable; retención documentada | DP-10 (b), DP-11 (b) | CV-11 y CV-10 | Condicionado (RP-06) |
| RNF-10 | Interoperabilidad | **PDF y CSV**; API documentada y versionada | DP-24 (b) | Exportación probada y comparada | **Cerrado** |
| RNF-11 | Mantenibilidad | Flujos críticos con pruebas automatizadas | — | Análisis estático sin hallazgos críticos | No evaluable en esta fase |
| RNF-12 | Protección de datos | Finalidad, base, retención y responsable por tratamiento | DP-23 (c) | CA-RF-18 | Condicionado (RP-06, RP-07) |
| RNF-13 | Respaldo y recuperación | **RPO ≤ 24 h; RTO ≤ 8 h**; restauración probada | DP-14 (a) | Evidencia de restauración con fecha y resultado | **Cerrado** |
| RNF-14 | Compatibilidad | Dos últimas versiones de navegadores mayoritarios; 360–1920 px | DP-15 (a) | Matriz de pruebas ejecutada | Condicionado (RP-12) |
| RNF-15 | Localización | Español; moneda y fecha configurables por contrato | DP-16 (b) | Prueba con dos monedas | Condicionado (RP-12) |
| RNF-16 | Sello de tiempo e integridad | Fuente de tiempo sincronizada; integridad verificable | DP-10 (b) | CV-11 | Condicionado (RP-08) |

---

## 15. Reglas pendientes

Lo que sigue **no se responde aquí**: depende de una decisión del usuario, de revisión jurídica o de diseño técnico. No se inventan valores.

| ID | Qué falta definir | Por qué no se cierra en este documento | Responsable | Bloquea |
|---|---|---|---|---|
| RP-01 | Plazo de aceptación por defecto | DP-07 eligió "configurable" sin fijar valor | Usuario | Cerrar CA-RF-14 |
| RP-02 | Tipos de contrato que exigen soporte de pago | DP-06 eligió "por tipo" sin listar tipos | Usuario | Cerrar CA-RF-10 |
| RP-03 | Lista cerrada de metadatos editables por AC-01 | DP-02 eligió "metadatos" sin delimitarlos | Usuario | Cerrar RN-11 |
| RP-04 | Catálogo de tipos de contrato y de obligación, con secciones y plazos | DP-05 y DP-08 remiten a configuración por tipo | Usuario | Cerrar RN-02 y RN-09 |
| RP-05 | Cifras de sesión, intentos, bloqueo y versión mínima de TLS | DP-25 eligió "estrictos" sin números | Diseño de seguridad | Cerrar RNF-01/03 |
| RP-06 | Plazos legales de retención por categoría | Requiere revisión jurídica | Revisión jurídica externa | Cerrar RN-08 y RNF-09 |
| RP-07 | Categorías sensibles e inventario de tratamientos propios | Requiere definición jurídica y de negocio | Usuario y revisión jurídica | Cerrar RSF-11 |
| RP-08 | Mecanismo de sello de tiempo e integridad verificable | Es decisión técnica | Diseño técnico | Cerrar CV-11 |
| RP-09 | Volumen y métricas del piloto | DP-12 eligió "piloto" sin cifras | Usuario y operación | Cerrar RNF-05/06 |
| RP-10 | Umbral de doble revisión en pagos | No fue objeto de decisión | Usuario | Cerrar CV-06 |
| RP-11 | Ventana de medición y exclusiones de disponibilidad | Operativo | Operación | Cerrar RNF-04 |
| RP-12 | Navegadores, monedas y protocolo de usabilidad | Valores operativos | Usuario y pruebas | Cerrar RNF-07/14/15 |
| RP-13 | Cifrado y vigencia de la exportación | Decisión técnica | Diseño técnico | Cerrar CV-13 |
| RP-14 | Anticipación y canales por defecto de alertas | DP-26 eligió "configurable" sin valores | Usuario | Cerrar CA-RF-19 |
| RP-15 | Confirmación de participantes en actas | No está en RF-24 | Usuario | Cerrar RSF-16 |
| RP-16 | Enmienda de RF-12 y RF-14 para incorporar firma simple | DP-19 añade alcance no previsto en esos RF | Usuario | Cerrar R-02 |
| RP-17 | Inclusión de F-22.3 (respaldos) en el MVP | No tiene RF propio | Usuario | Cerrar AF-02 residual |
| RP-18 | Enmendar RF-25 o aceptar cobertura parcial | DP no cubre el panel | Usuario | Cerrar R-01 |
| RP-19 | Exigir decisión bilateral en el cierre | RF-26 no la exige | Usuario | Cerrar RSF-02 residual |
| RP-20 | Flujo de derechos del titular | No existe en los 27 RF | Usuario | Cerrar RSF-08 |
| RP-21 | Control de archivos: formatos, tamaños, antimalware, cuarentena | Decisión técnica | Diseño técnico | Cerrar RSF-17 |
| RP-22 | Recertificación periódica de accesos | Operativo | Operación | Cerrar RSF-19 residual |
| RP-23 | Registro de incidentes y gestión de proveedores | No existe en los 22 F | Usuario | Cerrar RSF-21 |
| RP-24 | Confirmación de cierre bilateral o regulación del cierre unilateral | RP-19 sigue abierto; el cierre no se declara bilateral | Usuario | Cerrar CA-RF-26 |
| RP-25 | Separación de roles y permisos entre administración funcional y de seguridad | AF-07 sigue parcial; el doble control es compensatorio | Usuario | Cerrar AF-07 |
| RP-26 | Mapeo completo de AUD-01 a AUD-13 | AF-01 parcial; el DOCX no se releyó en esta versión | Analista y revisión | Cerrar AF-01 |

---

## 16. Cobertura de los hallazgos de seguridad (RSF-01 a RSF-23)

| RSF | Hallazgo (síntesis) | Tratamiento en v0.3 | Estado |
|---|---|---|---|
| RSF-01 | Autoaprobación por separación solo de rol | Matriz por objeto, regla por módulo, CV-01, CV-16 y CV-19; edición por estado | **Incorporado** |
| RSF-02 | Cierre como edición, no como decisión | CV-02 congela liquidación; cierre bilateral condicionado a RP-19 | **Mitigado**; decisión en RP-19 |
| RSF-03 | Sin pertenencia usuario–contrato ni separación de organizaciones | Modelo organización → contrato → objeto, denegación por defecto (§9.1) y propiedad por parte (CV-20) | **Incorporado** |
| RSF-04 | Bitácora abierta a todos los roles | O-19: solo AC-01 y AC-04 autorizado, por contrato | **Incorporado** |
| RSF-05 | Sin registro de lecturas, descargas ni exportaciones | CV-08 y DP-10: lecturas sensibles registradas | **Incorporado** |
| RSF-06 | Concentración de poder del Administrador | Dos funciones administrativas, CV-03/04/05/14; separación de roles en RP-25 | **Parcial**: doble control compensatorio |
| RSF-07 | Exportación controlada solo por rol | CV-13: permiso propio, alcance por contrato, manifiesto y registro | **Incorporado**; cifrado en RP-13 |
| RSF-08 | Sin flujo de derechos del titular | MVP no habilita derechos; limitación declarada (§9.8) | **Limitación declarada** (RP-20, R-08) |
| RSF-09 | Pagos sin soporte ni verificación independiente | CV-06: soporte mínimo, estado `no soportado`, conciliación separada; inmutable tras conciliar (CV-19) | **Incorporado** |
| RSF-10 | Decisiones atribuidas al rol, no a representante facultado | CV-09: representante con facultad y vigencia; propiedad por parte (CV-20) | **Incorporado** |
| RSF-11 | Sin distinción de datos sensibles | Requiere definir categorías; no se inventan | **Pendiente de decisión** (RP-07) |
| RSF-12 | Retención sin ejecución ni bloqueo | CV-10: disposición por categoría y bloqueo por disputa | **Incorporado**; plazos en RP-06 |
| RSF-13 | Cambios sin umbrales ni doble control | DP-01 impone decisión bilateral; no se adoptaron umbrales | **Mitigado** |
| RSF-14 | Silencio y plazo sin prueba de notificación | DP-07: silencio sin efecto; notificación con acuse (RN-06) | **Incorporado** |
| RSF-15 | MOD-06 crea hitos y alertas | Hito en MOD-01; MOD-06 solo deriva y entrega | **Incorporado** |
| RSF-16 | Actas como evidencia paralela | Acta versionada en MOD-01; MOD-07 solo sella y exporta | **Incorporado**; RP-15 |
| RSF-17 | Evidencia sin control de archivos | Registro y autorización incorporados; control técnico pendiente | **Pendiente de diseño** (RP-21) |
| RSF-18 | Integridad de bitácora no verificable | CV-11 y RNF-16 exigen verificación y prueba en la exportación | **Incorporado**; mecanismo en RP-08 |
| RSF-19 | Sin MFA ni ciclo de vida de cuentas | CV-04 y DP-25; revocación inmediata al cambiar rol | **Incorporado**; recertificación en RP-22 |
| RSF-20 | Alertas con datos sensibles | CV-12: mensaje minimizado, enlace autenticado, registro | **Incorporado** |
| RSF-21 | Sin registro de incidentes ni de proveedores | No se crea alcance nuevo | **Pendiente de decisión** (RP-23) |
| RSF-22 | Afirmación inexacta sobre AUD-01 a AUD-13 | AF-01 **parcial**; DOCX citado; AUD-08 mapeado; mapeo completo en RP-26 | **Parcial** |
| RSF-23 | Plantillas sin versionado ni aprobación | CV-07: versión, segunda firma, trazabilidad de uso | **Incorporado** |

**Recuento:** incorporados 15 · parciales 2 · mitigados 2 · pendientes de diseño 1 · pendientes de decisión 2 · limitación declarada 1 · total 23.

### 16.1 Cobertura de la revisión de seguridad v0.2 (RSF2-01 a RSF2-04)

| ID | Sev. | Hallazgo | Tratamiento en v0.3 | Estado |
|---|---|---|---|---|
| RSF2-01 | Alta | Objetos aprobados editables sin cambio ni versión nueva | Máquina de estados (§9.6), CV-19 y restricciones en O-04, O-05, O-11, O-13, O-14, O-15, O-16 y O-18 | **Cerrado** |
| RSF2-02 | Alta | Una parte edita datos, obligaciones y representantes de la otra | Propiedad por parte (§9.7), CV-20 y restricciones en O-01, O-02 y O-03 | **Cerrado** |
| RSF2-03 | Alta | Bilateralidad y cierre sin usuarios/partes distintas; cierre unilateral sin regla | Prohibición de doble representación (§3.1), CV-16 y cierre condicionado a RP-19 | **Cerrado en bilateralidad**; cierre en RP-19 |
| RSF2-04 | Alta | Sin flujo de derechos del titular ni prueba de autorización | Limitación declarada (§9.8), riesgo R-08 y RP-20 | **Limitación declarada**; no apto para producción con derechos |

> Se añade el estado "Pendiente de decisión" porque tres hallazgos (RSF-08, RSF-11 y RSF-21) no pueden resolverse con diseño técnico: exigirían crear alcance nuevo, y este documento no lo crea.

---

## 17. Tratamiento de los hallazgos de auditoría (AF-01 a AF-08)

### 17.1 AF-01 · Auditoría no citada

| Campo | Contenido |
|---|---|
| Hallazgo | La v0.1 afirmaba que AUD-01 a AUD-13 no fueron localizados y que no existía informe independiente, cuando el DOCX de auditoría existe y los contiene. |
| Corrección | Se cita `resultados/informes/ContratoTech_Informe_Auditoria_v0.1.docx` (21.991 bytes; SHA-256 53D8…AB18) como fuente. Se distinguen tres artefactos: (i) auditoría de **requisitos** v0.2 (AUD-01 a AUD-13); (ii) auditoría de **esta propuesta** (`Auditoria_Organizacion_Funcional_ContratoTech_v1.0.md`, AF-01 a AF-08); (iii) revisión de **seguridad** (RSF-01 a RSF-23). Se declara que `auditoria_propuesta_funcional_v0.1.md` es un stub incompleto (390 bytes, 11 líneas) y **no** se usa como evidencia. |
| AUD-08 | Se reconoce como hallazgo de contradicciones actor–permiso y se mapea a §9 (permisos), DP-02, DP-03 y DP-04. |
| AUD-06 | Cuestiona la medibilidad de RNF-05, RNF-06 y RNF-11. Se reclasifican como **Condicionados** (RP-09) y RNF-11 como no evaluable en esta fase. |
| Límite | El binario no se releyó en esta elaboración; el contenido se toma de los dos informes independientes que lo leyeron. |
| Estado | **Parcial.** Se cita el DOCX y se mapea AUD-08; el mapeo AUD-01 a AUD-13 queda en RP-26 y AUD-06 se incorpora a RNF-05/06/11 como condicionado. Residual R-05. |

### 17.2 AF-02 · F-22 sin RF propio

Se desdobla en F-22.1, F-22.2 y F-22.3 con trazabilidad propia (§6.2). F-22.3 no tiene RF y se declara capacidad operativa derivada de RNF-13; su inclusión en el MVP queda condicionada al usuario (RP-17). **Cerrado documentalmente.**

### 17.3 AF-03 · Cobertura de RF-25

Se elimina toda afirmación de cobertura plena. El MVP cubre 3 de los 5 pendientes y añade uno no enumerado. La decisión de enmendar RF-25 o aceptar la cobertura parcial es del usuario (RP-18). **Cerrado documentalmente; riesgo R-01 abierto.**

### 17.4 AF-04 · Propiedad de hitos y actas

Hitos y actas pasan a MOD-01; MOD-06 y MOD-07 solo derivan, indexan, sellan y exportan. La lista de "no duplicar" se amplía (§7.1). **Cerrado con trazabilidad corregida:** CA-CTRL-18 (hitos y alertas) y CA-CTRL-21 (actas).

### 17.5 AF-05 · Permisos ampliados y autoaprobación

| Campo | Contenido |
|---|---|
| Corrección estructural | La matriz deja de ser módulo × rol y pasa a ser **objeto × rol, con alcance por contrato** (§9.2). Cada celda condicionada por DP queda resuelta. |
| Sobrepermisos retirados | Cliente sin C/E en entrega (O-07); Desarrollador sin A en aceptación (O-08); Administrador sin E en obligaciones (O-03); Cliente sin C/E en PI (O-14). |
| Control de autoaprobación | CV-01 con la tabla de §5.3: diez objetos con regla explícita de "quien registra no decide". |
| Verificación | Por cada objeto: intento de autoaprobación → denegado, registrado y sin cambio de estado. Prueba cruzada con dos clientes y dos desarrolladores para confirmar el aislamiento. |
| Estado | **Cerrado con control verificable.** O-04 y O-05 quedan sin "A"; la edición posterior se bloquea por CV-19. La aplicación técnica corresponde al diseño. |

### 17.6 AF-06 · Pagos sin soporte en el MVP

| Campo | Contenido |
|---|---|
| Corrección | F-11 entra al MVP con soporte mínimo. El pago nace `registrado`; sin soporte exigible pasa a `no soportado` y queda fuera del saldo conciliado. La conciliación es un acto separado, con usuario distinto cuando se exige. |
| Control verificable | CV-06: (a) tipo con soporte obligatorio y pago sin soporte → `no soportado`, excluido del saldo conciliado y visible en el panel; (b) tipo sin soporte obligatorio → conciliable con justificación; (c) mismo usuario registra y concilia cuando hay separación → denegado. |
| Residual | Tipos que exigen soporte (RP-02) y umbral de doble revisión (RP-10). |
| Estado | **Cerrado con control verificable.** |

### 17.7 AF-07 · Concentración de poder administrativo

| Campo | Contenido |
|---|---|
| Corrección | Dos funciones administrativas separadas (funcional y de seguridad), sin crear actores nuevos. |
| Controles verificables | CV-03 doble control en roles, parámetros críticos y restauración; CV-04 MFA privilegiado; CV-05 prohibición de autoasignación; CV-07 plantillas versionadas y aprobadas; CV-14 acceso de soporte temporal, justificado y registrado. |
| Verificación | (a) un solo administrador intenta cambiar un rol → bloqueado; (b) intenta restaurar un respaldo → bloqueado; (c) intenta asignarse un permiso → denegado; (d) accede en modo soporte → acceso visible y con vencimiento; (e) publica una plantilla sin segunda firma → bloqueado. |
| Residual | Con una sola persona administrativa el doble control no es operable: el sistema debe bloquear, no simular (R-04). |
| Estado | **Parcial:** se mantiene el doble control compensatorio; la separación de roles y permisos queda en RP-25 (APF2-03). |

### 17.8 AF-08 · Bitácora abierta a todos

| Campo | Contenido |
|---|---|
| Corrección | F-19 y O-19 restringen la bitácora a AC-01 y AC-04 autorizado, por contrato. Se corrige la regla de navegación 4. Se añade registro del acceso y **enmascaramiento de datos de terceros en O-19 y CU-22** (APF2-09). |
| Control verificable | CV-08 y CV-11: AC-02 y AC-03 no ven la bitácora; AC-04 solo del contrato autorizado; cada consulta queda registrada; una alteración se detecta. |
| Estado | **Cerrado con control verificable.** |

### 17.9 Cobertura de la auditoría v0.2 (APF2-01 a APF2-09)

| ID | Sev. | Hallazgo | Corrección en v0.3 | Estado |
|---|---|---|---|---|
| APF2-01 | Alta | Permisos "A" y firma sin RF, DP o RP que los autoricen | Se retira "A" de O-04, O-05, O-14, O-15, O-16 y O-17; DP-04, CU y CA alineados; la firma queda solo en aceptación, cambio y cierre | **Cerrado** |
| APF2-02 | Media | AF-01 parcial: AUD-01 a AUD-13 sin mapear; AUD-06 sin tratamiento | AUD-06 incorporado a RNF-05/06/11 como condicionado; mapeo completo en RP-26; AF-01 declarado parcial | **Parcial declarado** |
| APF2-03 | Media | AF-07 parcial: sin roles separados de seguridad y administración | AF-07 declarado parcial; separación de roles en RP-25 | **Parcial declarado** |
| APF2-04 | Media | Referencias CA-CTRL-06/07/08 inexistentes | CA-CTRL-17 (anotaciones), CA-CTRL-18 (hitos y alertas) y CA-CTRL-21 (actas); catálogo CV ampliado | **Cerrado** |
| APF2-05 | Media | Tamaño y SHA-256 del DOCX no verificables | §21 remite a `verificacion_propuesta_v0.3.md`; DOCX regenerado con tamaño y huella calculados | **Cerrado** |
| APF2-06 | Media | Criterios "Cerrado" que dependen de RP | CA y RNF reclasificados como "Condicionado" cuando dependen de RP | **Cerrado** |
| APF2-07 | Media | Cierre bilateral afirmado como norma con RP-19 pendiente | §9.3 y CU-26 formulan el cierre como condicional a RP-19 | **Cerrado** |
| APF2-08 | Baja | Faltan objetos para garantías, soporte y alertas; exportación sin permiso propio | O-28 garantía, O-29 soporte y O-30 alerta; O-27 separa exportación de reporte | **Cerrado** |
| APF2-09 | Baja | Enmascaramiento de terceros no regulado en la bitácora | Regla añadida en O-19 y CU-22 | **Cerrado** |

---

## 18. Hallazgos y riesgos abiertos

| ID | Descripción | Tipo | Efecto | Responsable |
|---|---|---|---|---|
| H-V2-01 | Doce RF no tienen regla de negocio asociada (RN-01 a RN-12 no los cubren) | Vacío documental | Comportamiento gobernado solo por CA y controles | Analista, próxima revisión |
| R-01 | El MVP no satisface RF-25 en su literalidad (3 de 5 pendientes) | Riesgo de alcance | Un RF de prioridad Alta queda parcialmente cubierto | Usuario (RP-18) |
| R-02 | La firma simple (DP-19) añade alcance no previsto en RF-12 y RF-14 | Riesgo de trazabilidad | Requisitos y decisión no coinciden hasta la enmienda | Usuario (RP-16) |
| R-03 | Sin AC-04, la revisión y la auditoría se concentran en AC-01 | Riesgo de control interno | Menor independencia de la revisión | Usuario (asignación de AC-04) |
| R-04 | El doble control administrativo no es operable con una sola persona | Riesgo operativo | Bloqueo de funciones críticas o control simulado | Usuario y operación |
| R-05 | El contenido de AUD-01 a AUD-13 no se releyó en esta elaboración | Limitación de evidencia | La cita depende de dos informes que sí lo leyeron | Analista, próxima revisión |
| R-06 | RNF-11 (mantenibilidad) no es evaluable sin arquitectura ni código | Limitación de fase | No se declara cumplido | Diseño técnico |
| R-07 | AF-01 (mapeo AUD) y AF-07 (separación de roles) quedan parciales | Riesgo de trazabilidad y control interno | La aprobación debe aceptar la parcialidad o esperar RP-25/RP-26 | Usuario y analista |
| R-08 | El MVP no habilita derechos del titular sobre datos personales | Riesgo de privacidad y cumplimiento | No se declara apto para tratamientos que exijan derechos hasta RP-20 | Usuario y revisión jurídica |

---

## 19. Decisiones del usuario incorporadas

| DP | Tema | Decisión aprobada | Sección | Estado en v0.3 |
|---|---|---|---|---|
| DP-01 | Aprueba cambios | (b) Cliente y Desarrollador | §5.3, §10.1 | Incorporada — cerrada |
| DP-02 | Administrador | (b) Edición de metadatos | §5.3, §9.4 | Incorporada — residual RP-03 |
| DP-03 | Revisor/Auditor | (b) Anotaciones | §5.3, O-20 | Incorporada — cerrada |
| DP-04 | Separación de funciones | (c) Reglas por módulo | §5.3, §9.3 | Incorporada — residual RP-25 (separación de roles) |
| DP-05 | Secciones obligatorias | (c) Configurable por tipo | §5.1 | Incorporada — residual RP-04 |
| DP-06 | Pago–factura | (c) Por tipo de contrato | §5.2 | Incorporada — residual RP-02 |
| DP-07 | Plazo y silencio | (c) Configurable; el silencio no produce efecto | §5.5 | Incorporada — residual RP-01 |
| DP-08 | Plazo de obligaciones | (c) Por tipo | §5.5 | Incorporada — residual RP-04 |
| DP-09 | Liquidación | (b) Detallada | §5.5 | Incorporada — cerrada |
| DP-10 | Acciones críticas | (b) Toda escritura | §5.6 | Incorporada — residual RP-09 |
| DP-11 | Retención | (b) Plazo legal aplicable | §5.6 | Incorporada — residual RP-06 |
| DP-12 | Volumen | (c) Piloto inicial | §5.7 | Incorporada — residual RP-09 |
| DP-13 | Disponibilidad | (b) 99 % | §5.7 | Incorporada — residual RP-11 |
| DP-14 | RPO/RTO | (a) 24 h / 8 h | §5.7 | Incorporada — cerrada |
| DP-15 | Navegadores | (a) Dos últimas versiones | §5.7 | Incorporada — residual RP-12 |
| DP-16 | Localización | (b) Español con moneda configurable | §5.7 | Incorporada — residual RP-12 |
| DP-17 | Accesibilidad | (a) WCAG 2.1 AA | §5.7 | Incorporada — cerrada |
| DP-18 | Usabilidad | (a) Cinco participantes / 15 min | §5.7 | Incorporada — residual RP-12 |
| DP-19 | Firma | (b) Firma electrónica simple | §5.1 | Incorporada — residual RP-16 |
| DP-20 | Cliente público | (a) Solo privado | §5.1 | Incorporada — cerrada |
| DP-21 | Pagos | (b) Registrar y conciliar | §5.2 | Incorporada — residual RP-10 |
| DP-22 | Revisor/Auditor obligatorio | (b) Opcional | §5.4 | Incorporada — riesgo R-03 |
| DP-23 | Rol de ContratoTech | (c) Ambos según el caso | §5.6 | Incorporada — residual RP-07 |
| DP-24 | Exportación | (b) PDF y CSV | §5.8 | Incorporada — residual RP-13 |
| DP-25 | Sesión/TLS | (b) Estrictos | §5.8 | Incorporada — residual RP-05 |
| DP-26 | Alertas | (c) Configurable por evento | §5.8 | Incorporada — residual RP-14 |

**Total: 26 de 26 incorporadas.** Cerradas sin residual: 7 (DP-01, DP-03, DP-04, DP-09, DP-14, DP-17, DP-20). Con residual declarado: 19. Ninguna se declara aprobada por este documento; la aprobación consta únicamente en el registro de decisiones.

---

## 20. Lo que no autoriza este documento

1. **No aprueba** requisitos, funcionalidades, módulos, reglas, permisos, controles, casos de uso ni MVP.
2. **No crea** registro de aprobación ni sustituye el que deba emitir el usuario.
3. **No decide** ninguna de las reglas pendientes RP-01 a RP-26.
4. **No autoriza** arquitectura, tecnologías, diseño técnico, modelo de datos, API, interfaz ni desarrollo.
5. **No certifica** seguridad, accesibilidad ni cumplimiento normativo. Los controles son funcionales y verificables en pruebas; ninguno está implementado.
6. **No emite** juicio jurídico. Las referencias a la Ley 1581 de 2012, la Ley 527 de 1999 y la Ley 80 de 1993 son de contraste funcional.
7. **No modifica** la v0.1 ni ningún otro documento del proyecto.
8. **No cierra** los riesgos R-01 a R-08 ni el vacío H-V2-01.

---

## 21. Verificación de este documento

| Comprobación | Método | Resultado |
|---|---|---|
| DP incorporadas | Conteo de bloques DP-01 a DP-26 en §5 y §19 | 26 de 26, sin duplicados |
| AF tratados | Conteo AF-01 a AF-08 en §17 | 8 de 8; AF-01 y AF-07 declarados parciales |
| RSF clasificados | Conteo RSF-01 a RSF-23 en §16 | 23 de 23 |
| RF con trazabilidad | Conteo de filas en §12.2 | 27 de 27 |
| CU derivados | Conteo CU-01 a CU-27 en §11.1 | 27 de 27, uno por RF |
| RN alineadas | Conteo RN-01 a RN-12 en §10.1 | 12 de 12 |
| Objetos de permiso | Conteo O-01 a O-30 en §9.2 | 30 de 30 |
| Controles | Conteo CV-01 a CV-21 en §9.5 | 21 de 21 |
| Reglas pendientes | Conteo RP-01 a RP-26 en §15 | 26, ninguna respondida por el analista |
| Coherencia de prioridades | P0 17 + P1 4 + P2 1 = 22 F | Coincide |
| Modificación de fuentes | Comparación con la v0.1 | Sin cambios |
| Generación del `.docx` | ZIP íntegro, XML válido y cobertura de texto frente al `.md` | Verificado; tamaño y SHA-256 en `verificacion_propuesta_v0.3.md` |

**Límite de esta verificación.** Es una verificación de consistencia documental, no una auditoría. El documento no ha sido auditado ni revisado por seguridad en su versión 0.3.

---

## 22. Control de aprobación

| Campo | Valor |
|---|---|
| Documento | Propuesta funcional v0.3 |
| Versión | 0.3 |
| Alcance aprobado | — (ninguno) |
| Aprobador | Usuario |
| Fecha de aprobación | — |
| Confirmación expresa | — |
| Registro de aprobación | **No existe. Este documento no lo crea.** |
| Estado | **Propuesta de trabajo. NO aprobada.** |

**Fin del documento. Versión 0.3 — propuesta de trabajo, pendiente de aprobación. No aprobada. No autoriza arquitectura ni desarrollo.**

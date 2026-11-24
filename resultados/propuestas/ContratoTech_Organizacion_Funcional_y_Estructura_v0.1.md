# ContratoTech — Organización funcional, módulos, navegación y MVP

## Documento de trabajo para validación del usuario — v0.1

| Campo | Valor |
|---|---|
| Proyecto | ContratoTech — Gestión de contratos de desarrollo de software |
| Documento | Organización funcional: funcionalidades, módulos, estructura de aplicación, navegación y MVP |
| Versión | 0.1 |
| Fecha | 19 de noviembre de 2026 |
| Autor | Agente Analista |
| Estado | **Propuesta de trabajo. Pendiente de aprobación. No aprobada.** |
| Alcance | Organización funcional. No selecciona tecnologías, no diseña arquitectura, no autoriza desarrollo. |
| Ruta | `resultados/propuestas/ContratoTech_Organizacion_Funcional_y_Estructura_v0.1.md` |
| Registro de aprobación | No existe. Ver control de aprobación al final. |

> **Advertencia.** Este documento reorganiza información ya existente en la v0.2 revisada. **No crea requisitos funcionales nuevos, no responde decisiones pendientes y no cambia prioridades aprobadas porque no hay ninguna aprobada.** RF, RNF, RN, módulos, funcionalidades, prioridades P0/P1/P2 y MVP son **propuestas**. `AC-01` a `AC-03` provienen de la descripción inicial según la v0.2; `AC-04` es propuesto (DP-22). `AS-01` a `AS-11` son supuestos. `DP-01` a `DP-26` están abiertas. Los hallazgos `AUD-01` a `AUD-13` se registran como restricciones abiertas **sin contenido inventado** (ver §12). No se modificó ningún archivo fuente.

## Control de versiones

| Versión | Fecha | Autor | Descripción | Estado |
|---|---|---|---|---|
| 0.1 | 19/11/2026 | Agente Analista | Organización funcional F-01 a F-22, MOD-01 a MOD-09, estructura y navegación, MVP, roles, seguridad funcional, auditoría, DP y recomendación. | Propuesta, no aprobada. |

**Fuentes utilizadas:** `AGENTS.md`; `configuracion/estandares_calidad_seguridad.md`; `resultados/informes/ContratoTech_investigacion_gestion_contratos_v0.2.md`; `resultados/analisis/informe_revision_requisitos_v0.2.md`; `resultados/analisis/patrones_funcionales_gestion_contratos_v0.1.md`. Ninguna fue modificada.

**Convenciones.** **[PROP]** propuesta del analista; **[SUP]** supuesto; **[PEND]** pendiente de decisión o verificación; **Condicionado** = criterio no cerrable hasta resolver la DP indicada. `P0` = MVP propuesto; `P1` = segunda iteración; `P2` = futuro.

---

## 1. Resumen ejecutivo

ContratoTech se organiza como un **expediente contractual único** que concentra contrato, versiones, partes, obligaciones, alcance, entregables, cambios, pagos, propiedad intelectual, datos personales y evidencia. El expediente es la fuente de verdad; las bandejas de pendientes, búsqueda y reportes son **vistas de trabajo**, no depósitos de datos nuevos **[PROP]**.

Se proponen **9 módulos** (MOD-01 a MOD-09) y **22 funcionalidades** (F-01 a F-22) que cubren los **27 RF** de la v0.2 sin crear requisitos nuevos. F-22 (administración, plantillas y parámetros) no mapea a un RF propio porque es soporte de RF-01, RF-02, RF-03 y de DP-05; se documenta como necesidad existente, no como requisito inventado.

El MVP propuesto contiene **16 funcionalidades P0**: acceso y roles, expediente y versiones, alcance y aceptación, cambios, pagos registrados, propiedad intelectual, datos personales, obligaciones y cierre, panel y búsqueda, evidencia y administración. Quedan para la segunda iteración facturas, cronograma y alertas, reportes, garantías y actas (5 funcionalidades P1), y para el futuro la exportación completa del expediente (1 P2).

El ajuste analítico más importante es de **alcance del panel en el MVP**: RF-25 enumera cinco tipos de pendientes, pero tres de ellos dependen de datos que llegan con F-11, F-16 y F-18 (P1). El panel del MVP debe limitarse a los pendientes respaldados por datos P0 (ver AJ-01 en §8), sin cambiar prioridades ni requisitos.

**Ninguna afirmación de este documento constituye aprobación.** Las 26 decisiones pendientes siguen abiertas y los 20 hallazgos documentados de la v0.2 siguen sin corregirse aquí.

---

## 2. Problemas y necesidades

Los ocho problemas provienen de la Tabla 4.1 de la v0.2. Se formularon como **riesgos de práctica**, no como hechos medidos: no hay entrevistas ni documentos de proceso (AS-09). Por eso su estado es **propuesto y no validado**.

| ID | Problema | Manifestación | Necesidades | Funcionalidades | Estado |
|---|---|---|---|---|---|
| P-01 | Información dispersa | Contrato, cambios y pagos en fuentes distintas. | NF-01 | F-03, F-04, F-15, F-20 | Propuesto, no validado. |
| P-04 | Cambios sin control | Solicitudes por mensajería sin cotización. | NF-04 | F-08, F-09 | Propuesto, no validado. |
| P-05 | Entregas sin criterios | Rechazo basado en percepciones. | NF-05 | F-05, F-06, F-07 | Propuesto, no validado. |
| P-06 | Pagos sin soporte | Anticipos sin recibo, factura o acta. | NF-06 | F-10, F-11 | Propuesto, no validado. |
| P-08 | Garantías vencidas | Soporte sin contrato ni control de vigencia. | NF-07 | F-18 | Propuesto, no validado. |
| P-09 | Datos sin control | Finalidades y autorizaciones no registradas. | NF-02, NS-02 | F-13 | Propuesto, no validado. |
| P-10 | Evidencia débil | Aprobaciones en chats eliminados. | NF-09 | F-19, F-04 | Propuesto, no validado. |
| P-11 | Falta de visibilidad | Nadie sabe cuántos contratos están activos o vencidos. | NF-11, NF-13 | F-15, F-16, F-17 | Propuesto, no validado. |

**Nota de trazabilidad.** Los códigos P-xx son discontinuos (no existen P-02, P-03 ni P-07). Se conservan para no romper referencias; no se renumeran.

### 2.1 Necesidades agrupadas

| Clase | Cantidad | IDs | Función en esta propuesta | Estado |
|---|---|---|---|---|
| Funcionales | 14 | NF-01 a NF-14 | Origen de las funcionalidades F. | Propuestas (capacidades, no requisitos aprobados). |
| No funcionales | 9 | NNF-01 a NNF-09 | Atributos de calidad transversales; se tratan en §11. | Propuestas; varios umbrales pendientes (DP-12 a DP-18). |
| De información | 7 | NI-01 a NI-07 | Definen qué datos comparte cada módulo. | Propuestas. |
| De seguridad | 6 | NS-01 a NS-06 | Controles transversales (§11). | Propuestas; dependen de DP-23, DP-25. |

Cada necesidad conserva al menos un requisito asociado en la v0.2 (Anexo B). Esta propuesta no añade ni elimina necesidades.

---

## 3. Catálogo de funcionalidades F-01 a F-22

### 3.1 Catálogo

| ID | Nombre | Descripción | Problema / necesidad | Módulo | Usuarios | Prioridad | Depende de | Estado | RF |
|---|---|---|---|---|---|---|---|---|---|
| F-01 | Autenticación y sesión | Acceso con credenciales y sesión controlada. | P-10 / NF-12, NS-06 | MOD-08 | Todos | P0 | — | Condicionado DP-25 | RF-01 |
| F-02 | Roles y permisos | Permisos por rol y contrato, verificados en servidor. | P-09 / NF-12, NS-01 | MOD-08 | AC-01 | P0 | F-01 | Condicionado DP-02/03/04 | RF-02 |
| F-03 | Creación y configuración del contrato | Alta guiada desde plantilla; partes y representantes. | P-01 / NF-02, NI-01, NI-02 | MOD-01 | AC-02, AC-03 | P0 | F-01, F-02, F-22 | Condicionado DP-05 | RF-03, RF-04 |
| F-04 | Versionado e historial | Versión vigente única; anteriores consultables e inmutables. | P-01, P-10 / NF-01, NF-09 | MOD-01 | AC-02, AC-03 | P0 | F-03 | Propuesta | RF-05 |
| F-05 | Alcance, entregables y criterios | Estructura de alcance, exclusiones, supuestos y criterios verificables. | P-05 / NF-03 | MOD-02 | AC-02, AC-03 | P0 | F-03, F-04 | Propuesta | RF-06, RF-07 |
| F-06 | Registro de entregas | Entrega vinculada a entregable, versión y evidencia. | P-05 / NF-05, NF-09 | MOD-02 | AC-03 | P0 | F-05 | Propuesta | RF-13 |
| F-07 | Aceptación y rechazo | Decisión con observaciones, plazo y estado. | P-05 / NF-05, NF-09 | MOD-02 | AC-02 | P0 | F-06, F-05 | Condicionado DP-07 | RF-14 |
| F-08 | Solicitud de cambios | Solicitud justificada y tipificada, sin alterar la versión vigente. | P-04 / NF-04 | MOD-03 | AC-02, AC-03 | P0 | F-04 | Propuesta | RF-11 |
| F-09 | Evaluación y aprobación de cambios | Impacto, decisión facultada, nueva versión o rechazo motivado. | P-04 / NF-04, NF-09 | MOD-03 | AC-02, AC-03 | P0 | F-08, F-04 | Condicionado DP-01/04 | RF-12 |
| F-10 | Precio, anticipos, pagos y saldos | Registro financiero y cálculo de saldo con advertencia de exceso. | P-06 / NF-06, NI-03 | MOD-04 | AC-02 | P0 | F-03 | Propuesta | RF-09 |
| F-11 | Facturas y soportes | Factura asociada a pago; visibilidad de faltantes. | P-06 / NF-06, NI-03 | MOD-04 | AC-02 | P1 | F-10 | Condicionado DP-06 | RF-10 |
| F-12 | PI y licencias | Titularidad y componentes de terceros con licencia o declaración de ausencia. | P-01 / NF-08, NI-04 | MOD-05 | AC-02, AC-03 | P0 | F-03 | Propuesta | RF-17 |
| F-13 | Datos personales y privacidad | Finalidad, base, categorías, rol, retención y responsable. | P-09 / NF-02, NI-05, NS-02 | MOD-05 | AC-02 | P0 | F-03 | Condicionado DP-23 | RF-18 |
| F-14 | Obligaciones y cierre | Obligaciones con responsable y plazo; cierre con causal y liquidación. | P-08, P-11 / NF-14, NI-01 | MOD-01 | AC-02, AC-03 | P0 | F-03, F-04, F-05 | Condicionado DP-08/09 | RF-26, RF-27 |
| F-15 | Panel y búsqueda | Estado, pendientes y búsqueda por ID, parte, estado y fecha. | P-11 / NF-11, NF-13 | MOD-06 | Todos | P0 | F-01, F-02, F-03 | Propuesta (alcance AJ-01) | RF-21, RF-25 |
| F-16 | Cronograma y alertas | Hitos con responsable; alertas con anticipación y canal. | P-11 / NF-03, NF-06, NF-10 | MOD-06 | AC-01, AC-02, AC-03 | P1 | F-14, F-10 | Condicionado DP-26 | RF-08, RF-19 |
| F-17 | Reportes | Reportes filtrados y exportables. | P-11 / NF-11, NI-07 | MOD-06 | Todos (R) | P1 | F-15 | Condicionado DP-24 | RF-20 |
| F-18 | Garantías y soporte | Cobertura, vencimiento y solicitudes con nivel de servicio. | P-08 / NF-07, NF-10 | MOD-09 | AC-02, AC-03 | P1 | F-03, F-16 | Condicionado DP-26 | RF-15, RF-16 |
| F-19 | Evidencia y auditoría | Bitácora no editable, sello de tiempo e integridad. | P-10 / NF-09, NS-03, NS-04 | MOD-07 | Todos (R) | P0 | F-01, F-02 | Condicionado DP-10/11 | RF-22 |
| F-20 | Exportación del expediente | Paquete con documentos, metadatos e índice autónomo. | P-01, P-10 / NF-01, NF-09 | MOD-07 | AC-04 | P2 | F-19, F-12, F-14 | Condicionado DP-24 | RF-23 |
| F-21 | Actas | Acta con fecha, participantes y decisiones, ligada a versión. | P-10 / NF-01, NF-09 | MOD-07 | AC-02, AC-03 | P1 | F-03, F-04 | Propuesta | RF-24 |
| F-22 | Administración, plantillas y parámetros | Usuarios, roles, plantillas, parámetros y respaldos. | P-01 / NF-12, NS-01, NS-05 | MOD-08 | AC-01 | P0 | F-01, F-02 | Condicionado DP-05 | Soporte de RF-01/02/03 |

**Sobre F-22.** No tiene RF propio. Se incluye porque RF-01, RF-02 y RF-03 presuponen administración de usuarios, roles y plantillas, y porque DP-05 exige definir secciones obligatorias. No se crea requisito nuevo: es una **necesidad existente** derivada de NF-12, NS-01 y NS-05.

### 3.2 Justificación de prioridades

| Prioridad | Criterio aplicado | Funcionalidades |
|---|---|---|
| P0 | Sostiene el registro confiable, la decisión contractual y la prueba. Sin ella el expediente no existe o no es creíble. | F-01 a F-10, F-12, F-13, F-14, F-15, F-19, F-22 (16). |
| P1 | Aumenta eficiencia y visibilidad, pero depende de datos P0 y su ausencia no invalida la evidencia mínima. | F-11, F-16, F-17, F-18, F-21 (5). |
| P2 | Valor de continuidad y portabilidad; no bloquea la operación diaria. | F-20 (1). |

La correspondencia P0/P1/P2 coincide con la tabla de iteraciones de la v0.2 (Alta/Media/Baja): se verificó funcionalidad por funcionalidad y no se detectó divergencia. Las prioridades siguen siendo **propuestas**, no compromisos.

### 3.3 Trazabilidad funcionalidad → RF

| F | RF | F | RF | F | RF |
|---|---|---|---|---|---|
| F-01 | RF-01 | F-09 | RF-12 | F-17 | RF-20 |
| F-02 | RF-02 | F-10 | RF-09 | F-18 | RF-15, RF-16 |
| F-03 | RF-03, RF-04 | F-11 | RF-10 | F-19 | RF-22 |
| F-04 | RF-05 | F-12 | RF-17 | F-20 | RF-23 |
| F-05 | RF-06, RF-07 | F-13 | RF-18 | F-21 | RF-24 |
| F-06 | RF-13 | F-14 | RF-26, RF-27 | F-22 | — (soporte de RF-01/02/03) |
| F-07 | RF-14 | F-15 | RF-21, RF-25 | — | — |
| F-08 | RF-11 | F-16 | RF-08, RF-19 | — | — |

### 3.4 Trazabilidad RF → funcionalidad (cobertura de los 27 RF)

| RF | F | RF | F | RF | F |
|---|---|---|---|---|---|
| RF-01 | F-01 | RF-10 | F-11 | RF-19 | F-16 |
| RF-02 | F-02 | RF-11 | F-08 | RF-20 | F-17 |
| RF-03 | F-03 | RF-12 | F-09 | RF-21 | F-15 |
| RF-04 | F-03 | RF-13 | F-06 | RF-22 | F-19 |
| RF-05 | F-04 | RF-14 | F-07 | RF-23 | F-20 |
| RF-06 | F-05 | RF-15 | F-18 | RF-24 | F-21 |
| RF-07 | F-05 | RF-16 | F-18 | RF-25 | F-15 |
| RF-08 | F-16 | RF-17 | F-12 | RF-26 | F-14 |
| RF-09 | F-10 | RF-18 | F-13 | RF-27 | F-14 |

**Verificación:** 27 RF cubiertos exactamente una vez por al menos una funcionalidad. No hay RF huérfano ni funcionalidad sin origen (F-22 se justifica en §3.1). Las RNF no se mapean a F porque son transversales; se tratan en §11.

---

## 4. Módulos propuestos MOD-01 a MOD-09

| ID | Módulo | Objetivo y responsabilidad | Funcionalidades | Usuarios | Información | Dependencias | MVP | Futuro | Riesgos | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| MOD-01 | Expediente contractual | Ser la fuente de verdad: contrato, versiones, partes, obligaciones y cierre. | F-03, F-04, F-14 | AC-02, AC-03 | NI-01, NI-02 | F-01, F-02 | Sí | Gestión de anexos vinculados | Duplicar obligaciones con entregas; cierre prematuro. | DP-05, DP-08, DP-09 |
| MOD-02 | Alcance, entregas y aceptación | Definir qué se entrega, cómo se verifica y qué se decide. | F-05, F-06, F-07 | AC-02, AC-03 | NI-01 | MOD-01 | Sí | Flujo de revisión por rondas | Criterios subjetivos; aceptación sin plazo. | DP-07 |
| MOD-03 | Cambios | Registrar impacto y decisión, y producir nueva versión. | F-08, F-09 | AC-02, AC-03 | NI-01, NI-06 | MOD-01 | Sí | Límites por monto o tipo | Cambio ejecutado sin decisión; autoaprobación. | DP-01, DP-04 |
| MOD-04 | Gestión económica | Registrar precio, anticipos, pagos, saldos, facturas y soportes. | F-10, F-11 | AC-02 | NI-03 | MOD-01 | Parcial (F-10) | Conciliación detallada | Confundir registro con procesamiento de pagos. | DP-06, DP-21 |
| MOD-05 | Cumplimiento y derechos | Registrar PI/licencias y tratamiento de datos personales. | F-12, F-13 | AC-02, AC-03 (PI) | NI-04, NI-05 | MOD-01 | Sí | Acuerdos de datos como anexo | Prometer cumplimiento normativo; datos sensibles. | DP-23, DP-11 |
| MOD-06 | Seguimiento, alertas y reportes | Dar visibilidad sin crear datos propios. | F-15, F-16, F-17 | Todos | NI-07 | MOD-01 a MOD-05 | Parcial (F-15) | Indicadores y tableros | Bandejas que duplican datos; fatiga de alertas. | DP-26, DP-24 |
| MOD-07 | Evidencia y auditoría | Conservar bitácora, integridad, actas y exportación. | F-19, F-20, F-21 | Todos (R) | NI-06 | MOD-01 a MOD-05 | Parcial (F-19) | Exportación certificable | Bitácora editable; exportación con datos de terceros. | DP-10, DP-11, DP-24 |
| MOD-08 | Administración y seguridad | Gestionar acceso, roles, plantillas, parámetros y respaldos. | F-01, F-02, F-22 | AC-01 | NI-05, NI-06 | — | Sí | Políticas de seguridad configurables | Permisos solo en interfaz; administrador con exceso de poder. | DP-02, DP-03, DP-04, DP-25 |
| MOD-09 | Garantías y soporte | Controlar cobertura, vencimiento y niveles de servicio. | F-18 | AC-02, AC-03 | NI-01, NI-06 | MOD-01, MOD-06 | No | Portal de soporte | Confundir garantía con obligación o mantenimiento. | DP-26 |

### 4.1 Mapeo con los módulos M-01 a M-12 de la v0.2

| v0.2 | Propuesta | Motivo del ajuste |
|---|---|---|
| M-01 Contratos y versiones | MOD-01 | Se conserva. |
| M-02 Partes y obligaciones | MOD-01 | Se integra: partes, obligaciones y versiones comparten contrato y versión; separarlos obligaba a duplicar contexto. |
| M-03 Alcance y aceptación | MOD-02 | Se conserva y se añaden entregas y decisiones. |
| M-04 Cambios | MOD-03 | Se conserva. |
| M-05 Pagos y facturación | MOD-04 | Se conserva como "gestión económica". |
| M-06 Garantías y soporte | MOD-09 | Se conserva, fuera del MVP. |
| M-07 PI y licencias | MOD-05 | Se agrupa con datos personales por ser ambos cumplimiento y derechos. |
| M-08 Datos personales | MOD-05 | Se agrupa con PI. |
| M-09 Evidencia y auditoría | MOD-07 | Se conserva como transversal. |
| M-10 Alertas | MOD-06 | Se integra como capacidad transversal; un módulo propio duplicaba datos. |
| M-11 Reportes y tablero | MOD-06 | Se integra con seguimiento y búsqueda. |
| M-12 Administración y seguridad | MOD-08 | Se conserva. |

**Resultado:** 12 → 9 módulos, sin pérdida de cobertura. Se aplicó la recomendación del insumo de patrones (§3, "agrupar por dominio; lo transversal como capacidad compartida"). **No se modificó la v0.2**; el mapeo es de esta propuesta.

---

## 5. Estructura de la aplicación

Árbol funcional (no es arquitectura técnica ni mapa de rutas). Cada nodo indica su vista principal.

```text
ContratoTech
├── Inicio / Panel ................................ [Detalle] pendientes y contratos recientes
│   ├── Mis pendientes ............................ [Listado] filtrado por rol y usuario
│   ├── Contratos recientes ....................... [Listado]
│   └── Avisos .................................... [Listado] (solo lectura; P1)
├── Contratos ..................................... [Listado] filtros: ID, parte, estado, fecha
│   ├── Nuevo contrato ............................ [Creación] asistido desde plantilla
│   └── Contrato .................................. [Detalle] cabecera con estado y versión vigente
│       ├── Resumen y partes ...................... [Detalle / Edición]
│       ├── Versiones e historial ................. [Listado / Detalle] inmutable
│       ├── Alcance y entregables ................. [Listado / Creación / Edición]
│       │   └── Criterios de aceptación ........... [Listado / Edición]
│       ├── Entregas y aceptación ................. [Listado / Creación / Detalle]
│       ├── Cambios ............................... [Listado / Creación / Detalle]
│       │   └── Evaluación de impacto ............. [Detalle / Edición]
│       ├── Obligaciones .......................... [Listado / Creación / Edición]
│       ├── Pagos y saldos ........................ [Listado / Creación / Detalle]
│       │   └── Facturas y soportes ............... [Listado / Creación] (P1)
│       ├── Cumplimiento
│       │   ├── PI y licencias .................... [Detalle / Edición]
│       │   └── Datos personales .................. [Detalle / Edición]
│       ├── Evidencia y auditoría ................. [Listado / Detalle]
│       ├── Actas ................................. [Listado / Creación] (P1)
│       ├── Garantías y soporte ................... [Listado / Detalle] (P1)
│       └── Cierre ................................ [Detalle / Edición]
├── Bandejas transversales
│   ├── Cambios pendientes ........................ [Listado] abre el contrato
│   ├── Entregas por aceptar ...................... [Listado] abre el contrato
│   └── Pagos sin soporte ......................... [Listado] (P1)
├── Seguimiento y reportes ........................ [Listado] (P1)
│   ├── Cronograma e hitos ........................ [Listado]
│   └── Reportes .................................. [Listado / Detalle]
├── Administración ................................ [Listado] solo AC-01
│   ├── Usuarios .................................. [Listado / Creación / Edición]
│   ├── Roles y permisos .......................... [Listado / Edición]
│   └── Bitácora de auditoría ..................... [Listado / Detalle]
├── Configuración ................................. [Detalle / Edición] solo AC-01
│   ├── Plantillas de contrato .................... [Listado / Creación / Edición]
│   ├── Parámetros ................................ [Detalle / Edición]
│   └── Respaldos ................................. [Listado / Detalle]
└── Ayuda ......................................... [Detalle] guías por tarea
```

**Regla de estructura.** Cada dato vive en un solo lugar: el expediente. Los listados del panel y de las bandejas muestran enlaces al contrato y su sección; no almacenan copias ni estados propios.

---

## 6. Navegación

**Modelo híbrido [PROP].** El contrato es la fuente de verdad; la bandeja es la puerta de entrada al trabajo diario. Toda tarea abre el expediente en la sección y versión correspondientes, de modo que el usuario siempre sabe en qué contrato y versión está decidiendo.

| Actor | Punto de entrada | Recorrido típico | Qué no debe poder hacer |
|---|---|---|---|
| AC-01 Administrador | Administración o panel | Usuarios → roles → plantillas → parámetros → consulta de contratos para soporte | Aprobar contenido contractual; editar contratos (condicionado a DP-02). |
| AC-02 Cliente | Panel "Mis pendientes" | Contrato → alcance aceptado → entrega recibida → aceptar o rechazar → pago → cambio solicitado | Ver contratos ajenos; modificar versiones cerradas. |
| AC-03 Desarrollador | Panel "Mis pendientes" | Contrato asignado → entregable → registrar entrega con evidencia → solicitar cambio → obligaciones propias | Aprobar sus propios cambios; alterar criterios ya aceptados. |
| AC-04 Revisor/Auditor | Búsqueda y panel | Buscar contrato → revisar versiones, cambios, entregas y bitácora → exportar | Crear, editar o aprobar (RN-12; condicionado a DP-03). |

**Reglas de navegación [PROP]:**
1. Toda acción sobre un contrato se ejecuta dentro del expediente y queda asociada a la versión vigente.
2. Las bandejas agrupan pendientes por tipo y son filtrables; no crean datos ni flujos paralelos.
3. La búsqueda es transversal y respeta permisos por rol y contrato (RF-21).
4. El historial y la bitácora son de solo lectura para todos los roles.
5. Las aprobaciones no tienen módulo propio: son una acción sobre el objeto que se decide (entrega, cambio, cierre), lo que evita duplicar estados.

---

## 7. Relación entre módulos

```mermaid
flowchart TD
    MOD01["MOD-01 Expediente contractual<br/>contrato, versiones, partes, obligaciones, cierre"]
    MOD02["MOD-02 Alcance, entregas<br/>y aceptación"]
    MOD03["MOD-03 Cambios"]
    MOD04["MOD-04 Gestión económica"]
    MOD05["MOD-05 Cumplimiento<br/>PI y datos personales"]
    MOD06["MOD-06 Seguimiento,<br/>alertas y reportes"]
    MOD07["MOD-07 Evidencia<br/>y auditoría"]
    MOD08["MOD-08 Administración<br/>y seguridad"]
    MOD09["MOD-09 Garantías<br/>y soporte (futuro)"]

    MOD08 -->|"identidad, roles, plantillas"| MOD01
    MOD01 -->|"alcance y criterios"| MOD02
    MOD01 -->|"solicitudes de cambio"| MOD03
    MOD01 -->|"condiciones de pago"| MOD04
    MOD01 -->|"titularidad y tratamiento"| MOD05
    MOD02 -->|"fechas y decisiones"| MOD06
    MOD03 -->|"nueva versión"| MOD01
    MOD02 -->|"entrega y decisión"| MOD04
    MOD02 -->|"hechos registrados"| MOD07
    MOD03 -->|"hechos registrados"| MOD07
    MOD04 -->|"hechos registrados"| MOD07
    MOD05 -->|"hechos registrados"| MOD07
    MOD06 -->|"solo lectura"| MOD01
    MOD06 -->|"vencimientos"| MOD09
    MOD07 -->|"exportación"| MOD06
```

**Lectura del diagrama.** MOD-01 es el nodo central: todo lo demás se refiere a un contrato y a una versión. MOD-02 y MOD-03 modifican el estado contractual y producen nueva versión. MOD-04 y MOD-05 son registros especializados con datos y ciclos propios. MOD-06 y MOD-07 son transversales: leen y consolidan, no son dueños de los datos contractuales. MOD-08 gobierna el acceso de todos. MOD-09 queda en el borde porque depende de datos estabilizados y no pertenece al MVP.

**Qué no se debe duplicar:** versiones (solo MOD-01), criterios de aceptación (solo MOD-02), estado de una solicitud de cambio (solo MOD-03), saldos (solo MOD-04), declaraciones de PI y tratamiento de datos (solo MOD-05), registros de bitácora (solo MOD-07), usuarios y roles (solo MOD-08).

---

## 8. MVP

| Categoría | Contenido | Justificación por valor |
|---|---|---|
| Módulos con presencia en MVP | MOD-01, MOD-02, MOD-03, MOD-04 (parcial), MOD-05, MOD-06 (parcial), MOD-07 (parcial), MOD-08 | Cubren registro, decisión, prueba y acceso: el valor central es poder demostrar qué se acordó, qué cambió y qué se aceptó. |
| Funcionalidades P0 (16) | F-01, F-02, F-03, F-04, F-05, F-06, F-07, F-08, F-09, F-10, F-12, F-13, F-14, F-15, F-19, F-22 | Sin ellas el expediente no existe, no es confiable o no es consultable. |
| P1 que espera (5) | F-11 facturas, F-16 cronograma y alertas, F-17 reportes, F-18 garantías, F-21 actas | Añaden eficiencia y visibilidad, pero dependen de datos P0 y su ausencia no invalida la evidencia mínima. |
| P2 / futuro (1) | F-20 exportación completa | Portabilidad y continuidad; depende de formatos (DP-24) y de datos ya completos. |
| Excluido del MVP | Procesamiento de pagos; firma electrónica o digital certificada; inteligencia artificial; integraciones ERP/CRM; contratación pública; multiidioma y multipaís | Requieren decisiones, integraciones y obligaciones adicionales no resueltas (DP-19, DP-20, DP-21). |

### 8.1 Ajustes razonados respecto de la estructura base

| ID | Ajuste | Motivo |
|---|---|---|
| AJ-01 | El panel del MVP (F-15) muestra solo pendientes respaldados por datos P0: cambios pendientes, entregas por aceptar, contratos con obligaciones vencidas y contratos por vencer. Los pendientes "pagos sin soporte", "hitos vencidos" y "garantías por vencer" se habilitan con F-11, F-16 y F-18 (P1). | RF-25 enumera cinco pendientes, pero tres dependen de módulos P1. Mostrarlos en el MVP produciría listas vacías o datos manuales no auditados. **No se cambia la prioridad de ninguna funcionalidad ni el texto de RF-25**; se acota el alcance del panel en el MVP. |
| AJ-02 | MOD-01 absorbe M-02 (partes y obligaciones). | Partes y obligaciones solo tienen sentido sobre un contrato y una versión; separarlas obliga a duplicar contexto y permisos. |
| AJ-03 | Alertas (M-10) y reportes (M-11) se integran en MOD-06 como capacidades transversales, sin módulo propio. | Un módulo de alertas o de reportes duplicaría datos contractuales y generaría dos fuentes de verdad. Coincide con el insumo de patrones. |
| AJ-04 | F-06 (entrega) y F-07 (aceptación) se mantienen separadas. | Las ejecuta actores distintos y las rigen reglas distintas (RN-05 y RN-06); unirlas facilitaría registrar entrega y aceptación en un mismo acto. |
| AJ-05 | MOD-09 no forma parte del MVP aunque su prioridad sea P1. | Garantías y soporte presuponen contrato cerrado y obligaciones estables; incluirlo antes añadiría alcance sin mejorar la evidencia mínima. |

### 8.2 Riesgos de alcance

1. **MVP amplio.** 16 funcionalidades P0 y 8 módulos con presencia parcial es un MVP extenso; conviene una secuencia interna de entrega sin cambiar prioridades (propuesta, no aprobada).
2. **Dependencias solapadas.** F-15 depende de datos que produce F-16; el corte de AJ-01 debe verificarse al aprobar requisitos.
3. **Decisiones abiertas.** DP-01 a DP-05 y DP-07 afectan directamente flujos P0; sin respuesta, varios criterios siguen condicionados.
4. **Expectativa de "cumplimiento legal".** El sistema registra y evidencia; no certifica validez contractual ni cumplimiento de la Ley 1581.
5. **Crecimiento del alcance por partes interesadas no confirmadas** (área legal, compras, seguridad), registradas en DP-23.

---

## 9. Evolución futura (idea / propuesta, no compromiso)

| Capacidad | Contenido | Estado | Condición previa |
|---|---|---|---|
| Garantías y soporte | Cobertura, vencimiento, niveles de servicio. | Idea / propuesta (F-18, P1). | DP-26 |
| Alertas | Avisos por anticipación, canal y calendario. | Idea / propuesta (F-16). | DP-26 |
| Reportes | Reportes filtrados y exportables. | Idea / propuesta (F-17). | DP-24 |
| Facturación | Facturas, soportes y conciliación pago–factura. | Idea / propuesta (F-11). | DP-06 |
| Actas | Actas con participantes y decisiones. | Idea / propuesta (F-21). | Ninguna crítica. |
| Exportación del expediente | Paquete autónomo con índice. | Idea / propuesta (F-20, P2). | DP-24 |
| Localización | Multiformato de fecha y moneda; multiidioma. | Idea / propuesta. | DP-16 |
| Integraciones | ERP, CRM, almacenamiento. | Idea / propuesta. | DP-24; datos estabilizados. |
| Firma electrónica | Firma simple o certificada. | Idea / propuesta. | DP-19 |
| Procesamiento de pagos | Pasarela o conciliación bancaria. | Idea / propuesta. | DP-21; obligaciones de cumplimiento. |
| Inteligencia artificial | Generación o revisión asistida de contratos. | Idea / propuesta. | AS-08; datos depurados y revisión humana. |
| Contratación pública | Reglas de la Ley 80 de 1993. | Idea / propuesta. | DP-20 |

Ninguna de estas capacidades está incluida, pactada ni presupuestada.

---

## 10. Roles

| ID | Actor | Estado | Responsabilidad principal | Límite explícito |
|---|---|---|---|---|
| AC-01 | Administrador | Confirmado por la descripción inicial según v0.2; **sin aprobación registrada** | Operación, usuarios, roles, plantillas, parámetros, respaldos. | No aprueba contenido contractual; edición de contratos condicionada a DP-02. |
| AC-02 | Cliente | Confirmado por la descripción inicial según v0.2; **sin aprobación registrada** | Alcance, aceptación, pagos, PI, datos, aprobación de cambios. | Aprobación de cambios condicionada a DP-01 y DP-04. |
| AC-03 | Desarrollador | Confirmado por la descripción inicial según v0.2; **sin aprobación registrada** | Alcance propuesto, entregas, solicitudes de cambio, soporte, componentes de terceros. | Aprobación de cambios condicionada a DP-01 y DP-04. |
| AC-04 | Revisor/Auditor | **Propuesto** (DP-22) | Revisar, observar y exportar evidencia. | No crea, edita ni aprueba (RN-12; condicionado a DP-03). |

### 10.1 Matriz resumida por módulo

Convenciones: **C** crear, **R** consultar, **E** editar, **A** aprobar, **—** sin acceso. `*` = condicionado a DP. La matriz detallada vigente es la Tabla 7.2 de la v0.2; esta es una condensación por módulo, no una redefinición.

| Módulo | AC-01 | AC-02 | AC-03 | AC-04 |
|---|---|---|---|---|
| MOD-01 Expediente | R, E* | C, R, E | C, R, E | R |
| MOD-02 Alcance y aceptación | R | C, R, E, A* | C, R, E | R |
| MOD-03 Cambios | R | C, R, A* | C, R, A* | R |
| MOD-04 Gestión económica | R | C, R, E, A* | R | R |
| MOD-05 Cumplimiento | R | C, R, E, A* | C, R, E (PI) | R |
| MOD-06 Seguimiento y reportes | C, R, E (alertas) | R, E | R, E | R* |
| MOD-07 Evidencia y auditoría | R | R | R | R |
| MOD-08 Administración | C, R, E, A | — | — | — |
| MOD-09 Garantías y soporte | R | C, R, A | C, R, E | R |

**Condiciones abiertas que afectan los roles:** DP-02 (edición del Administrador), DP-03 (observaciones del Revisor), DP-04 (separación de funciones y autoaprobación). Mientras no se resuelvan, ningún permiso marcado con `*` puede considerarse cerrado. **AUD-08** se registra como restricción abierta: su contenido no fue localizado en las fuentes consultadas y no se completa por inferencia.

---

## 11. Seguridad funcional

> **Estado: pendiente de revisión independiente de seguridad.** Esta sección enumera necesidades y riesgos funcionales, no controles técnicos implementados. No se declara que el sistema sea seguro ni que cumpla norma alguna.

| Necesidad | Alcance funcional propuesto | RNF relacionados | Estado |
|---|---|---|---|
| NS-01 Control de acceso | Permisos por rol y contrato; mínimo privilegio; verificados en servidor. | RNF-02 | Propuesta; DP-02, DP-03, DP-04. |
| NS-02 Protección de datos | Finalidad, autorización, retención y cifrado de datos personales y evidencia. | RNF-03, RNF-12 | Propuesta; DP-23, DP-11. |
| NS-03 Integridad y no repudio | Autor, fecha y verificación de integridad en eventos críticos. | RNF-16 | Propuesta; mecanismo pendiente (H-44). |
| NS-04 Auditoría | Registro no editable de acciones críticas. | RNF-09 | Propuesta; DP-10. |
| NS-05 Respaldos | Copias y prueba de restauración documentada. | RNF-13 | Propuesta; DP-14. |
| NS-06 Autenticación | Credenciales seguras, política de intentos y sesión controlada. | RNF-01 | Propuesta; DP-25. |

| Riesgo funcional | Por qué importa | Tratamiento propuesto (no implementado) |
|---|---|---|
| Contratos y documentos | Contienen obligaciones, precios y cláusulas sensibles. | Acceso por contrato; versiones inmutables; bitácora de consulta y descarga. |
| Datos personales | Activan obligaciones de la Ley 1581 de 2012. | Registro de finalidad, base, retención y responsable; minimización (DP-23). |
| Información financiera | Precio, pagos y saldos son objetivo de fraude y disputa. | Permisos restringidos; advertencia por exceso de pago (RN-07); evidencia de cada registro. |
| Separación de información entre las partes | Un Cliente no debe ver contratos de otro; un Desarrollador, los ajenos. | Permisos por usuario **y** contrato, no solo por rol (DP-04). |
| Auditoría | Una bitácora editable no sirve como prueba. | Registro no editable, sello de tiempo e integridad verificable (RF-22, RNF-09, RNF-16). |
| Retención | Conservar demasiado o demasiado poco genera riesgo. | Plazo por tipo de dato (DP-11); pendiente de definición. |
| Exportación | Un paquete puede filtrar datos de terceros o perder integridad. | Control por rol; índice y formatos declarados (DP-24); registro de quién exportó. |
| Acceso administrativo | El Administrador concentra usuarios, roles y respaldos. | Separar administración de decisión contractual (RN-11; DP-02). |

**Límite.** No se simuló ninguna revisión de seguridad. No existe informe en `resultados/auditorias`.

---

## 12. Auditoría

| Agente | Documento o evidencia | Estado | Observación |
|---|---|---|---|
| Analista | Este documento (v0.1) | Propuesta, no aprobada | Organización funcional; no corrige hallazgos ni responde DP. |
| Analista (revisión) | `informe_revision_requisitos_v0.2.md` | Vigente, sin aprobación | 49 hallazgos: 7 corregidos, 22 precisados, 20 pendientes. |
| Investigador | `patrones_funcionales_gestion_contratos_v0.1.md` | Insumo, no aprobado | No define requisitos ni arquitectura. |
| Seguridad | — | **NO VERIFICABLE** | No existe informe en `resultados/auditorias`. |
| Auditor | — | **NO VERIFICABLE** | No existe informe independiente. |
| Usuario (aprobación) | `resultados/aprobaciones` | **Sin registro** | Ningún requisito, módulo ni MVP está aprobado. |

### 12.1 Hallazgos AUD-01 a AUD-13 (restricciones abiertas)

**Verificación de fuentes.** Se buscó el patrón `AUD-` en todos los documentos del proyecto: no aparece ningún identificador `AUD-01` a `AUD-13`. La v0.2 numera sus hallazgos como `H-01` a `H-49`. Por tanto, **el contenido de AUD-01 a AUD-13 no fue localizado** y no se reconstruye por inferencia.

| ID | Ubicación declarada | Contenido | Estado en esta propuesta |
|---|---|---|---|
| AUD-01 | Documento de requisitos (según instrucción del usuario) | No localizado en las fuentes consultadas. | Abierto; no corregido aquí. |
| AUD-02 | Ídem | No localizado. | Abierto; no corregido aquí. |
| AUD-03 | Ídem | No localizado. | Abierto; no corregido aquí. |
| AUD-04 | Ídem | No localizado. | Abierto; no corregido aquí. |
| AUD-05 | Ídem | No localizado. | Abierto; no corregido aquí. |
| AUD-06 | Ídem | No localizado. | Abierto; no corregido aquí. |
| AUD-07 | Ídem | No localizado. | Abierto; no corregido aquí. |
| AUD-08 | Ídem (afecta roles y permisos, §10) | No localizado. | Abierto; no corregido aquí. |
| AUD-09 | Ídem | No localizado. | Abierto; no corregido aquí. |
| AUD-10 | Ídem | No localizado. | Abierto; no corregido aquí. |
| AUD-11 | Ídem | No localizado. | Abierto; no corregido aquí. |
| AUD-12 | Ídem | No localizado. | Abierto; no corregido aquí. |
| AUD-13 | Ídem | No localizado. | Abierto; no corregido aquí. |

**Acción requerida:** el usuario debe indicar el documento donde constan AUD-01 a AUD-13 o autorizar su conciliación con los hallazgos H-xx de la v0.2. Hasta entonces se mantienen como restricción abierta de contenido desconocido.

### 12.2 Hallazgos documentados que permanecen abiertos (v0.2)

Los 20 hallazgos con tratamiento "Pendiente de decisión": **H-05, H-06, H-07, H-08, H-11, H-12, H-13, H-18, H-20, H-25, H-30, H-31, H-33, H-34, H-37, H-38, H-39, H-40, H-41, H-43**. Se registran como restricción; **no se corrigen en este documento**.

**Auditoría de esta propuesta: pendiente.** No se declara conforme, ni revisada, ni aprobada.

---

## 13. Decisiones pendientes DP-01 a DP-26

No se responden. Cada una mantiene condicionados los requisitos y funcionalidades indicados.

### 13.1 Alcance y modelo contractual

| ID | Pregunta | Impacto | Prioridad | Estado |
|---|---|---|---|---|
| DP-05 | ¿Qué secciones y campos son obligatorios en la plantilla? | Validación de F-03 y F-22; RN-02. | Alta | Abierta |
| DP-19 | ¿Se requiere firma electrónica o digital en el MVP? | Alcance, evidencia y costo. | Alta | Abierta |
| DP-20 | ¿El cliente puede ser una entidad pública? | Normativa aplicable (Ley 80 de 1993). | Alta | Abierta |
| DP-21 | ¿Los pagos solo se registran o también se procesan? | Alcance de F-10 y F-11; cumplimiento. | Alta | Abierta |

### 13.2 Permisos y separación de funciones

| ID | Pregunta | Impacto | Prioridad | Estado |
|---|---|---|---|---|
| DP-01 | ¿Quién aprueba un cambio y se exige una o ambas partes? | F-09, RN-04, matriz de permisos. | Alta | Abierta |
| DP-02 | ¿El Administrador edita contratos o solo los lee? | F-02, RN-11, confidencialidad. | Alta | Abierta |
| DP-03 | ¿El Revisor/Auditor emite observaciones dentro del sistema? | AC-04, RN-12, alcance de auditoría. | Alta | Abierta |
| DP-04 | ¿La separación de funciones se aplica a usuarios y prohíbe la autoaprobación? | F-02, F-09, F-07; control interno. | Alta | Abierta |
| DP-22 | ¿El Revisor/Auditor es un actor obligatorio? | Peso de permisos y auditoría; AC-04. | Media | Abierta |

### 13.3 Flujos y reglas de negocio

| ID | Pregunta | Impacto | Prioridad | Estado |
|---|---|---|---|---|
| DP-06 | ¿La asociación pago–factura es obligatoria? | F-11, RN-07. | Media | Abierta |
| DP-07 | ¿Qué plazo de aceptación aplica y qué efecto tiene el silencio? | F-07, RN-06, F-16. | Alta | Abierta |
| DP-08 | ¿Toda obligación debe tener plazo y qué estados se usan? | F-14, RN-09. | Media | Abierta |
| DP-09 | ¿Qué compone la liquidación y el "estado de obligaciones"? | F-14, cierre contractual. | Alta | Abierta |
| DP-10 | ¿Qué acciones se consideran críticas para auditoría? | F-19, RN-10, volumen de bitácora. | Alta | Abierta |
| DP-26 | ¿Con qué anticipación, canal y calendario se generan las alertas? | F-16, F-18, seguimiento. | Media | Abierta |

### 13.4 Datos personales y retención

| ID | Pregunta | Impacto | Prioridad | Estado |
|---|---|---|---|---|
| DP-11 | ¿Qué plazo de retención aplica a evidencia, auditoría y datos? | F-19, F-13, capacidad y cumplimiento. | Alta | Abierta |
| DP-23 | ¿ContratoTech es responsable o encargado y qué categorías trata? | F-13, RNF-12, NI-05. | Alta | Abierta |

### 13.5 Operación, umbrales y no funcionales

| ID | Pregunta | Impacto | Prioridad | Estado |
|---|---|---|---|---|
| DP-12 | ¿Cuál es el volumen esperado de contratos, usuarios y documentos? | RNF-05, RNF-06, AS-06. | Alta | Abierta |
| DP-13 | ¿Qué disponibilidad mensual se requiere? | RNF-04, costo de operación. | Media | Abierta |
| DP-14 | ¿Qué RPO y RTO se aceptan? | RNF-13, respaldos. | Media | Abierta |
| DP-15 | ¿Qué navegadores y dispositivos son obligatorios? | RNF-14, pruebas. | Media | Abierta |
| DP-16 | ¿La localización se limita a español y Colombia? | RNF-15, alcance. | Baja | Abierta |
| DP-17 | ¿Se exige WCAG 2.1 AA o una versión posterior? | RNF-08, esfuerzo y pruebas. | Media | Abierta |
| DP-18 | ¿Qué protocolo de usabilidad y criterio de éxito se usará? | RNF-07, validación. | Media | Abierta |
| DP-25 | ¿Qué parámetros de sesión, intentos y TLS se adoptan? | F-01, RNF-01, RNF-03. | Media | Abierta |

### 13.6 Interoperabilidad y exportación

| ID | Pregunta | Impacto | Prioridad | Estado |
|---|---|---|---|---|
| DP-24 | ¿Qué formatos de exportación e integraciones son obligatorios? | F-17, F-20, RNF-10. | Media | Abierta |

**Total: 26 decisiones abiertas** (4 + 5 + 6 + 2 + 8 + 1). No se eligió ninguna opción ni se registró preferencia.

---

## 14. Recomendación final

**Estructura recomendada.** Un expediente contractual central (MOD-01) con cinco registros satélite especializados (MOD-02 a MOD-05, MOD-09) y tres capacidades transversales (MOD-06, MOD-07, MOD-08). Esta forma reduce la duplicación, conserva un único lugar para cada dato y hace que la navegación híbrida —bandeja de pendientes + expediente— funcione sin crear dos verdades.

**Por qué.** (a) El valor de ContratoTech es la trazabilidad, no la automatización; la trazabilidad exige un nodo único al que todo se refiera. (b) El insumo de patrones muestra que los productos maduros agrupan por dominio y no por función. (c) La separación entre datos contractuales (MOD-01 a MOD-05) y capacidades que solo leen (MOD-06, MOD-07) evita que alertas o reportes generen estados paralelos. (d) El MVP conserva la evidencia mínima sin prometer cumplimiento legal ni procesamiento de pagos.

**Límites.** Esta propuesta no aprueba requisitos, no responde DP, no corrige hallazgos H-xx ni AUD-xx, no elige tecnologías, no diseña arquitectura, no estima esfuerzo ni costo y no autoriza desarrollo. Su verificación de seguridad y auditoría está pendiente.

**Lo que debe decidir el usuario:**
1. Validar o rechazar la agrupación de 9 módulos y el mapeo desde los 12 módulos de la v0.2.
2. Confirmar el catálogo F-01 a F-22 y su prioridad P0/P1/P2.
3. Aceptar o corregir el ajuste AJ-01 (alcance del panel en el MVP).
4. Resolver, al menos, DP-01 a DP-05, DP-07, DP-10, DP-11 y DP-22 antes de cerrar criterios de aceptación.
5. Indicar el origen de AUD-01 a AUD-13 o autorizar su conciliación con H-01 a H-49.
6. Autorizar, si corresponde, el registro de aprobación de requisitos en `resultados/aprobaciones`.

---

## Control de aprobación

| Campo | Valor |
|---|---|
| Proyecto | ContratoTech |
| Documento | Organización funcional, módulos, navegación y MVP |
| Versión | 0.1 |
| Alcance aprobado | — (ninguno) |
| Aprobador | Usuario |
| Fecha de aprobación | — |
| Firma o confirmación expresa | — |
| Estado | **PENDIENTE — sin firma. No aprobado.** |

**Fin del documento. Versión 0.1 — propuesta de trabajo, pendiente de aprobación. No aprobada. No autoriza arquitectura ni desarrollo.**

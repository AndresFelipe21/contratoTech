# Patrones funcionales de gestión de contratos (CLM)

## Insumo para el análisis funcional de ContratoTech — v0.1

| Campo | Valor |
|---|---|
| Proyecto | ContratoTech — contratos de desarrollo de software |
| Documento | Patrones funcionales CLM y relevancia para ContratoTech |
| Fecha / estado | 19/11/2026 — insumo, no aprobado |
| Autor | Agente Investigador |
| Alcance | No define requisitos, arquitectura ni tecnologías |
| Ruta | `resultados/analisis/patrones_funcionales_gestion_contratos_v0.1.md` |

> **Advertencia.** Se describen patrones observados en fuentes públicas y se contrastan con la v0.2 de ContratoTech. Ningún producto se presenta como estructura definitiva. **[P]** = patrón observado; **[R]** = recomendación; **[S]** = supuesto.

## 1. Resumen ejecutivo

- **[P]** Los marcos coinciden en un ciclo solicitud → autoría → negociación → aprobación → ejecución → obligaciones → renovación/cierre (Gartner, 2026; IBM, 2026; WorldCC, s. f.). Cambia el número de etapas, no la sustancia.
- **[P]** Un CLM se distingue de un repositorio documental por gestionar obligaciones, entregables, aceptación, cambios y evidencia después de la firma (WorldCC; eProcurement Toolkit, 2026).
- **[P]** Los productos maduros agrupan capacidades en bloques —crear/negociar, operar, analizar— y no en un módulo por función (Icertis, 2026; DocuSign, 2026).
- **[R]** Para ContratoTech, el núcleo es el expediente con versiones, alcance/aceptación, cambios, obligaciones, evidencia, PI y privacidad; aprobaciones, alertas, búsqueda, reportes y administración son transversales.
- **[R]** El MVP debe priorizar registro confiable y trazabilidad, con navegación híbrida: expediente contractual como fuente de verdad y bandeja de pendientes como entrada.

## 2. Módulos habituales y relevancia

Relevancia: **Alta** = núcleo del MVP; **Media** = útil o simplificable; **Baja** = fuera del MVP o dependiente de madurez. Es una recomendación, no un requisito aprobado.

| Módulo habitual | Propósito | Patrón observado | Relevancia | Recomendación |
|---|---|---|---|---|
| Repositorio y búsqueda | Guardar y encontrar contrato, metadatos, versiones y estado | Repositorio central con permisos y búsqueda; el archivo aislado no basta (DocuSign; IBM) **[P]** | Alta | Expediente único con metadatos, versiones y estados; no solo almacenamiento. |
| Plantillas y autoría | Crear borradores desde plantillas y cláusulas aprobadas | Plantillas y biblioteca de cláusulas (IBM; DocuSign) **[P]** | Media | MVP: plantilla con secciones mínimas; biblioteca después. |
| Negociación | Comparar versiones, comentar y registrar desviaciones | Redlining y registro de desviaciones (IBM; eProcurement Toolkit) **[P]** | Baja | Sin módulo propio en el MVP; registrar versiones y observaciones. |
| Aprobaciones | Decidir y dejar registro de quién aprobó qué | Flujos por valor o riesgo, en serie o en paralelo (IBM; eProcurement Toolkit) **[P]** | Alta | Capacidad transversal: decisión, fecha y evidencia; sin autoaprobación. |
| Obligaciones e hitos | Deberes de cada parte, fechas y avance | Registro de obligaciones como núcleo post-firma (WorldCC; IBM) **[P]** | Alta | Núcleo; separar obligación, hito y entregable. |
| Entregables y aceptación | Definir criterios, recibir y aceptar o rechazar | Criterios objetivos, evidencia y plazo (eProcurement Toolkit; IBM) **[P]** | Alta | Núcleo; criterio previo a la entrega y plazo/silencio documentado (DP-07). |
| Cambios y enmiendas | Solicitar, evaluar, aprobar y versionar cambios | Procedimiento escrito; se aprueba como el original (eProcurement Toolkit) **[P]** | Alta | Núcleo; cambio aprobado genera versión y trazabilidad. |
| Pagos y facturación | Registrar condiciones, pagos, saldos y facturas | CLM maduro concilia; el registro puede ser manual (DocuSign; IBM) **[P]** | Media | MVP: pagos y saldos registrados, sin pasarela; conciliación después. |
| PI y licencias | Titularidad, licencias y componentes de terceros | Registro de derechos y restricciones (práctica CLM; investigación interna) **[P]** | Alta | Núcleo para software; incluir componentes de terceros. |
| Privacidad y datos | Finalidad, autorización, retención y roles | Registro de tratamientos y acuerdos de datos (práctica CLM; NIST) **[P]** | Alta | Núcleo; registro por contrato, minimización y retención. |
| Garantías y soporte | Garantía, niveles de servicio y penalidades | Seguimiento post-firma (WorldCC; IBM) **[P]** | Media | Iteración 2; no confundir con obligaciones generales. |
| Evidencia y auditoría | Bitácora, autoría, versiones y momento de cada acción | Audit trail y versionado (DocuSign); integridad y conservación (NIST) **[P]** | Alta | Transversal; evidencia ligada a contrato, versión y decisión. |
| Reportes y tablero | Estado, pendientes e indicadores | Analítica sobre datos del repositorio (Icertis; DocuSign) **[P]** | Media | Panel mínimo; reportes solo si responden a una decisión. |
| Alertas | Avisar vencimientos y plazos | Notificaciones y renovaciones (DocuSign; IBM) **[P]** | Media | Iteración 2; empezar por vencimientos críticos. |
| Administración y roles | Usuarios, permisos, parámetros y respaldos | Roles y permisos granulares; experiencia por rol (DocuSign) **[P]** | Alta | 3-4 roles; permisos por usuario y contrato; evitar un rol por tarea. |
| Integraciones | Conectar ERP, CRM, firma o almacenamiento | Conectores en capa separada (Icertis; DocuSign) **[P]** | Baja | Fuera del MVP; primero estabilizar identificadores y datos. |

**Centrales:** repositorio, obligaciones, aceptación, cambios, evidencia, PI y privacidad. **Soporte:** aprobaciones, búsqueda, administración, reportes y alertas. **Futuros:** negociación, garantías/SLA, integraciones e IA.

## 3. Agrupación y navegación

| Grupo | Capacidades | Criterio |
|---|---|---|
| Núcleo contractual | Expediente y versiones; partes; alcance, entregables y aceptación; cambios; obligaciones; evidencia | Comparten contrato y versión; producen valor y prueba. |
| Registros especializados | PI y licencias; privacidad; pagos; garantías y soporte | Datos y ciclos propios; se consultan desde el expediente. |
| Capacidades transversales | Aprobaciones; alertas; búsqueda; reportes; administración | Atraviesan varios grupos; un módulo por cada una duplica datos y navegación. |
| Borde | Integraciones | Dependen de datos estables; no son el núcleo del MVP. |

**[R]** Evitar ambos extremos: un módulo por función (fragmentación) y un único módulo que lo haga todo (monolithicidad). Agrupar por dominio y resolver lo transversal como capacidad compartida. El catálogo de 12 módulos de la v0.2 no se modifica aquí; se sugiere evaluar si M-09 a M-12 son transversales y si M-02 absorbe obligaciones e hitos.

| Navegación | Ventaja | Riesgo |
|---|---|---|
| Contract-centric: el expediente es el inicio | Contexto, trazabilidad y fuente de verdad | Poca visibilidad de la carga entre contratos; páginas densas. |
| Bandejas por proceso: "mis pendientes" | Prioriza trabajo y acelera aprobaciones/entregas | Fragmenta el contexto; listas duplicadas y fatiga de avisos. |

**[P]** DocuSign muestra trabajo asignado y acciones desde correo o mensajería; Icertis separa crear/negociar, operar y analizar. **[R]** Navegación híbrida: inicio con "Mis pendientes" y "Contratos recientes"; cada tarea abre el expediente en su sección y versión; línea de tiempo en el expediente; búsqueda y tableros de solo consulta. La bandeja no debe crear datos propios.

## 4. Buenas prácticas y errores frecuentes

| Buena práctica | Aplicación sugerida | Origen |
|---|---|---|
| Separar solicitud, aprobación y verificación | Permisos por usuario; impedir autoaprobación; registrar decisión y fecha | NIST AC-5; v0.2 §7.3 (DP-04) **[R]** |
| Versionado controlado | Versión vigente, historial y motivo; cambio aprobado crea versión | DocuSign; IBM **[P]** |
| Evidencia suficiente | Quién, qué, cuándo, origen e integridad; conservación y acceso | DocuSign; NIST **[P]** |
| Obligaciones con responsable | Disparador, vencimiento, estado y evidencia | WorldCC; eProcurement Toolkit **[P]** |
| Aceptación objetiva | Criterios previos, evidencia de cumplimiento y plazo o silencio | eProcurement Toolkit; v0.2 RF-06/07/14 **[R]** |
| Privacidad desde el diseño | Finalidad, autorización, retención y minimización | v0.2 §3.4; NIST **[R]** |
| Plantillas gobernadas y fuente única | Secciones mínimas y cláusulas aprobadas; identificador contractual y metadatos | IBM; DocuSign **[P]** |

| Error frecuente | Síntoma | Mitigación |
|---|---|---|
| Workflow rígido | Excepciones por correo y pérdida de trazabilidad | Flujo mínimo por tipo; excepción justificada. |
| Roles excesivos | Nadie sabe quién aprueba | 3-4 roles; permisos por usuario y contrato. |
| Confundir gestión documental con contractual | Archivos sin obligaciones ni aceptación | Metadatos, estados, obligaciones y evidencia. |
| Reportes sin valor | Métricas que no cambian decisiones | Tres indicadores ligados a decisiones. |
| Integraciones prematuras | Dependencia externa y alcance inflado | Exportar/importar primero; integrar tras estabilizar datos. |
| Sobre-modularización | Datos duplicados y navegación confusa | Agrupar por dominio; capacidades transversales. |
| Firma como final | Obligaciones sin seguimiento | Centrar el valor en la vida post-firma. |

## 5. Recomendaciones para el MVP y el futuro

**Supuestos [S].** Tomados de la v0.2, no aprobada: contratos privados; pagos registrados pero no procesados; sin firma certificada; sin IA; usuarios con competencia digital básica; volumen moderado. Si cambian, cambia la relevancia.

**MVP [R].** (1) Núcleo: expediente y versiones, partes, alcance/entregables, aceptación, cambios, obligaciones, PI, privacidad y evidencia. (2) Transversal: aprobaciones con separación de funciones, búsqueda por metadatos, panel mínimo y administración de roles. (3) Sustitutos manuales: cargar el contrato firmado con fecha, origen e integridad; registrar pagos y saldos; controlar vencimientos desde el panel. (4) Excluir: redlining, biblioteca avanzada, firma certificada, pasarela de pagos, IA, integraciones ERP/CRM y SLA automatizados.

**Iteración 2 [R].** Garantías y soporte, alertas, reportes, facturación/conciliación y cronograma detallado.

**Futuro [R].** Integraciones, firma electrónica certificada, portal de contraparte, analítica e IA con datos depurados, permisos y revisión humana. La IA no compensa un modelo contractual pobre.

## 6. Referencias y limitaciones

Consulta: 19/11/2026, salvo indicación.

1. Gartner Peer Insights. (s. f.). *Contract Life Cycle Management Reviews and Ratings*. https://www.gartner.com/reviews/market/contract-life-cycle-management — HTTP 403 al acceso automatizado; definición tomada del extracto indexado.
2. IBM. (2026, 20 de agosto). *What is Contract Lifecycle Management (CLM)?* https://www.ibm.com/think/topics/contract-lifecycle-management
3. World Commerce & Contracting. (s. f.). *Contract Management Standard (CMS™)*. https://www.worldcc.com/knowledge-insights/contract-management-standard.html
4. eProcurement Toolkit. (2026, 17 de octubre). *What is contract management?* https://eprocurementtoolkit.org/contract-management
5. DocuSign. (s. f.). *Contract Lifecycle Management (CLM)*. https://www.docusign.com/products/contract-lifecycle-management
6. Icertis. (s. f.). *AI-Native Contract Intelligence: Platform*. https://www.icertis.com/products/
7. NIST. (2020). *SP 800-53 Rev. 5, Security and Privacy Controls for Information Systems and Organizations*. https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final
8. ContratoTech. (2026, 12 de noviembre). Catálogo revisado de necesidades, requisitos y actores (v0.2, no aprobada). Archivo: resultados/informes/ContratoTech_investigacion_gestion_contratos_v0.2.md
9. ContratoTech. (2026, 12 de noviembre). Investigación documental sobre la gestión de contratos de desarrollo de software en Colombia (v0.1). Archivo: resultados/analisis/investigacion_gestion_contratos_software_v0.1.md

**Limitaciones.** Fuentes públicas, en su mayoría comerciales o de consultoría; describen sus productos o marcos, no un benchmark neutral. No hubo evaluación práctica de productos, entrevistas ni documentos en Documentos/entrada. Gartner no se verificó por acceso directo. Las fuentes de contratación pública se usaron solo como contraste conceptual. No se incluyeron cifras de ahorro o erosión de valor porque los estudios difieren en método y fecha. La v0.2 no está aprobada y este informe no la modifica: la relevancia Alta/Media/Baja es una recomendación para discusión, no una decisión de alcance.
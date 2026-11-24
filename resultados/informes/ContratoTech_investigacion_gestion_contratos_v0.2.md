# ContratoTech: gestión de contratos de desarrollo de software

## Investigación aplicada, análisis del problema y catálogo revisado de necesidades, requisitos y actores

| Campo | Valor |
|---|---|
| Proyecto | ContratoTech — Gestión de contratos de desarrollo de software |
| Documento | Informe académico y catálogo revisado de necesidades, requisitos y actores |
| Versión | 0.2 — revisada, pendiente de aprobación del usuario |
| Versión revisada | 0.1 (12 de noviembre de 2026) |
| Fecha | 12 de noviembre de 2026 |
| Autor | Agente Analista |
| Estado | **Revisada, pendiente de aprobación del usuario. No aprobada.** |
| Ruta | `resultados/informes/ContratoTech_investigacion_gestion_contratos_v0.2.md` |
| Fuente principal | `resultados/analisis/investigacion_gestion_contratos_software_v0.1.md` |
| Registro de aprobación | No existe registro en `resultados/aprobaciones` |

> **Advertencia.** Este documento es un análisis académico de requisitos. No constituye asesoría jurídica, no reemplaza la revisión de un abogado y no declara que ContratoTech cumpla una norma. Las afirmaciones jurídicas se apoyan en la investigación documental y en las fuentes oficiales registradas. Las funcionalidades, prioridades, actores y criterios siguen siendo propuestas preliminares que requieren aprobación expresa del usuario. **La versión 0.2 no aprueba requisitos, no selecciona tecnologías, no diseña la arquitectura y no autoriza desarrollo.**

## Control de versiones

| Versión | Fecha | Autor | Descripción | Estado |
|---|---|---|---|---|
| 0.1 | 12 de noviembre de 2026 | Agente Analista | Versión inicial: investigación aplicada, problema, 36 necesidades, 27 RF, 16 RNF, 4 actores, 12 reglas y anexos A–E. | Propuesta, no aprobada. |
| 0.2 | 12 de noviembre de 2026 | Agente Analista | Revisión formal de requisitos: 49 hallazgos documentados, corrección del Anexo E numeral 5, precisión de criterios, actualización de trazabilidad y anexos F–H. No amplía el alcance. | **Revisada, pendiente de aprobación del usuario. No aprobada.** |

## Resumen ejecutivo de la revisión

La revisión de la versión 0.1 se realizó con enfoque de ingeniería de requisitos y sin ampliar el alcance funcional. Se examinaron las 10 secciones, los anexos A–E, las 36 necesidades, los 27 requisitos funcionales (RF), los 16 requisitos no funcionales (RNF), los 4 actores, la matriz de permisos y las 12 reglas de negocio. Se documentaron **49 hallazgos**: 11 de severidad Alta, 27 Media y 11 Baja. Por tratamiento, 7 fueron corregidos, 22 precisados y 20 quedaron pendientes de decisión del usuario. Cuatro requisitos (RF-13, RF-24, RNF-02 y RNF-12) no presentaron hallazgo.

Las correcciones más relevantes son: (a) la eliminación de la atribución al usuario de una verificación que no realizó y la corrección del Anexo E numeral 5 con fuentes oficiales; (b) la corrección de la referencia ISO/IEC/IEEE 12207:2026, que en la v0.1 apuntaba a la ficha de la edición 2017 retirada; (c) la identificación de contradicciones entre la matriz de permisos y la separación de funciones, en particular la edición de contratos por el Administrador y la aprobación de cambios por quien los solicita; (d) la precisión de criterios no verificables en RF-01, RF-03, RF-12, RF-14, RF-17, RF-22, RF-26, RF-27, RNF-01, RNF-09 y RNF-16; y (e) la separación de responsabilidades entre auditoría funcional, auditabilidad e integridad, que estaban solapadas.

Ningún hallazgo se resolvió inventando respuestas. Las decisiones que dependen del usuario se registran como **decisiones pendientes (DP-01 a DP-26)** y los requisitos afectados se mantienen, marcados como **condicionados**. No se modificó la versión 0.1, no se alteró la fuente jurídica, no se crearon registros de aprobación y no se avanzó a arquitectura, tecnologías, diseño ni desarrollo.

## Registro de cambios

| Versión | Fecha | Sección | Cambio | Motivo | Autor |
|---|---|---|---|---|---|
| 0.2 | 12/11/2026 | Portada y control | Se añaden versión revisada, estado, control de versiones, resumen ejecutivo y registro de cambios. | Exigencia de revisión formal y trazabilidad documental. | Agente Analista |
| 0.2 | 12/11/2026 | §1.4, §1.5 | Se declara la revisión y se distinguen las marcas [PROP], [SUP], [PEND] y los requisitos condicionados. | Evitar que una propuesta se lea como aprobación. | Agente Analista |
| 0.2 | 12/11/2026 | §2.5 | Se precisa que el MVP registra pagos y saldos, y que la conciliación con facturas se propone para la segunda iteración (RF-10). | Eliminar contradicción con la Tabla 6.5. | Agente Analista |
| 0.2 | 12/11/2026 | §3.1, §3.4 | Se actualiza la fila del Decreto 1377 y se corrige la atribución al usuario; se añaden Decreto 1074 y Decreto 1081. | Corrección de la fuente y del Anexo E numeral 5. | Agente Analista |
| 0.2 | 12/11/2026 | §2.6, Tabla 2.3 (antes 2.4); §4.2 | Se corrige la numeración de la tabla y se documenta la discontinuidad de los códigos P-xx. | Calidad documental y trazabilidad. | Agente Analista |
| 0.2 | 12/11/2026 | §5.1–§5.6 | Se aclara la diferencia entre necesidad y solución; se añade verificación de clasificación de las 36 necesidades. | Evitar que las necesidades funcionales y de seguridad se confundan con requisitos. | Agente Analista |
| 0.2 | 12/11/2026 | §6.1–§6.3 | Se precisan criterios de aceptación y se marcan los requisitos condicionados a DP. | Mejorar claridad, verificabilidad y coherencia. | Agente Analista |
| 0.2 | 12/11/2026 | §6.4 | Se ajustan RN-04, RN-08, RN-09, RN-10 y RN-12 para alinearlas con los requisitos condicionados. | Coherencia entre reglas y requisitos. | Agente Analista |
| 0.2 | 12/11/2026 | §6.5, §8.4 | Se verifica la correspondencia prioridad–iteración y se precisan las exclusiones del MVP. | Evitar interpretaciones divergentes del alcance. | Agente Analista |
| 0.2 | 12/11/2026 | §7.1–§7.3 | Se señalan las inconsistencias de permisos y se corrige la afirmación sobre separación de funciones. | Seguridad y separación de funciones. | Agente Analista |
| 0.2 | 12/11/2026 | §10 | Se corrigen las referencias ISO, se añaden las fuentes del Decreto 1074 y del Decreto 1081. | Exactitud de citas APA 7. | Agente Analista |
| 0.2 | 12/11/2026 | Anexo A | Se añaden términos: condicionado, decisión pendiente, requisito verificable y trazabilidad. | Glosario de la revisión. | Agente Analista |
| 0.2 | 12/11/2026 | Anexo B | Se corrige la trazabilidad de NF-10 (RF-15 y RF-19) y se verifica la cobertura bidireccional. | Cerrar referencias incompletas. | Agente Analista |
| 0.2 | 12/11/2026 | Anexo C | Se identifican los supuestos no confirmados y su DP asociada. | Distinguir supuesto de decisión aprobada. | Agente Analista |
| 0.2 | 12/11/2026 | Anexo D | Se conservan las preguntas PD y se añade su correspondencia con las DP. | Evitar duplicidad de identificadores. | Agente Analista |
| 0.2 | 12/11/2026 | Anexo E | Se corrige el numeral 5 (Decreto 1377) y el numeral 6 (ISO 12207). | Exactitud jurídica y bibliográfica. | Agente Analista |
| 0.2 | 12/11/2026 | Anexos F–H | Se añaden matriz de hallazgos, decisiones pendientes y checklist de calidad. | Exigencia de revisión formal. | Agente Analista |

## 1. Introducción

### 1.1 ¿Qué son los contratos de desarrollo de software?

Un contrato de desarrollo de software es un acuerdo de voluntades mediante el cual una parte se obliga a diseñar, construir, adaptar, integrar o entregar un producto de software, y otra a pagar un precio o realizar una contraprestación, con independencia del nombre que las partes le den. La definición se construye a partir de la noción general de contrato del Código Civil y del Código de Comercio colombianos (Estados Unidos de Colombia, 1873, art. 1495; Presidencia de la República de Colombia, 1971, art. 864).

El software es intangible, depende de un contexto técnico y organizacional, evoluciona durante el proyecto y su calidad se manifiesta en la operación. Por eso, el contrato no debería limitarse a describir una “entrega”: debe definir qué se construirá, cómo se verificará, qué ocurre si cambia el alcance, quién es dueño del código, cómo se protegen los datos y cómo se cierra la relación. Es, a la vez, instrumento jurídico, herramienta de gestión y mecanismo de evidencia.

### 1.2 Importancia de gestionar adecuadamente los contratos

1. **Alinea expectativas.** Un alcance escrito con entregables y criterios reduce la brecha entre lo imaginado y lo construido.
2. **Asigna riesgos.** Cambios, retrasos, defectos, dependencias y propiedad intelectual necesitan un responsable claro.
3. **Produce evidencia.** Decisiones, aprobaciones, entregas y pagos deben poder probarse.
4. **Protege la inversión y la titularidad.** El cliente sabe qué derechos adquiere; el desarrollador protege su conocimiento previo y su derecho moral.
5. **Facilita el cumplimiento.** Datos personales, mensajes de datos y derechos de autor exigen controles que no aparecen solos.

### 1.3 Propósito del documento

El documento convierte la investigación documental en un texto académico comprensible, explica el problema que ContratoTech busca atender, presenta un catálogo revisado y trazable de necesidades, requisitos y actores, y deja explícitos los supuestos, limitaciones y preguntas pendientes. **No aprueba requisitos**, no selecciona tecnologías, no diseña la arquitectura técnica y no sustituye la revisión jurídica.

### 1.4 Alcance, método y fuentes

El análisis es documental y exploratorio. Se apoya en el informe `resultados/analisis/investigacion_gestion_contratos_software_v0.1.md`, en la descripción del proyecto y en la política `configuracion/estandares_calidad_seguridad.md`. No se realizaron entrevistas ni observación de procesos; `Documentos/entrada` está vacía. No se consultaron sentencias, doctrina ni estadísticas oficiales, por lo que las afirmaciones sobre frecuencia o impacto son riesgos de práctica, no hechos medidos.

La versión 0.2 es una **revisión formal de la v0.1**. No amplía el alcance funcional, no añade actores ni módulos y no convierte propuestas en decisiones. Su método se describe en el Anexo F y en el informe independiente `resultados/analisis/informe_revision_requisitos_v0.2.md`.

### 1.5 Convenciones de lectura

| Marca | Significado |
|---|---|
| **[H]** | Hecho verificado en fuente oficial o en la investigación documental. |
| **[P]** | Práctica profesional o recomendación técnica; no es norma legal. |
| **[PROP]** | Propuesta del analista, sujeta a aprobación del usuario. |
| **[SUP]** | Supuesto de trabajo. Si cambia, el análisis se revisa. |
| **[PEND]** | Dato o decisión pendiente de verificación. |
| **Condicionado** | Requisito que se mantiene, pero cuyo criterio no puede considerarse cerrado hasta resolver la DP indicada. |
| **DP-xx** | Decisión pendiente de la revisión v0.2 (Anexo G). |
| **PD-xx** | Pregunta heredada de la v0.1 (Anexo D). |

Los identificadores de necesidades, requisitos, actores, reglas y supuestos se conservan. No se renumeraron. Cuando se creó un identificador nuevo (DP-xx), se justifica en el Anexo G y se mapea a la pregunta o al hallazgo correspondiente.

### 1.6 Advertencia sobre el alcance jurídico

ContratoTech puede **registrar, ordenar, recordar y evidenciar** decisiones contractuales. No puede determinar por sí solo si un contrato es válido, si una cláusula es exigible, si una transferencia de propiedad intelectual es suficiente o si un tratamiento de datos cumple la ley. Esas cuestiones dependen del caso y de la interpretación jurídica. El sistema debe presentarse como herramienta de gestión y evidencia, no como abogado automático.

## 2. Investigación sobre la gestión de contratos de software

### 2.1 Cómo se establece el acuerdo entre las partes

**Negociación.** Las partes identifican la necesidad, evalúan la viabilidad y discuten alcance, presupuesto, plazo y riesgos. En el régimen mercantil colombiano deben proceder de buena fe exenta de culpa en el período precontractual (Presidencia de la República de Colombia, 1971, art. 863) **[H]**. Una negociación ordenada deja constancia de lo acordado y de lo excluido; una informal traslada el conflicto a la ejecución **[P]**.

**Oferta.** Debe contener los elementos esenciales del negocio y comunicarse al destinatario (art. 845); una vez comunicada es irrevocable y su revocación puede generar indemnización (art. 846) **[H]**. En software, la oferta debería incluir objeto, alcance, entregables, criterios de aceptación, cronograma, precio, pagos, supuestos, exclusiones, propiedad intelectual, datos personales, garantía y cambios **[P]**. Una cotización que solo dice “aplicación web” no describe una obligación verificable.

**Aceptación.** Debe ser inequívoca. Como práctica, no conviene depender del silencio: este solo produce los efectos que la ley o el contrato le atribuyan, y su interpretación puede ser discutible **[P]**. Es preferible una aceptación expresa, registrada y vinculada a una versión concreta de la propuesta.

**Evidencia del consentimiento.** Puede constar en documento firmado, mensaje de datos, aceptación en plataforma o acta. La Ley 527 de 1999 no niega efectos jurídicos a la información electrónica (Congreso de la República de Colombia, 1999, art. 5) **[H]**. El requisito de escrito se satisface si es accesible (art. 6), y el de firma, si identifica al iniciador y es confiable (art. 7) **[H]**. La fuerza probatoria depende de integridad, identificación, conservación y control de acceso **[P]**.

**Acuerdo marco y órdenes de trabajo.** El acuerdo marco fija condiciones generales y las órdenes describen cada proyecto. El riesgo aparece cuando la orden no define alcance, aceptación, plazo y precio; ContratoTech debería tratarlos como documentos vinculados **[PROP]**.

**Ejemplo.** Un cliente aprueba por mensajería una app móvil sin supuestos sobre pasarelas y tiendas; luego pide dos pasarelas y soporte para tablets. Sin alcance ni flujo de cambios, la discusión se resuelve por evidencia.

### 2.2 Información que debe contener un contrato

La tabla es un mapa de práctica para detectar vacíos, no una lista legal obligatoria ni una plantilla jurídica **[P]**.

**Tabla 2.1.** Elementos de contenido

| Elemento | Qué define | Por qué importa |
|---|---|---|
| Partes y obligaciones | Identificación, representantes y deberes | Determina quién obliga, aprueba y responde. |
| Alcance | Módulos, integraciones, exclusiones y supuestos | Principal fuente de conflictos. |
| Entregables | Qué se entrega, formato y documentación | Permite verificar avances. |
| Criterios de aceptación | Condiciones y método de verificación | Convierte “me gusta” en decisión verificable. |
| Pagos y facturación | Anticipos, hitos, soportes y condiciones | Vincula pago y avance. |
| Propiedad intelectual | Titularidad, cesión o licencia y terceros | Define quién explota el software. |
| Datos personales | Roles, finalidades, autorizaciones y retención | Activa obligaciones de la Ley 1581. |
| Garantías | Cobertura, duración, exclusiones y corrección | Define qué ocurre si el producto falla. |
| Mantenimiento y soporte | Alcance, niveles de servicio y costos | Evita soporte informal o indefinido. |
| Cambios | Solicitud, impacto, aprobación y efecto | Impide el crecimiento sin control. |

Los vacíos más costosos suelen ser **alcance, aceptación, cambios y propiedad intelectual** **[P]**. Un contrato puede tener cláusulas sofisticadas y fracasar si no dice qué se entrega y cómo se acepta.

### 2.3 Etapas de gestión del contrato

**Tabla 2.2.** Etapas, evidencia y riesgo

| Etapa | Objetivo | Evidencia típica | Riesgo si se omite |
|---|---|---|---|
| Precontractual | Entender la necesidad y evaluar viabilidad | Propuesta, cotización, minutas | Expectativas no alineadas. |
| Celebración | Formalizar el acuerdo | Contrato, anexos, orden de trabajo | Acuerdo incompleto o sin evidencia. |
| Ejecución y seguimiento | Coordinar y detectar desviaciones | Actas, tablero, solicitudes de cambio | Retrasos y cambios sin control. |
| Entrega y aceptación | Verificar el resultado | Acta, pruebas, aceptación | Discusión sobre conformidad. |
| Cierre | Terminar formalmente | Acta de cierre, liquidación | Obligaciones abiertas. |
| Posventa | Atender garantía y soporte | Tickets, reportes, contrato de soporte | Garantías vencidas y soporte informal. |

```text
Precontractual -> Celebración -> Ejecución y seguimiento
-> Entrega y aceptación -> Cierre -> Posventa
```

Cada etapa deja evidencia y cada evidencia debería vincularse a una versión del contrato. Cuando ese vínculo se pierde, la gestión se convierte en reconstrucción de hechos. ContratoTech se propone para conservar ese hilo **[PROP]**.

### 2.4 Tipos de contrato usados en desarrollo de software

La clasificación proviene de la práctica profesional y **no es una tipología legal obligatoria**: un contrato puede combinar modalidades y su calificación jurídica depende del caso **[P]**.

**Modalidades.** Precio fijo, tiempo y materiales, por hitos, equipo dedicado, retainer, desarrollo a medida, licenciamiento, SaaS y outsourcing. Un proyecto puede combinar varias. Lo importante no es la etiqueta, sino que la modalidad sea coherente con la madurez del alcance, la tolerancia al riesgo y la capacidad de medir el avance **[P]**.

### 2.5 Gestión de cambios, entregas, pagos y garantías

**Cambios.** Flujo: solicitud justificada; análisis de impacto en alcance, plazo, costo y riesgos; decisión de las partes facultadas; actualización versionada; comunicación y evidencia. Controles: registro único, solicitante y aprobador identificados y prohibición de ejecutar sin decisión registrada **[P]**.

**Entregas y aceptación.** La entrega pone el entregable a disposición; la aceptación decide si es conforme. Se requiere entregable versionado, criterios objetivos, evidencia, plazo de revisión, responsable, rechazo motivado y registro. La aceptación no debería depender de una impresión subjetiva ni de un silencio no regulado **[P]**.

**Pagos.** El flujo financiero se vincula al avance: anticipo, hitos y pago final contra aceptación. Controles: calendario, registro de anticipos, facturas y saldos, soporte documental, aprobación facultada y conciliación entre lo pactado, facturado y pagado. El MVP debería **registrar pagos y calcular saldos**; la conciliación detallada pago–factura se propone para la segunda iteración mediante RF-10, sin que ello implique procesar pagos **[PROP]**.

**Garantías y soporte.** La garantía cubre defectos; el mantenimiento conserva o mejora el software; el soporte atiende incidentes. Deben delimitarse cobertura, duración, tiempos y costo **[P]**.

### 2.6 Problemas frecuentes sin contrato bien definido

No hay estadísticas verificadas sobre frecuencia. Se presentan como **riesgos documentados por la práctica y la literatura técnica** **[P]**.

**Tabla 2.3.** Problemas y ejemplos

| Problema | Ejemplo | Consecuencia | Necesidad |
|---|---|---|---|
| Alcance ambiguo | “Página web moderna” sin secciones ni integraciones. | Interpretaciones divergentes. | NF-03 |
| Cambios sin control | Nueva pasarela pedida por mensajería e implementada sin cotizar. | Trabajo no pagado o cobro sorpresivo. | NF-04 |
| Entregas sin criterios | Rechazo porque la app “no se siente fluida”. | Retrabajo y disputa. | NF-05 |
| Pagos sin soporte | Anticipo sin recibo, acta ni factura. | Dificultad para conciliar y probar. | NF-06 |
| Datos sin control | App de salud recoge datos clínicos sin autorización. | Riesgo de sanción y pérdida de confianza. | NF-02, NS-02 |
| Evidencia débil | Aprobaciones en chats personales eliminados. | No se reconstruye la decisión. | NF-09 |

**Ejemplos.** Si no se define quién crea las cuentas de desarrollador y asume la revisión de las tiendas, la app puede quedar sin publicar. Si no se prevé migración ni capacitación, el software funciona pero la operación no arranca. El conflicto es de responsabilidades y evidencia.

## 3. Marco legal colombiano

### 3.1 Panorama normativo

Las disposiciones se citan solo cuando fueron verificadas en la investigación documental o en el texto oficial. Si no se pudo confirmar un artículo, se menciona la norma sin número. Todas las fuentes oficiales se consultaron el 12 de noviembre de 2026.

**Tabla 3.1.** Normas, disposiciones y relevancia

| Norma | Materia | Disposiciones verificadas | Relevancia para ContratoTech |
|---|---|---|---|
| Código Civil (Ley 84 de 1873) | Obligaciones y contratos; obra | Arts. 1495, 1502, 2053, 2054 | Contrato, validez y obra; su aplicación al software exige calificación. |
| Código de Comercio (Decreto 410 de 1971) | Contratos mercantiles | Arts. 822, 824, 845, 846, 863, 864, 867, 868, 871 | Formación, oferta, aceptación, buena fe, pena e imprevisión. |
| Ley 23 de 1982 | Derecho de autor | Arts. 2, 4, 20, 21, 27, 30 | Titularidad, obra por encargo, duración y derechos morales. |
| Decreto 1360 de 1989 | Protección del software | Arts. 1 a 3 | Asimila el software a creación literaria. |
| Ley 44 de 1993 | Derechos de autor y conexos | Arts. 1, 2, 67 | Ajusta el régimen; su art. 2 fue modificado por la Ley 1915. |
| Ley 1915 de 2018 | Reforma al derecho de autor | Arts. 1, 4, 10, 11, 37 | Presunciones y plazo de 70 años para personas jurídicas. |
| Decisión Andina 351 de 1993 | Derecho de autor andino | Art. 3 | Define programa de ordenador. |
| Ley 1581 de 2012 | Datos personales | Arts. 3, 4, 6, 8, 9, 10, 17, 23, 26 | Autorización, finalidad, derechos, seguridad y sanciones. |
| Decreto 1377 de 2013 | Reglamento de la Ley 1581 | Reglamento parcial; derogatoria parcial por el Decreto 1081 de 2015; contenido compilado en el Decreto 1074 de 2015, Cap. 25 | Autorización y aviso de privacidad; citar con la precisión de la derogatoria. |
| Ley 527 de 1999 | Mensajes de datos y comercio electrónico | Arts. 5, 6, 7, 10 a 14, 28, 29 | Valor jurídico y probatorio, firma y conservación. |
| Ley 80 de 1993 | Contratación estatal | Arts. 3, 32 | Contexto si el cliente es entidad pública. |
| Ley 603 de 2000 | Cumplimiento de derechos de autor | Arts. 1 a 3 | Informe de gestión y verificación de licencias. |

### 3.2 Derecho de autor y software

**Protección.** La Ley 23 de 1982 protege las obras científicas, literarias y artísticas y enumera de forma abierta las creaciones comprendidas (Congreso de la República de Colombia, 1982, art. 2) **[H]**. El Decreto 1360 de 1989 asimiló el software a las creaciones literarias y precisó que comprende el programa, su descripción y el material auxiliar (Presidencia de la República de Colombia, 1989, arts. 1 a 3) **[H]**. La Decisión 351 de 1993 define el programa de ordenador como creación intelectual expresada mediante lenguaje o código (Comunidad Andina, 1993, art. 3) **[H]**. La protección recae sobre la expresión, no sobre ideas o funcionalidades abstractas.

**Obra por encargo.** El artículo 20 de la Ley 23 de 1982 dispone que, en obras creadas en cumplimiento de un contrato de prestación de servicios o de trabajo, el autor es titular originario de los derechos patrimoniales y morales, pero **se presume** la transferencia de los patrimoniales al encargante o empleador, en la medida necesaria para sus actividades habituales, si el contrato consta por escrito (Congreso de la República de Colombia, 1982, art. 20) **[H]**. No es una cesión total automática: el alcance depende de lo pactado. Los derechos morales permanecen en el autor, aunque la Ley 1915 de 2018 introdujo presunciones probatorias y reglas sobre titulares derivados (Congreso de la República de Colombia, 2018, arts. 1 y 10) **[H]**.

**Duración y derechos morales.** El artículo 21 mantiene la protección durante la vida del autor y **80 años** después de su muerte (Congreso de la República de Colombia, 1982, art. 21) **[H]**. La Ley 1915 de 2018 **no redujo ese plazo general**: modificó el artículo 27 para fijar **70 años** para obras cuyo titular sea una persona jurídica (Congreso de la República de Colombia, 2018, art. 4) **[H]**, y ajustó los derechos conexos (art. 11) **[H]**. Los derechos morales son perpetuos, inalienables e irrenunciables (Congreso de la República de Colombia, 1982, art. 30) **[H]**. La Ley 603 exige que el informe de gestión incluya el estado de cumplimiento de propiedad intelectual (Congreso de la República de Colombia, 2000, art. 1) **[H]**.

**Aclaraciones clave.** (a) El software se protege por derecho de autor y la protección recae sobre la expresión, no sobre las ideas **[H]**. (b) El artículo 20 presume la transferencia de derechos patrimoniales al encargante o empleador en obras por encargo con contrato escrito, sin transferir los derechos morales **[H]**. (c) El plazo general es vida más 80 años (art. 21) y 70 años para personas jurídicas (art. 27, modificado por la Ley 1915); la Ley 1915 no redujo el plazo general **[H]**. (d) La Ley 527 de 1999 da valor jurídico y probatorio a los mensajes de datos y regula la firma electrónica y digital **[H]**. (e) La Ley 1581 de 2012 exige autorización, finalidad, seguridad y responsabilidad **[H]**. (f) La calificación del contrato —obra, servicios, suministro o combinación— depende del caso y requiere revisión jurídica **[H]**.

### 3.3 Formación, ejecución y prueba del contrato

El contrato es un acuerdo de dos o más partes para constituir, regular o extinguir una relación jurídica patrimonial (Presidencia de la República de Colombia, 1971, art. 864) **[H]**. El Código Civil lo define como el acto por el cual una parte se obliga para con otra a dar, hacer o no hacer alguna cosa (Estados Unidos de Colombia, 1873, art. 1495); para obligarse se requiere capacidad, consentimiento exento de vicios, objeto lícito y causa lícita (art. 1502) **[H]**. En materia mercantil, el derecho civil se aplica de forma supletoria (Presidencia de la República de Colombia, 1971, art. 822), y los comerciantes pueden obligarse verbalmente, por escrito o por modo inequívoco (art. 824) **[H]**. La oferta (art. 845), la irrevocabilidad (art. 846), la buena fe (art. 863), la pena (art. 867), la imprevisión (art. 868) y la ejecución de buena fe (art. 871) completan el régimen **[H]**.

La Ley 527 de 1999 no niega efectos jurídicos a la información electrónica (Congreso de la República de Colombia, 1999, art. 5); el requisito de escrito se satisface si es accesible (art. 6); el de firma, si identifica al iniciador y es confiable (art. 7) **[H]**. Los mensajes de datos son admisibles como prueba (arts. 10 y 11), su conservación exige accesibilidad y datos de origen, destino, fecha y hora (art. 12), y la oferta y aceptación pueden ser electrónicas (art. 14) **[H]**. La firma digital tiene presunción si cumple unicidad, verificación, control exclusivo y vinculación (art. 28); las entidades de certificación se acreditan (art. 29) **[H]**. La evidencia es **potencial** y depende de integridad, trazabilidad y conservación **[P]**.

### 3.4 Protección de datos personales

La Ley 1581 de 2012 define autorización, base de datos, dato personal, encargado, responsable y titular (Congreso de la República de Colombia, 2012, art. 3) **[H]**. El tratamiento se sujeta a legalidad, finalidad, libertad, veracidad, transparencia, acceso restringido, seguridad y confidencialidad (art. 4) **[H]**. Los datos sensibles tienen protección reforzada (art. 6); el titular puede conocer, actualizar, rectificar, probar la autorización, quejarse y revocar (art. 8); la autorización es previa e informada (art. 9), con excepciones (art. 10) **[H]**. El responsable garantiza derechos, conserva la autorización, informa la finalidad, protege y actualiza (art. 17); la SIC puede multar hasta 2.000 salarios mínimos, suspender o cerrar (art. 23); la transferencia internacional exige nivel adecuado o excepción (art. 26) **[H]**.

El Decreto 1377 de 2013 reglamenta parcialmente la Ley 1581 de 2012. Su ficha oficial en el Gestor Normativo de Función Pública registra que fue **derogado parcialmente por el Decreto 1081 de 2015** (Presidencia de la República de Colombia, 2013). Su contenido fue incorporado al **Decreto 1074 de 2015, Capítulo 25**, que reglamenta parcialmente la Ley 1581 de 2012; la compilación oficial de la Cancillería reproduce sus artículos, entre ellos el 2.2.2.25.1.1 y siguientes, con la anotación de origen (Presidencia de la República de Colombia, 2015a). Para el análisis se cita el Decreto 1377 con la precisión de su derogatoria parcial y se remite al Decreto 1074 de 2015 como texto compilado (Presidencia de la República de Colombia, 2015b). No se afirma que el reglamento esté íntegramente vigente ni se resuelve aquí qué disposiciones conservan fuerza aplicable; esa verificación corresponde al análisis jurídico del caso. Para ContratoTech, esto exige identificar si será responsable o encargado, qué datos trata, con qué finalidad, por cuánto tiempo y con qué medidas **[P]**.

### 3.5 Contratación pública y límites del sistema

Si el cliente es una entidad estatal, se aplica el Estatuto General de Contratación. La Ley 80 de 1993 establece los fines de la contratación estatal (Congreso de la República de Colombia, 1993b, art. 3) **[H]** y define los contratos estatales y sus tipos (art. 32) **[H]**. La calificación del contrato de software requiere revisión jurídica **[H]**. La Ley 80 se incluye **solo como contexto**; si se confirma contratación pública, el análisis deberá incorporar reglas adicionales **[PEND]** (DP-20).

ContratoTech puede registrar contratos, versiones, anexos, entregables y evidencia; recordar vencimientos; ordenar la trazabilidad entre obligación, entregable, aceptación y pago; conservar autorizaciones; y producir registros de auditoría. No puede declarar la validez de un contrato, sustituir a un abogado, garantizar la admisibilidad de una firma, certificar el cumplimiento de la Ley 1581 ni resolver controversias.

## 4. Identificación del problema

### 4.1 Situación actual

No hay información sobre cómo se gestionan hoy los contratos en una organización concreta. Sin documentos ni entrevistas, la situación actual es una **hipótesis**: es probable que se usen correo, mensajería, hojas de cálculo y carpetas compartidas **[SUP]**. Cuando la gestión es informal, el contrato, las aprobaciones, los cambios, las entregas y los pagos viven en fuentes separadas; cada una puede ser válida, pero la relación entre ellas se pierde.

### 4.2 Problemas identificados

**Tabla 4.1.** Problemas y relación con ContratoTech

| ID | Problema | Manifestación | Consecuencia | Necesidad |
|---|---|---|---|---|
| P-01 | Información dispersa | Contrato, cambios y pagos en fuentes distintas. | Pérdida de tiempo y documentos. | NF-01 |
| P-04 | Cambios sin control | Solicitudes por mensajería sin cotización. | Trabajo no pagado o cobro sorpresivo. | NF-04 |
| P-05 | Entregas sin criterios | Rechazo basado en percepciones. | Disputa sobre conformidad. | NF-05 |
| P-06 | Pagos sin soporte | Anticipos sin recibo, factura o acta. | Dificultad para conciliar. | NF-06 |
| P-08 | Garantías vencidas | Soporte sin contrato ni control de vigencia. | Costos no previstos. | NF-07 |
| P-09 | Datos sin control | Finalidades y autorizaciones no registradas. | Riesgo de sanción. | NF-02, NS-02 |
| P-10 | Evidencia débil | Aprobaciones en chats eliminados. | No se reconstruye la decisión. | NF-09 |
| P-11 | Falta de visibilidad | Nadie sabe cuántos contratos están activos o vencidos. | Decisiones tardías. | NF-11, NF-13 |

**Nota de trazabilidad.** La numeración P-xx no es continua: no existen P-02, P-03 ni P-07 en el informe de origen. Se conservan los códigos existentes para no renumerar ni romper referencias; la discontinuidad se documenta y no afecta la relación problema–necesidad.

### 4.3 Planteamiento del problema

La gestión de contratos de desarrollo de software presenta dificultades porque la información contractual, las decisiones, las entregas, los pagos y la evidencia están dispersos y no siempre vinculados a una versión verificable. Esa dispersión favorece la ambigüedad del alcance, los cambios sin control, las entregas sin criterios objetivos, los pagos sin soporte, la propiedad intelectual no documentada y la pérdida de visibilidad sobre obligaciones y vencimientos. ContratoTech se propone como un sistema web que centraliza el ciclo de vida del contrato y produce trazabilidad, sin sustituir la revisión jurídica ni la decisión de las partes **[PROP]**.

## 5. Identificación de necesidades del sistema

### 5.1 Necesidad y requisito

Una **necesidad** describe una carencia o una capacidad requerida; un **requisito**, una condición verificable para satisfacerla. “Evitar cambios sin control” es una necesidad; “registrar solicitud, impacto y decisión” es un requisito. Las necesidades se clasifican en funcionales, no funcionales, de información y de seguridad; los identificadores son preliminares y no constituyen aprobación.

**Precisión de la revisión.** Las necesidades NF y NS están redactadas como **necesidades de capacidad** (“repositorio central”, “control de acceso”), no como carencias puras. Se conservan porque permiten trazar los requisitos, pero se advierte que un requisito no debe considerarse validado solo porque “cumple” una necesidad que ya estaba formulada como solución. La validación requiere evidencia del proceso real y decisión del usuario (Anexo H).

### 5.2 Necesidades funcionales

**Tabla 5.1.** Necesidades funcionales

| ID | Necesidad | Descripción | Justificación | Actor |
|---|---|---|---|---|
| NF-01 | Repositorio central | Concentrar contrato, versiones, anexos y evidencia. | Evita dispersión y pérdida. | AC-02, AC-03, AC-04 |
| NF-02 | Formalización guiada | Crear contratos con secciones y campos obligatorios. | Reduce omisiones. | AC-02, AC-03 |
| NF-03 | Alcance estructurado | Describir módulos, entregables, exclusiones y supuestos. | Permite verificar qué se entrega. | AC-02, AC-03 |
| NF-04 | Control de cambios | Registrar solicitud, impacto, aprobación y efecto. | Evita trabajo no pactado. | AC-02, AC-03 |
| NF-05 | Entregas y aceptación | Registrar entrega, evidencia, aceptación o rechazo y plazos. | Crea evidencia y cierra el ciclo. | AC-02, AC-03 |
| NF-06 | Pagos y facturación | Registrar anticipos, pagos, facturas y saldos. | Da soporte financiero. | AC-02, AC-03 |
| NF-07 | Garantías y soporte | Controlar vigencias, cobertura y solicitudes. | Evita garantías vencidas. | AC-02, AC-03 |
| NF-08 | PI y licencias | Registrar titularidad, cesión o licencia y componentes. | Reduce riesgo de explotación. | AC-02, AC-03, AC-04 |
| NF-09 | Evidencia y trazabilidad | Registrar autor, fecha, versión y acción. | Permite probar decisiones. | AC-02, AC-03, AC-04 |
| NF-10 | Alertas | Avisar vencimientos y plazos. | Evita olvidos. | AC-02, AC-03 |
| NF-11 | Reportes | Mostrar estado, cambios, entregas y pagos. | Facilita seguimiento. | AC-01, AC-02, AC-03, AC-04 |
| NF-12 | Roles y permisos | Administrar usuarios y acceso por rol y contrato. | Protege confidencialidad. | AC-01 |
| NF-13 | Búsqueda y consulta | Encontrar contratos por criterios. | Reduce tiempo y mejora visibilidad. | AC-02, AC-03, AC-04 |
| NF-14 | Terminación y cierre | Registrar causal, obligaciones pendientes y liquidación. | Cierra formalmente el contrato. | AC-02, AC-03, AC-04 |

### 5.3 Necesidades no funcionales

**Tabla 5.2.** Necesidades no funcionales

| ID | Necesidad | Descripción | Justificación | Actor |
|---|---|---|---|---|
| NNF-01 | Seguridad | Proteger autenticación, autorización, datos y evidencia. | Confidencialidad y confianza. | AC-01 a AC-04 |
| NNF-02 | Usabilidad | Interfaz clara y flujos guiados. | Adopción por usuarios no técnicos. | AC-02, AC-03 |
| NNF-03 | Disponibilidad | Servicio disponible y recuperable. | Evita pérdida de evidencia. | AC-01 a AC-04 |
| NNF-04 | Rendimiento | Respuesta adecuada y crecimiento ordenado. | Sostiene el uso. | AC-01 a AC-04 |
| NNF-05 | Mantenibilidad | Componentes modulares, documentados y probados. | Facilita evolución. | AC-01 |
| NNF-06 | Interoperabilidad | API y exportación. | Conecta con otras herramientas. | AC-01, AC-02 |
| NNF-07 | Accesibilidad | Uso por personas con discapacidad. | Inclusión. | AC-02, AC-03 |
| NNF-08 | Cumplimiento | Ley 1581 y Ley 527; retención. | Reduce riesgo legal. | AC-01, AC-04 |
| NNF-09 | Auditabilidad | Registros completos e íntegros. | Permite prueba y control. | AC-01, AC-04 |

### 5.4 Necesidades de información

**Tabla 5.3.** Necesidades de información

| ID | Necesidad | Descripción | Justificación | Actor |
|---|---|---|---|---|
| NI-01 | Información contractual | Metadatos de partes, objeto, alcance, estado y versiones. | Consistencia y consulta. | AC-02, AC-03 |
| NI-02 | Información de partes | Identificación, representantes y contacto. | Vincula obligaciones. | AC-02, AC-03 |
| NI-03 | Información financiera | Precio, anticipos, pagos, facturas y saldos. | Control financiero. | AC-02, AC-03 |
| NI-04 | Información de PI | Titularidad, licencias y restricciones. | Explotación y cumplimiento. | AC-02, AC-03, AC-04 |
| NI-05 | Información de datos personales | Finalidades, autorizaciones, retención y medidas. | Cumplimiento de la Ley 1581. | AC-01, AC-04 |
| NI-06 | Información de evidencia | Autor, fecha, versión, acción e integridad. | Prueba y auditoría. | AC-04 |
| NI-07 | Información para decisiones | Indicadores, vencimientos y pendientes. | Gestión y transparencia. | AC-01, AC-02, AC-03 |

### 5.5 Necesidades de seguridad

**Tabla 5.4.** Necesidades de seguridad

| ID | Necesidad | Descripción | Justificación | Actor |
|---|---|---|---|---|
| NS-01 | Control de acceso | Roles, mínimo privilegio y separación de funciones. | Evita accesos indebidos. | AC-01 |
| NS-02 | Protección de datos | Autorización, finalidad, cifrado y retención. | Cumplimiento y confianza. | AC-01, AC-04 |
| NS-03 | Integridad y no repudio | Sellos de tiempo y registro del autor. | Evidencia confiable. | AC-04 |
| NS-04 | Auditoría | Registro inmutable de acciones críticas. | Detecta y prueba incidentes. | AC-01, AC-04 |
| NS-05 | Respaldos | Copias y pruebas de restauración. | Continuidad. | AC-01 |
| NS-06 | Autenticación | Credenciales seguras y sesiones controladas. | Protege cuentas. | AC-01 a AC-04 |

**Delimitación de necesidades solapadas.** NF-09 (trazabilidad del expediente) y NS-04 (auditoría de seguridad) se refieren a registros distintos: la primera conserva la historia contractual; la segunda registra acciones críticas del sistema. NNF-08 (cumplimiento normativo y retención) y NS-02 (controles técnicos de protección de datos) se complementan, pero no son equivalentes. NNF-09 (auditabilidad), NS-03 (integridad y no repudio) y NS-04 (auditoría) se refieren a propiedades distintas y deben verificarse con criterios separados (Anexo F, H-16 y H-17).

### 5.6 Verificación de la clasificación de necesidades

| Clase | Cantidad | IDs | Observación de la revisión |
|---|---|---|---|
| Funcionales | 14 | NF-01 a NF-14 | Formuladas como capacidades; se conservan y se advierte que no son requisitos. |
| No funcionales | 9 | NNF-01 a NNF-09 | Atributos de calidad; verificables solo con umbrales (varios pendientes). |
| De información | 7 | NI-01 a NI-07 | Datos necesarios; se relacionan con RF y RNF. |
| De seguridad | 6 | NS-01 a NS-06 | Controles; se solapan parcialmente con NNF y se delimitan en §5.5. |
| **Total** | **36** | — | La cifra coincide con la v0.1; no se crearon ni eliminaron necesidades. |

Las 36 necesidades tienen al menos un requisito asociado y cada RF/RNF declara una necesidad de origen (Anexo B). La clasificación se mantiene, con la precisión de que NF y NS son necesidades de capacidad y no deben confundirse con requisitos aprobados.

## 6. Requisitos del sistema

### 6.1 Naturaleza preliminar y estado de los requisitos

Los requisitos son **preliminares y propuestos**. No han sido aprobados, no sustituyen la validación con usuarios y no seleccionan tecnología. Cada criterio de aceptación es también una propuesta. La prioridad **Alta** se asocia al MVP propuesto; **Media** a una segunda iteración; **Baja** a funcionalidades futuras. Esta asociación es una recomendación, no una decisión aprobada.

Un requisito **condicionado** conserva su identificador y su enunciado, pero su criterio no puede considerarse cerrado hasta que el usuario resuelva la decisión pendiente indicada. La marca no elimina el requisito ni lo convierte en aprobado; solo impide declararlo verificable de forma definitiva. Las decisiones se registran en el Anexo G.

### 6.2 Requisitos funcionales

**Tabla 6.1.** Requisitos funcionales RF-01 a RF-14

| ID | Requisito | Prioridad | Necesidad | Criterio de aceptación |
|---|---|---|---|---|
| RF-01 | Autenticación con credenciales y sesiones controladas. | Alta | NF-12, NS-06 | Credenciales válidas acceden únicamente a las funciones del rol; credenciales inválidas muestran error genérico; la sesión expira tras un periodo de inactividad definido y probado (valor pendiente: DP-25). |
| RF-02 | Roles y permisos por módulo y contrato. | Alta | NF-12, NS-01 | Las acciones permitidas se derivan de la matriz 7.2; una acción no permitida se deniega en el servidor y se registra. La matriz está condicionada a DP-02 (administrador), DP-03 (revisor) y DP-04 (autoaprobación). |
| RF-03 | Creación de contrato desde plantilla con secciones obligatorias. | Alta | NF-02, NI-01 | No permite marcar “completo” si falta una sección obligatoria y muestra el listado de faltantes. El conjunto de secciones obligatorias se define en la plantilla (DP-05). |
| RF-04 | Registro de partes, representantes y contacto. | Alta | NF-02, NI-02 | Registra al menos dos partes con identificación y representante; valida campos obligatorios y no admite dos partes con la misma identificación en el mismo contrato. |
| RF-05 | Versionado de contrato y anexos con historial. | Alta | NF-01, NF-09 | Nueva versión con autor, fecha y motivo; la versión anterior sigue consultable y no es editable; la vigente se identifica sin ambigüedad. |
| RF-06 | Alcance y entregables estructurados. | Alta | NF-03, NI-01 | Cada entregable tiene ID, descripción, exclusiones y supuestos aplicables. La regla de criterio obligatorio se verifica en RF-07 para evitar duplicidad. |
| RF-07 | Criterios de aceptación objetivos. | Alta | NF-03, NF-05 | Cada entregable registra al menos un criterio con condición observable y método de verificación; el sistema rechaza criterios vacíos o sin método. |
| RF-08 | Cronograma e hitos con responsables. | Media | NF-03, NF-06 | Hitos con fecha y responsable; el panel muestra vencidos y próximos según una ventana configurable (valor pendiente: DP-26). |
| RF-09 | Registro de precio, anticipos, pagos y saldos. | Alta | NF-06, NI-03 | Registra el precio en la moneda del contrato y calcula el saldo; cuando el pago acumulado supera el valor pactado, advierte y exige justificación registrada (RN-07). |
| RF-10 | Registro de facturas y soportes. | Media | NF-06, NI-03 | Cada pago puede asociarse a una factura; muestra pagos sin factura y facturas sin pago. La obligatoriedad de la asociación se decide en DP-06. |
| RF-11 | Solicitud de cambio con justificación. | Alta | NF-04 | La solicitud tiene ID, solicitante, fecha, tipo (alcance, plazo, precio u otro definido en la configuración), justificación y estado “pendiente”; no modifica el contrato vigente. |
| RF-12 | Aprobación de cambios con impacto y efecto. | Alta | NF-04, NF-09 | La aprobación requiere decisión registrada de las partes facultadas (DP-01) y no puede otorgarla el mismo usuario que registró la solicitud (DP-04). El cambio aprobado genera versión y actualiza los términos afectados (alcance, plazo y/o precio); el rechazado conserva motivo; ambos con auditoría. |
| RF-13 | Registro de entrega con evidencia. | Alta | NF-05, NF-09 | La entrega se asocia al entregable y a la versión del contrato; sin evidencia no se marca “entregada”. |
| RF-14 | Aceptación o rechazo con observaciones y plazo. | Alta | NF-05, NF-09 | La aceptación exige criterios cumplidos o justificación registrada; el rechazo exige observaciones; muestra la fecha límite calculada según el plazo aplicable (DP-07) y el estado. |

**Tabla 6.2.** Requisitos funcionales RF-15 a RF-27

| ID | Requisito | Prioridad | Necesidad | Criterio de aceptación |
|---|---|---|---|---|
| RF-15 | Garantías con cobertura y vencimiento. | Media | NF-07, NF-10 | Muestra garantías vigentes y vencidas; genera alerta con la anticipación definida en DP-26. |
| RF-16 | Soporte con prioridad y nivel de servicio. | Media | NF-07 | Cada solicitud tiene estado, prioridad y fecha compromiso calculada según el nivel de servicio; reporta las que superan la fecha compromiso. |
| RF-17 | PI y licencias con titularidad y terceros. | Alta | NF-08, NI-04 | Para marcar “completo” exige (a) declaración de titularidad y (b) inventario de componentes de terceros con su licencia; si no existen terceros, exige declaración expresa de ausencia. |
| RF-18 | Datos personales con finalidad y retención. | Alta | NF-02, NI-05, NS-02 | Si se marca “trata datos personales”, exige finalidad, base de autorización, categorías de datos tratados, rol frente al tratamiento (responsable o encargado), plazo de retención y responsable identificado (DP-23). |
| RF-19 | Alertas de hitos, pagos y vencimientos. | Media | NF-10 | La alerta se genera con la anticipación configurada (DP-26) y se envía por el canal definido al rol responsable; el historial es consultable. |
| RF-20 | Reportes con filtros y exportación. | Media | NF-11, NI-07 | El reporte se construye con los filtros aplicados y permite exportación a un formato abierto declarado (DP-24); una prueba compara el total del reporte con el conjunto filtrado. |
| RF-21 | Búsqueda por texto, parte, estado y fecha. | Alta | NF-13 | Encuentra contratos por ID, parte, estado y rango de fechas; solo muestra resultados permitidos para el rol. |
| RF-22 | Auditoría de acciones críticas. | Alta | NF-09, NS-04 | Toda acción crítica (lista en DP-10) genera un registro no editable con autor, fecha, objeto y resultado; el administrador y el revisor autorizado pueden consultarlo y exportarlo. |
| RF-23 | Exportación de expediente completo. | Baja | NF-01, NF-09 | El paquete contiene documentos y metadatos en formatos declarados (DP-24) y un índice que permite abrirlo sin el sistema. |
| RF-24 | Actas con participantes y decisiones. | Media | NF-01, NF-09 | El acta se vincula al contrato y a la versión vigente; incluye fecha, participantes y decisiones. |
| RF-25 | Panel de estado y pendientes. | Alta | NF-11, NF-13 | El panel muestra, para el rol, el estado del contrato y los pendientes definidos: hitos vencidos, cambios pendientes, entregas por aceptar, pagos sin soporte y garantías por vencer. |
| RF-26 | Terminación y cierre con liquidación. | Alta | NF-14 | Solo pasa a “cerrado” con causal, fecha, liquidación registrada y obligaciones en estado definido (pendiente, en curso, cumplida o incumplida); toda obligación pendiente exige responsable y nueva fecha; genera auditoría (DP-08, DP-09). |
| RF-27 | Obligaciones de las partes con responsable y plazo. | Alta | NF-02, NI-01 | Cada obligación tiene responsable, descripción y plazo; el plazo es obligatorio salvo declaración “sin plazo” con justificación (DP-08); muestra vencidas y su estado. |

### 6.3 Requisitos no funcionales

**Tabla 6.3.** Requisitos no funcionales

| ID | Categoría | Requisito | Prioridad | Necesidad | Criterio de aceptación |
|---|---|---|---|---|---|
| RNF-01 | Seguridad | Autenticación robusta y protección de credenciales. | Alta | NNF-01, NS-06 | Revisión confirma algoritmo de hash con sal, ausencia de contraseñas en texto plano, política de intentos y bloqueo (valores en DP-25). |
| RNF-02 | Seguridad | Autorización en el servidor. | Alta | NNF-01, NS-01 | Un rol no autorizado recibe denegación aunque manipule la interfaz. |
| RNF-03 | Seguridad | Cifrado en tránsito y en reposo. | Alta | NNF-01, NS-02 | Producción exige HTTPS con versión mínima de TLS definida en la configuración de seguridad; una prueba verifica el cifrado en tránsito y en reposo de datos personales y evidencia. |
| RNF-04 | Disponibilidad | Objetivo de disponibilidad monitoreado. | Media | NNF-03 | Objetivo propuesto de 99,5 % mensual, medido con monitoreo y ventana definida; validar con el usuario (DP-13). |
| RNF-05 | Rendimiento | Tiempo de respuesta adecuado. | Media | NNF-04 | Con el volumen de referencia (DP-12), el percentil 95 de las consultas definidas como típicas es menor a 2 segundos. |
| RNF-06 | Rendimiento | Capacidad y escalabilidad. | Media | NNF-04 | Soporta el volumen de referencia sin degradación superior al 20 % respecto de la línea base medida; supuesto inicial: 500 contratos y 2.000 usuarios (DP-12). |
| RNF-07 | Usabilidad | Tareas guiadas con ayuda mínima. | Alta | NNF-02 | Un usuario nuevo completa la creación guiada de un contrato de prueba definido en el protocolo en 15 minutos o menos, con prueba de usabilidad documentada (DP-18). |
| RNF-08 | Accesibilidad | Criterios de accesibilidad en flujos críticos. | Media | NNF-07 | Cumple los criterios de accesibilidad aplicables a los flujos críticos según WCAG 2.1 AA (versión y alcance en DP-17), sin fallos críticos. |
| RNF-09 | Cumplimiento | Auditabilidad e integridad. | Alta | NNF-09, NS-04 | Ningún usuario puede modificar ni eliminar registros de auditoría; la retención se define y documenta (DP-11). |
| RNF-10 | Interoperabilidad | API documentada y formatos abiertos. | Media | NNF-06 | API documentada, autenticada y versionada, con formato definido (DP-24); exportación probada. |
| RNF-11 | Mantenibilidad | Modularidad y pruebas automatizadas. | Media | NNF-05 | Arquitectura documentada; los flujos definidos como críticos tienen pruebas automatizadas; el análisis estático no reporta hallazgos críticos. |
| RNF-12 | Cumplimiento | Protección de datos personales. | Alta | NNF-08, NS-02 | Cada tratamiento tiene finalidad, base de autorización, retención y responsable identificados. |
| RNF-13 | Disponibilidad | Respaldo y recuperación. | Alta | NNF-03, NS-05 | Prueba de restauración documentada; objetivos propuestos RPO ≤ 24 h y RTO ≤ 8 h (DP-14). |
| RNF-14 | Usabilidad | Compatibilidad. | Media | NNF-02 | Funciona en los navegadores y versiones definidos (DP-15) y en anchos de 360 px a 1920 px. |
| RNF-15 | Usabilidad | Localización. | Baja | NNF-02 | Interfaz en español con textos centralizados y formatos de fecha y moneda configurables; el alcance multilingüe se decide en DP-16. |
| RNF-16 | Seguridad | Evidencia con sello de tiempo. | Alta | NNF-09, NS-03 | Los eventos críticos registran fecha y hora con fuente sincronizada y tolerancia documentada; la integridad se verifica con hash u otro mecanismo equivalente documentado. |

### 6.4 Reglas de negocio

**Tabla 6.4.** Reglas de negocio

| ID | Regla | Requisitos relacionados |
|---|---|---|
| RN-01 | Un contrato solo puede tener una versión vigente; las anteriores se conservan. | RF-05 |
| RN-02 | Un contrato no se marca “completo” si faltan secciones obligatorias. | RF-03 |
| RN-03 | Todo entregable debe tener al menos un criterio de aceptación. | RF-06, RF-07 |
| RN-04 | Un cambio no se ejecuta sin decisión registrada de las partes facultadas (DP-01). | RF-11, RF-12 |
| RN-05 | Una entrega no se marca “entregada” sin evidencia. | RF-13 |
| RN-06 | Una aceptación exige criterios cumplidos o justificación registrada; un rechazo exige observaciones. | RF-14 |
| RN-07 | El pago acumulado no puede superar el valor pactado sin advertencia y justificación registrada. | RF-09 |
| RN-08 | Si se tratan datos personales, se exigen finalidad, base, retención y responsable identificado (DP-23). | RF-18 |
| RN-09 | El contrato no se cierra con obligaciones pendientes sin responsable y nueva fecha; la liquidación se registra. | RF-26, RF-27 |
| RN-10 | Las acciones críticas definidas en DP-10 se registran con autor, fecha, objeto y resultado. | RF-22 |
| RN-11 | El Administrador no aprueba contenido contractual ni cambios; su permiso de edición está condicionado a DP-02. | RF-02, RF-12 |
| RN-12 | El Revisor/Auditor no crea, edita ni aprueba; solo consulta y reporta mediante exportación (DP-03). | RF-02, RF-22 |

### 6.5 Priorización del MVP

**Tabla 6.5.** Alcance por iteración

| Iteración | Requisitos | Propósito |
|---|---|---|
| MVP (Alta) | RF-01 a RF-07, RF-09, RF-11 a RF-14, RF-17, RF-18, RF-21, RF-22, RF-25, RF-26, RF-27; RNF-01, RNF-02, RNF-03, RNF-07, RNF-09, RNF-12, RNF-13, RNF-16 | Núcleo de registro, alcance, cambios, aceptación, PI, datos, evidencia y acceso. |
| Segunda iteración (Media) | RF-08, RF-10, RF-15, RF-16, RF-19, RF-20, RF-24; RNF-04, RNF-05, RNF-06, RNF-08, RNF-10, RNF-11, RNF-14 | Cronograma, facturación, garantías, soporte, alertas, reportes y actas. |
| Futuro (Baja) | RF-23; RNF-15 | Exportación completa y localización avanzada. |

**Verificación de coherencia.** Se revisaron los 27 RF y los 16 RNF: cada requisito aparece exactamente en una iteración y la prioridad Alta, Media o Baja coincide con la columna correspondiente. No se detectó discrepancia entre prioridad e iteración. Las dependencias técnicas entre requisitos no se evalúan en esta fase.

El MVP no incluye procesamiento de pagos, firma certificada, integraciones ERP/CRM, inteligencia artificial ni contratación pública. Pagos, si existen, se registran y se saldan; no se procesan. La conciliación detallada pago–factura se propone para la segunda iteración (RF-10). Estas capacidades podrían evaluarse después, pero no forman parte del alcance descrito **[PROP]**. La confirmación de que el cliente sea privado y de que no se requiera firma certificada depende de DP-19, DP-20 y DP-21.

## 7. Identificación de actores

### 7.1 Actores del sistema

Se identifican cuatro actores. Los tres primeros son obligatorios según la descripción; el cuarto se propone porque la evidencia y la auditoría requieren una figura de consulta independiente **[PROP]** (DP-22).

**Tabla 7.1.** Actores y responsabilidades

| ID | Actor | Descripción | Funciones y responsabilidades | Permisos generales | Necesidades |
|---|---|---|---|---|---|
| AC-01 | Administrador | Responsable de la operación y configuración. | Gestionar usuarios, roles, plantillas y parámetros; coordinar respaldos; no aprobar contenido contractual ni sustituir revisión jurídica. | Administración completa; lectura de contratos para soporte; sin aprobación contractual. La edición de contratos está condicionada a DP-02. | NF-12, NNF-01, NNF-03, NNF-05, NS-01, NS-04, NS-05 |
| AC-02 | Cliente | Parte que encarga el desarrollo o servicio. | Definir necesidades y alcance; revisar propuestas; aceptar o rechazar; aprobar cambios; registrar pagos; solicitar soporte; validar PI y datos. | Crear, consultar y editar sus contratos; aprobar aceptaciones y cambios; consultar pagos y evidencia. La aprobación de cambios está condicionada a DP-01 y DP-04. | NF-02, NF-03, NF-05, NF-06, NF-07, NF-08, NF-11, NF-13 |
| AC-03 | Desarrollador | Parte que diseña, construye, entrega o mantiene. | Proponer alcance y entregables; registrar entregas; solicitar cambios; gestionar soporte; declarar componentes y licencias. | Crear, consultar y editar contratos asignados; registrar entregas; solicitar cambios; consultar pagos. La aprobación de cambios está condicionada a DP-01 y DP-04. | NF-03, NF-04, NF-05, NF-07, NF-08, NF-10 |
| AC-04 | Revisor/Auditor | Figura interna o externa de revisión. | Revisar contratos, evidencia y bitácora; emitir observaciones; exportar reportes; no aprobar ni modificar. | Lectura de contratos y evidencia autorizados; exportación; sin creación, edición ni aprobación. La emisión de observaciones está condicionada a DP-03. | NF-01, NF-08, NF-09, NF-11, NNF-09, NS-03, NS-04 |

**Nota sobre los actores.** AC-02 y AC-03 representan partes organizacionales, no necesariamente personas únicas. Varias personas pueden actuar bajo un mismo rol; por eso la separación de funciones debe definirse a nivel de usuario y no solo de rol (DP-04). No se crearon actores nuevos. Los perfiles de gerente de proyecto, área legal, compras, seguridad y responsable de datos que menciona la investigación no se incorporaron como actores porque el usuario no los ha confirmado; se registran como decisión pendiente (DP-23) y no como requisito inventado.

### 7.2 Matriz de permisos por módulo

Convenciones: **C** crear, **R** consultar, **E** editar, **A** aprobar, **—** sin acceso. El asterisco (*) indica una celda cuya validez depende de una decisión pendiente.

**Tabla 7.2.** Matriz de permisos

| Módulo | Administrador | Cliente | Desarrollador | Revisor/Auditor |
|---|---|---|---|---|
| Contratos y versiones | R, E* | C, R, E | C, R, E | R |
| Partes y obligaciones | R | C, R, E | C, R, E | R |
| Alcance y entregables | R | C, R, E, A* | C, R, E | R |
| Cambios | R | C, R, A* | C, R, A* | R |
| Entregas | R | R, A | C, R, E | R |
| Aceptación y rechazo | R | A, R | R | R |
| Pagos y facturación | R | C, R, E, A* | R | R |
| Garantías y soporte | R | C, R, A | C, R, E | R |
| PI y licencias | R | R, A* | C, R, E | R |
| Datos personales | R | C, R, E, A* | R | R |
| Alertas | C, R, E | R, E | R, E | R |
| Reportes | R | R | R | R* |
| Auditoría | R | R | R | R |
| Usuarios y roles | C, R, E, A | — | — | — |
| Plantillas y configuración | C, R, E, A | R | R | R |

\* Celdas condicionadas: Administrador–Contratos (DP-02); Revisor–Reportes y observaciones (DP-03); Cliente/Desarrollador–Cambios y demás aprobaciones (DP-01 y DP-04).

### 7.3 Separación de funciones

La matriz propuesta busca separar funciones entre roles, pero **no garantiza por sí sola** que una misma persona no solicite y apruebe la misma decisión. En la v0.1 se afirmaba que “la matriz evita que una sola persona solicite, apruebe y verifique”; esa afirmación se corrige porque: (a) el rol Cliente conserva C y A en alcance, pagos, PI y datos; (b) el rol Desarrollador conserva C y A en cambios; y (c) el Administrador conserva E en contratos, aunque su descripción dice “lectura para soporte”. La separación efectiva requiere definir si se aplica a usuarios o solo a roles, impedir la autoaprobación y resolver DP-02, DP-03 y DP-04. Es una recomendación de control interno **[P]**, no una obligación legal general.

## 8. Propuesta de solución

### 8.1 Principios

Cada contrato tiene un expediente con identificador y versión vigente; la trazabilidad y la evidencia prevalecen sobre la automatización; quien solicita, aprueba y verifica no debería ser la misma persona; y el sistema ordena y evidencia, pero no dictamina validez **[PROP]**.

### 8.2 Módulos

**Tabla 8.1.** Módulos y trazabilidad

| ID | Módulo | Propósito | Necesidades | Requisitos |
|---|---|---|---|---|
| M-01 | Contratos y versiones | Crear, consultar, versionar y cerrar contratos. | NF-01, NF-02, NF-09, NF-14 | RF-03, RF-05, RF-26 |
| M-02 | Partes y obligaciones | Registrar partes, representantes y deberes. | NF-02, NI-01, NI-02 | RF-04, RF-27 |
| M-03 | Alcance y aceptación | Estructurar alcance, criterios, entregas y decisiones. | NF-03, NF-05 | RF-06, RF-07, RF-13, RF-14 |
| M-04 | Cambios | Solicitar, evaluar, aprobar y registrar cambios. | NF-04, NF-09 | RF-11, RF-12 |
| M-05 | Pagos y facturación | Registrar condiciones, anticipos, pagos y facturas. | NF-06, NI-03 | RF-09, RF-10 |
| M-06 | Garantías y soporte | Controlar garantías, soporte y niveles de servicio. | NF-07 | RF-15, RF-16 |
| M-07 | PI y licencias | Registrar titularidad, licencias y restricciones. | NF-08, NI-04 | RF-17 |
| M-08 | Datos personales | Registrar finalidades, autorizaciones y retención. | NF-02, NI-05, NS-02 | RF-18 |
| M-09 | Evidencia y auditoría | Conservar bitácora, versiones y evidencia. | NF-09, NS-03, NS-04 | RF-22, RNF-09, RNF-16 |
| M-10 | Alertas | Avisar vencimientos y plazos. | NF-10 | RF-15, RF-19 |
| M-11 | Reportes y tablero | Mostrar estado, pendientes e indicadores. | NF-11, NF-13, NI-07 | RF-20, RF-21, RF-25 |
| M-12 | Administración y seguridad | Gestionar usuarios, roles, parámetros y respaldos. | NF-12, NNF-01, NS-01, NS-05, NS-06 | RF-01, RF-02, RNF-01, RNF-02, RNF-13 |

### 8.3 Flujo general de uso

1. Alta de partes y usuarios con roles.
2. Creación de un borrador desde plantilla con secciones mínimas.
3. Definición de alcance, entregables, exclusiones y criterios.
4. Revisión y formalización de la versión vigente.
5. Ejecución: entregas, evidencia, pagos, cambios y soporte.
6. Aceptación o rechazo con observaciones y plazos.
7. Cierre con causal, liquidación y obligaciones pendientes.
8. Posventa, auditoría y exportación.

### 8.4 MVP, supuestos y fuera de alcance

El MVP se concentra en registro confiable y trazabilidad. Incluye contratos y versiones, partes y obligaciones, alcance y aceptación, cambios, pagos registrados y saldos, PI, datos personales, roles, búsqueda, bitácora, panel y cierre. La segunda iteración amplía cronograma, facturación, conciliación pago–factura, garantías, soporte, alertas, reportes y actas. El futuro incluye exportación completa y localización avanzada.

Los supuestos críticos son: proyecto académico en Colombia; usuarios con competencias digitales básicas; MVP para contratos privados; revisión jurídica disponible; pagos registrados pero no procesados; sin firma certificada en el MVP; volumen inicial moderado. Ninguno está confirmado por el usuario. El detalle y su DP asociada están en el Anexo C.

Quedan fuera de alcance: emitir conceptos jurídicos, certificar firmas, procesar pagos, llevar contabilidad o nómina, alojar el software del cliente, administrar repositorios de código, resolver controversias, gestionar contratación pública en el MVP, operar en múltiples países o idiomas y generar contratos con IA sin revisión humana.

## 9. Conclusiones

### 9.1 Conclusiones respaldadas por la investigación

1. **El software se protege por derecho de autor.** La Ley 23 de 1982, el Decreto 1360 de 1989 y la Decisión Andina 351 de 1993 permiten afirmar que el programa es una creación protegida, aunque la Ley 23 no lo nombre expresamente. La protección recae sobre la expresión, no sobre las ideas.
2. **La obra por encargo exige contrato escrito y no transfiere automáticamente todos los derechos.** El artículo 20 presume la transferencia de derechos patrimoniales al encargante o empleador, en la medida necesaria para sus actividades habituales; los derechos morales permanecen en el autor.
3. **La duración general no se redujo con la Ley 1915 de 2018.** El plazo de vida más 80 años del artículo 21 se mantiene; el de 70 años del artículo 27 aplica a obras cuyo titular es una persona jurídica.
4. **Los mensajes de datos tienen valor jurídico y probatorio potencial.** La Ley 527 de 1999 permite que una plataforma produzca evidencia, pero la fuerza probatoria depende de integridad, identificación, conservación y control de acceso.
5. **El tratamiento de datos personales impone obligaciones.** La Ley 1581 de 2012 exige autorización, finalidad, seguridad y responsabilidad, y reconoce derechos al titular.
6. **La calificación del contrato de software no es única.** Puede ser obra, prestación de servicios, suministro o combinación; la decisión requiere revisión jurídica.
7. **La gestión contractual es un problema de información y evidencia.** Los vacíos de alcance, aceptación, cambios y propiedad intelectual son riesgos de práctica; no hay evidencia empírica local suficiente.

### 9.2 Recomendaciones

1. Validar el problema y el proceso actual con el usuario antes de aprobar requisitos.
2. Someter plantillas y cláusulas a revisión de un abogado antes de usarlas en un caso real.
3. Priorizar el MVP en registro, trazabilidad, cambios, aceptación y evidencia.
4. Diseñar seguridad y privacidad desde el inicio y separar solicitud, aprobación y verificación.
5. No prometer que el sistema “cumple la ley” ni que sustituye la asesoría jurídica; documentar limitaciones antes de avanzar.
6. Resolver las decisiones pendientes DP-01 a DP-26 antes de convertir los requisitos condicionados en criterios cerrados.

### 9.3 Limitaciones

El documento se basa en investigación documental y en la descripción del usuario. No hay entrevistas, documentos de entrada ni datos empíricos. No se seleccionaron tecnologías ni se diseñó la arquitectura. Las necesidades y requisitos son preliminares. Las referencias jurídicas se limitan a disposiciones verificadas; su vigencia y aplicación deben verificarse antes de usarlas en un contrato real.

### 9.4 Conclusión de la revisión

La versión 0.2 corrige errores documentales y precisa criterios, pero **no aprueba los requisitos**. Persisten 20 hallazgos pendientes de decisión y 26 decisiones registradas. El documento puede usarse como base para la revisión del usuario, no para iniciar arquitectura o desarrollo.

## 10. Referencias bibliográficas

Todas las fuentes se consultaron el 12 de noviembre de 2026. Las normas se verificaron en versiones consolidadas o institucionales. Las referencias marcadas como retiradas se conservan por trazabilidad histórica y no se presentan como vigentes.

Comunidad Andina. (1993). *Decisión 351: Régimen común sobre derecho de autor y derechos conexos*. https://www.comunidadandina.org/StaticFiles/DocOf/DEC351.pdf

Congreso de la República de Colombia. (1982). *Ley 23 de 1982, sobre derechos de autor*. https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_0023_1982.htm

Congreso de la República de Colombia. (1993a). *Ley 44 de 1993, por la cual se modifica y adiciona la Ley 23 de 1982*. http://www.secretariasenado.gov.co/senado/basedoc/ley_0044_1993.html

Congreso de la República de Colombia. (1993b). *Ley 80 de 1993, por la cual se expide el Estatuto General de Contratación de la Administración Pública*. http://www.secretariasenado.gov.co/senado/basedoc/ley_0080_1993.html

Congreso de la República de Colombia. (1999). *Ley 527 de 1999, por medio de la cual se define y reglamenta el acceso y uso de los mensajes de datos, del comercio electrónico y de las firmas digitales*. http://www.secretariasenado.gov.co/senado/basedoc/ley_0527_1999.html

Congreso de la República de Colombia. (2000). *Ley 603 de 2000, por la cual se modifica el artículo 47 de la Ley 222 de 1995*. http://www.secretariasenado.gov.co/senado/basedoc/ley_0603_2000.html

Congreso de la República de Colombia. (2012). *Ley 1581 de 2012, por la cual se dictan disposiciones generales para la protección de datos personales*. http://www.secretariasenado.gov.co/senado/basedoc/ley_1581_2012.html

Congreso de la República de Colombia. (2018). *Ley 1915 de 2018, por medio de la cual se modifica la Ley 23 de 1982*. https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1915_2018.htm

Estados Unidos de Colombia. (1873). *Ley 84 de 1873, Código Civil*. http://www.secretariasenado.gov.co/senado/basedoc/codigo_civil_pr045.html (art. 1495); http://www.secretariasenado.gov.co/senado/basedoc/codigo_civil_pr046.html (art. 1502); http://www.secretariasenado.gov.co/senado/basedoc/codigo_civil_pr063.html (arts. 2053-2054)

ISO/IEC/IEEE. (2017). *ISO/IEC/IEEE 12207:2017, Systems and software engineering — Software life cycle processes* [Norma retirada el 29 de abril de 2026]. https://www.iso.org/standard/63712.html

ISO/IEC/IEEE. (2026). *ISO/IEC/IEEE 12207:2026, Systems and software engineering — Software life cycle processes*. https://standards.ieee.org/ieee/12207/11416/

Presidencia de la República de Colombia. (1971). *Decreto 410 de 1971, Código de Comercio*. http://www.secretariasenado.gov.co/senado/basedoc/codigo_comercio_pr025.html (arts. 822-845) y http://www.secretariasenado.gov.co/senado/basedoc/codigo_comercio_pr026.html (arts. 846-871)

Presidencia de la República de Colombia. (1989). *Decreto 1360 de 1989, por el cual se reglamenta la protección del software*. https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=10575

Presidencia de la República de Colombia. (2013). *Decreto 1377 de 2013, por el cual se reglamenta parcialmente la Ley 1581 de 2012*. https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=53646

Presidencia de la República de Colombia. (2015a). *Decreto 1074 de 2015, por el cual se expide el Decreto Único Reglamentario del Sector Comercio, Industria y Turismo*. https://www.cancilleria.gov.co/sites/default/files/Normograma/docs/decreto_1074_2015_pr025.htm

Presidencia de la República de Colombia. (2015b). *Decreto 1081 de 2015* [norma que derogó parcialmente el Decreto 1377 de 2013, según la ficha oficial de Función Pública]. No se registra URL propia verificada en esta revisión.

## Anexo A. Glosario de términos

| Término | Definición de trabajo |
|---|---|
| Aceptación | Decisión de recibir un entregable por considerarlo conforme. |
| Alcance | Funcionalidades, entregables, integraciones, exclusiones y supuestos de un proyecto. |
| Condicionado | Requisito que se conserva, pero cuyo criterio no se cierra hasta resolver la decisión pendiente indicada. |
| Contrato | Acuerdo de voluntades que crea, regula o extingue obligaciones. |
| Criterio de aceptación | Condición objetiva y verificable para aceptar un entregable. |
| Dato personal | Información vinculada o asociable a una persona natural determinada o determinable. |
| Decisión pendiente (DP) | Pregunta cuya respuesta corresponde al usuario y que impide cerrar un criterio; no es una aprobación ni un requisito nuevo. |
| Derecho moral | Derecho del autor a la paternidad, integridad y otras facultades perpetuas e irrenunciables. |
| Derecho patrimonial | Derecho de explotación económica, que puede cederse o licenciarse. |
| Entregable | Resultado concreto puesto a disposición del cliente. |
| Evidencia | Registro que permite demostrar que una acción o decisión ocurrió. |
| Firma electrónica | Método electrónico que identifica al iniciador y puede ser confiable. |
| Firma digital | Firma electrónica basada en certificados y criptografía, con reglas de la Ley 527. |
| Garantía | Compromiso de corregir defectos durante un periodo y condiciones. |
| Mensaje de datos | Información generada, enviada, recibida o archivada por medios electrónicos. |
| Necesidad | Carencia o capacidad requerida que el sistema debe atender. |
| Requisito | Condición verificable para satisfacer una necesidad. |
| Requisito verificable | Requisito cuyo cumplimiento puede comprobarse con un criterio observable y medible. |
| Trazabilidad | Posibilidad de relacionar cada requisito con su necesidad de origen, su criterio y su evidencia. |

## Anexo B. Matriz de trazabilidad necesidad → requisito

Cada necesidad tiene al menos un requisito y cada requisito declara una necesidad de origen. Se verificaron las dos direcciones: la columna “Necesidad” de las tablas 6.1–6.3 cubre requisito → necesidad, y las tablas B.1–B.4 cubren necesidad → requisito. No se identificaron requisitos huérfanos ni necesidades sin cobertura.

**Tabla B.1.** Necesidades funcionales

| Necesidad | Requisitos |
|---|---|
| NF-01 | RF-05, RF-23, RF-24 |
| NF-02 | RF-03, RF-04, RF-18, RF-27 |
| NF-03 | RF-06, RF-07, RF-08 |
| NF-04 | RF-11, RF-12 |
| NF-05 | RF-07, RF-13, RF-14 |
| NF-06 | RF-08, RF-09, RF-10 |
| NF-07 | RF-15, RF-16 |
| NF-08 | RF-17 |
| NF-09 | RF-05, RF-12, RF-13, RF-14, RF-22, RF-23, RF-24 |
| NF-10 | RF-15, RF-19 |
| NF-11 | RF-20, RF-25 |
| NF-12 | RF-01, RF-02 |
| NF-13 | RF-21, RF-25 |
| NF-14 | RF-26 |

**Tabla B.2.** Necesidades no funcionales

| Necesidad | Requisitos |
|---|---|
| NNF-01 | RNF-01, RNF-02, RNF-03 |
| NNF-02 | RNF-07, RNF-14, RNF-15 |
| NNF-03 | RNF-04, RNF-13 |
| NNF-04 | RNF-05, RNF-06 |
| NNF-05 | RNF-11 |
| NNF-06 | RNF-10 |
| NNF-07 | RNF-08 |
| NNF-08 | RNF-12 |
| NNF-09 | RNF-09, RNF-16 |

**Tabla B.3.** Necesidades de información

| Necesidad | Requisitos |
|---|---|
| NI-01 | RF-03, RF-06, RF-27 |
| NI-02 | RF-04 |
| NI-03 | RF-09, RF-10 |
| NI-04 | RF-17 |
| NI-05 | RF-18 |
| NI-06 | RF-22, RF-23, RF-24 |
| NI-07 | RF-20, RF-25 |

**Tabla B.4.** Necesidades de seguridad

| Necesidad | Requisitos |
|---|---|
| NS-01 | RF-02, RNF-02 |
| NS-02 | RF-18, RNF-03, RNF-12 |
| NS-03 | RNF-16 |
| NS-04 | RF-22, RNF-09 |
| NS-05 | RNF-13 |
| NS-06 | RF-01, RNF-01 |

**Tabla B.5.** Verificación de cobertura

| Concepto | Cantidad | Resultado |
|---|---|---|
| Necesidades funcionales | 14 | Todas con al menos un RF. |
| Necesidades no funcionales | 9 | Todas con al menos un RNF. |
| Necesidades de información | 7 | Todas con al menos un RF o RNF. |
| Necesidades de seguridad | 6 | Todas con al menos un RF o RNF. |
| Requisitos funcionales | 27 | Todos declaran necesidad de origen. |
| Requisitos no funcionales | 16 | Todos declaran necesidad de origen. |
| Requisitos huérfanos | 0 | No se detectaron. |
| Referencias rotas | 0 | No se detectaron tras corregir NF-10. |

## Anexo C. Supuestos del análisis

**Tabla C.1.** Supuestos de trabajo

| ID | Supuesto | Impacto si no se cumple | Estado |
|---|---|---|---|
| AS-01 | Proyecto académico para el contexto colombiano. | Cambiarían normas y alcance. | No confirmado. |
| AS-02 | Usuarios con competencias digitales básicas. | Habría que reforzar usabilidad y capacitación. | No confirmado. |
| AS-03 | MVP para contratos privados, no públicos. | Se incorporaría la Ley 80 de 1993 y reglas adicionales. | No confirmado (DP-20). |
| AS-04 | Revisión jurídica disponible para validar plantillas. | Aumentaría el riesgo legal. | No confirmado. |
| AS-05 | Sin firma electrónica certificada en el MVP. | Cambiarían requisitos, costos y arquitectura. | No confirmado (DP-19). |
| AS-06 | Volumen inicial de 500 contratos y 2.000 usuarios. | Se recalcularían rendimiento y capacidad. | No confirmado (DP-12). |
| AS-07 | Pagos registrados, no procesados. | Procesar pagos exigiría cumplimiento e integraciones. | No confirmado (DP-21). |
| AS-08 | Sin inteligencia artificial para generar contratos. | Se añadirían requisitos de revisión, sesgos y privacidad. | No confirmado. |
| AS-09 | Sin documentos en `Documentos/entrada` ni entrevistas. | El alcance se basa solo en la descripción y la investigación. | Confirmado en la revisión. |
| AS-10 | El Revisor/Auditor es un actor propuesto, no confirmado. | Si no se requiere, se reduce el alcance de permisos y auditoría. | No confirmado (DP-22). |
| AS-11 | Los umbrales de disponibilidad, rendimiento, accesibilidad y usabilidad son propuestas del analista. | Cambiarían los criterios de aceptación y las pruebas. | No confirmado (DP-13, DP-14, DP-17, DP-18). |

## Anexo D. Preguntas pendientes para el usuario

**Tabla D.1.** Preguntas priorizadas

| ID | Pregunta | Prioridad | Por qué importa | DP relacionada |
|---|---|---|---|---|
| PD-01 | ¿Quién crea el contrato y quién lo aprueba? | Alta | Define flujo, permisos y separación de funciones. | DP-01, DP-04 |
| PD-02 | ¿Qué tipos de contrato se gestionarán en el MVP? | Alta | Determina campos, validaciones y reportes. | DP-05 |
| PD-03 | ¿Se requiere firma electrónica o digital en el MVP? | Alta | Cambia requisitos, integraciones y costos. | DP-19 |
| PD-04 | ¿Qué datos personales se tratarán y quién es responsable o encargado? | Alta | Activa obligaciones de la Ley 1581. | DP-23 |
| PD-05 | ¿El cliente puede ser una entidad pública? | Alta | Define si aplica la Ley 80 de 1993. | DP-20 |
| PD-06 | ¿Existen contratos, plantillas o actas que puedan analizarse? | Alta | Permite validar el proceso real. | DP-05 |
| PD-07 | ¿Qué volumen de contratos, usuarios y documentos se espera? | Alta | Afecta rendimiento y capacidad. | DP-12 |
| PD-08 | ¿Qué integraciones son obligatorias? | Alta | Define interoperabilidad. | DP-24 |
| PD-09 | ¿Qué reportes necesita cada actor? | Media | Evita reportes que no se usan. | DP-24 |
| PD-10 | ¿Qué plazos de aceptación y qué efecto tendrá el silencio? | Media | Define el flujo de aceptación. | DP-07 |

**Nota de identificadores.** Las preguntas PD-01 a PD-10 se conservan de la v0.1. Las decisiones DP-01 a DP-26 son nuevas y responden a hallazgos concretos de la revisión; cuando una DP amplía una PD, se indica en la tabla. No se reutiliza un mismo código con dos significados.

## Anexo E. Notas de verificación y limitaciones

1. **Documentos de entrada.** `Documentos/entrada` fue verificada y está vacía. No se analizaron contratos, plantillas, actas ni documentos internos.
2. **Entrevistas.** No se realizaron entrevistas, encuestas ni observación de procesos.
3. **Fuente jurídica.** El marco legal se apoya en `resultados/analisis/investigacion_gestion_contratos_software_v0.1.md`, que no fue modificado ni sobrescrito.
4. **Artículos y jurisprudencia.** Solo se citaron artículos verificados; cuando no se pudo verificar uno, se mencionó la norma sin número. No se verificaron estadísticas, sentencias ni doctrina.
5. **Decreto 1377 de 2013.** La ficha oficial de Función Pública registra que el Decreto 1377 de 2013 fue derogado parcialmente por el Decreto 1081 de 2015 (Presidencia de la República de Colombia, 2013). Su contenido fue incorporado al Decreto 1074 de 2015, Capítulo 25, que reglamenta parcialmente la Ley 1581 de 2012; la compilación oficial de la Cancillería reproduce sus artículos, entre ellos el 2.2.2.25.1.1 y siguientes, con la anotación “(Decreto 1377 de 2013, artículo 1o)” (Presidencia de la República de Colombia, 2015a). Para el análisis se cita el Decreto 1377 con la precisión de su derogatoria parcial y se remite al Decreto 1074 de 2015 como texto compilado (Presidencia de la República de Colombia, 2015b). No se atribuye al usuario la verificación de esta incorporación. No se verificaron aquí números de artículo del Decreto 1081 de 2015 ni fechas distintas de las registradas en las fichas consultadas. La verificación de la parte vigente y aplicable al caso concreto corresponde a la revisión jurídica.
6. **Estándares.** ISO/IEC/IEEE 12207:2017 fue retirada el 29 de abril de 2026 y reemplazada por ISO/IEC/IEEE 12207:2026. La ficha de la edición 2026 se consultó en el catálogo de IEEE SA (https://standards.ieee.org/ieee/12207/11416/); la URL de ISO que aparecía en la v0.1 corresponde a la ficha de la edición 2017 y no debe usarse para la edición 2026. Los estándares son de acceso pago; solo se consultaron fichas públicas.
7. **Calificación y asesoría.** La calificación contractual depende del caso y requiere revisión jurídica. Este documento no constituye asesoría jurídica ni reemplaza a un abogado.
8. **Aprobaciones y originales.** No se crearon registros en `resultados/aprobaciones`; no se modificaron `Documentos/entrada`, el informe del investigador ni archivos de código. La v0.1 se conservó intacta.
9. **Trazabilidad y prioridades.** Cada RF y RNF declara una necesidad de origen; cada necesidad aparece en el Anexo B. Las prioridades son propuestas del analista, no aprobación ni compromiso. La correspondencia prioridad–iteración fue verificada sin hallazgos.
10. **Alcance tecnológico y fecha.** No se seleccionaron tecnologías ni arquitectura. Documento elaborado el 12 de noviembre de 2026. La revisión no avanzó a diseño ni desarrollo.

## Anexo F. Informe de revisión y matriz de hallazgos

### F.1 Método

Se revisó el documento completo con criterios de claridad, verificabilidad, coherencia, completitud, trazabilidad, prioridad, duplicidad y supuestos no confirmados. Cada hallazgo se clasificó por severidad (Alta, Media, Baja) y por tratamiento (Corregido, Precisado, Pendiente de decisión, Sin cambio). No se añadieron funcionalidades ni actores. Las decisiones que dependen del usuario se trasladaron al Anexo G y los requisitos afectados se marcaron como condicionados.

### F.2 Resumen por severidad y tratamiento

| Severidad | Hallazgos | Corregido | Precisado | Pendiente | Sin cambio |
|---|---|---|---|---|---|
| Alta | 11 | 3 | 0 | 8 | 0 |
| Media | 27 | 2 | 14 | 11 | 0 |
| Baja | 11 | 2 | 8 | 1 | 0 |
| **Total** | **49** | **7** | **22** | **20** | **0** |

No se utilizó la categoría “Sin cambio” porque los requisitos revisados y correctos se registraron como “Sin hallazgo” (F.5).

### F.3 Resumen por tipo

| Tipo | Hallazgos |
|---|---|
| Cita, referencia o atribución | 4 |
| Contradicción | 5 |
| Incompletitud | 12 |
| Ambigüedad o redacción | 10 |
| Duplicidad o solapamiento | 4 |
| Criterio no verificable | 6 |
| Supuesto no confirmado | 4 |
| Clasificación de necesidades | 1 |
| Trazabilidad o convención | 3 |
| **Total** | **49** |

### F.4 Matriz de hallazgos

| ID | Ubicación | Tipo | Descripción | Severidad | Tratamiento | Estado final |
|---|---|---|---|---|---|---|
| H-01 | Anexo E, num. 5 | Cita/Atribución | Atribuye al usuario la incorporación del Decreto 1377 al Decreto 1074 y deja el dato en [PEND]. El usuario no lo indicó. | Alta | Corregido | Corregido con fuentes oficiales. |
| H-02 | §10, referencias ISO | Cita/Referencia | La entrada ISO 2026 usa la URL de la ficha 2017 retirada; hay dos entradas con la misma URL. | Alta | Corregido | URL IEEE SA para 2026 y nota de retiro para 2017. |
| H-03 | Tabla 3.1 | Cita/Referencia | La fila del Decreto 1377 no registra la derogatoria parcial ni la compilación. | Media | Corregido | Fila actualizada. |
| H-04 | §3.4 | Cita/Atribución | El texto remite al informe del investigador y mantiene una atribución al usuario. | Alta | Corregido | Párrafo reescrito con citas 2013, 2015a y 2015b. |
| H-05 | §7.1–§7.2 | Contradicción | AC-01 dice “lectura para soporte”, pero la matriz le da E en contratos. | Alta | Pendiente | Condicionado a DP-02. |
| H-06 | §7.1–§7.3, RN-12 | Contradicción | AC-04 y RN-12 dicen que “reporta”, pero la matriz no le da C y no hay módulo de observaciones. | Alta | Pendiente | Condicionado a DP-03. |
| H-07 | §7.3 | Contradicción | Se afirma que la matriz evita solicitar y aprobar, pero Cliente y Desarrollador conservan C y A en cambios. | Alta | Pendiente | Condicionado a DP-04. |
| H-08 | RF-12 | Incompletitud | “Partes facultadas” no se define; no se sabe si aprueba una o ambas partes. | Alta | Pendiente | Condicionado a DP-01. |
| H-09 | RF-12 | Ambigüedad | “Actualiza plazo o precio” no cubre cambios solo de alcance. | Media | Precisado | “Términos afectados (alcance, plazo y/o precio)”. |
| H-10 | RF-14, RN-06 | Contradicción | RF-14 dice “criterios o justificación”; RN-06 exige “criterios cumplidos”. | Media | Precisado | RF-14 alineado con RN-06. |
| H-11 | RF-14 | Incompletitud | El plazo de aceptación y el efecto del silencio no están definidos. | Alta | Pendiente | Condicionado a DP-07. |
| H-12 | RF-26, RN-09 | Incompletitud | El título dice “liquidación”, pero el criterio no la exige; “estado de obligaciones” es ambiguo y RN-09 exige responsable. | Alta | Pendiente | Condicionado a DP-09. |
| H-13 | RF-27 | Incompletitud | No se define si el plazo es obligatorio u opcional ni los estados de la obligación. | Media | Pendiente | Condicionado a DP-08. |
| H-14 | RF-17 | Redacción | Doble negación: “no marca completo sin A e inventario, o declaración de que no existen”. | Media | Corregido | Redacción positiva con dos condiciones. |
| H-15 | RF-06, RF-07 | Duplicidad | Ambos exigen criterio de aceptación por entregable. | Media | Precisado | RF-06 estructura; RF-07 criterio. |
| H-16 | RF-22, RNF-09, RNF-16, NS-04 | Duplicidad | Auditoría, inmutabilidad, sello de tiempo e integridad se solapan sin delimitar. | Media | Precisado | RF-22 acción; RNF-09 inmutabilidad/retención; RNF-16 sello/integridad. |
| H-17 | NF-09, NS-04, NNF-08, NS-02 | Duplicidad | Necesidades de evidencia, auditoría, cumplimiento y protección de datos se solapan. | Media | Precisado | Delimitación en §5.5. |
| H-18 | RF-01 | Criterio no verificable | “La sesión expira por inactividad” sin plazo. | Media | Pendiente | Condicionado a DP-25. |
| H-19 | RNF-01 | Criterio no verificable | “Límite de intentos” y “hashing seguro” sin parámetro. | Media | Precisado | Remite a DP-25 y exige política verificable. |
| H-20 | RF-03 | Incompletitud | No se enumeran las secciones obligatorias. | Media | Pendiente | Condicionado a DP-05. |
| H-21 | RF-04, RF-05 | Incompletitud | No evita partes duplicadas; no exige inmutabilidad de la versión anterior. | Baja | Precisado | Ambos criterios añadidos. |
| H-22 | RF-07 | Ambigüedad | “Condición y método” no tiene formato mínimo. | Baja | Precisado | Condición observable y método verificable. |
| H-23 | RF-08 | Criterio no verificable | “Próximos” sin ventana temporal. | Baja | Precisado | Ventana configurable (DP-26). |
| H-24 | RF-09, RN-07 | Ambigüedad | “Pago mayor al total” no distingue pago individual de acumulado; no se define moneda. | Media | Precisado | Pago acumulado y moneda del contrato. |
| H-25 | RF-10 | Ambigüedad | “Puede asociarse a una factura” torna opcional una relación que puede ser obligatoria. | Media | Pendiente | Condicionado a DP-06. |
| H-26 | RF-11 | Incompletitud | “Tipo” de cambio sin catálogo. | Baja | Precisado | Tipos: alcance, plazo, precio u otro configurable. |
| H-27 | RF-15, RF-19 | Duplicidad | Dos requisitos generan alertas sin delimitar responsabilidad. | Media | Precisado | RF-19 gobierna alertas; RF-15 aporta vencimiento. |
| H-28 | RF-16 | Incompletitud | El nivel de servicio no define calendario ni zona horaria. | Baja | Precisado | Fecha compromiso según nivel de servicio. |
| H-29 | RF-18, RNF-12 | Incompletitud | RF-18 no exige rol responsable/encargado ni categorías; RNF-12 sí exige responsable. | Media | Precisado | Campos añadidos y DP-23. |
| H-30 | RF-19 | Ambigüedad | “En la fecha” no dice si es el día del vencimiento o antes; el canal no se define. | Media | Pendiente | Condicionado a DP-26. |
| H-31 | RF-20 | Criterio no verificable | “Formato abierto” y “refleja los datos filtrados” no son medibles. | Media | Pendiente | Condicionado a DP-24. |
| H-32 | RF-21 | Criterio no verificable | El criterio no prueba búsqueda por estado ni por fecha. | Baja | Precisado | Criterio ampliado a ID, parte, estado y rango. |
| H-33 | RF-22 | Incompletitud | No define acciones críticas ni exige autor, fecha, objeto y resultado, aunque RN-10 sí. | Alta | Pendiente | Condicionado a DP-10. |
| H-34 | RF-23 | Criterio no verificable | “Paquete que puede abrirse sin el sistema” sin formatos ni índice. | Baja | Pendiente | Condicionado a DP-24. |
| H-35 | RF-25 | Ambigüedad | “Pendientes” y “una sola vista” no se definen. | Media | Precisado | Lista de pendientes del panel. |
| H-36 | RNF-03 | Incompletitud | No se define versión mínima de TLS ni alcance del cifrado en reposo. | Media | Precisado | HTTPS con TLS mínimo y prueba de cifrado. |
| H-37 | RNF-04, RNF-05, RNF-06 | Supuesto no confirmado | 99,5 %, p95 < 2 s, 500 contratos y 2.000 usuarios no fueron validados; “20 %” sin línea base. | Media | Pendiente | Condicionado a DP-12 y DP-13. |
| H-38 | RNF-07 | Supuesto no confirmado | 15 minutos y cinco participantes no fueron acordados. | Media | Pendiente | Condicionado a DP-18. |
| H-39 | RNF-08 | Supuesto no confirmado | WCAG 2.1 AA y “sin fallos críticos” no fueron validados. | Media | Pendiente | Condicionado a DP-17. |
| H-40 | RNF-09 | Incompletitud | La retención “documentada” no tiene plazo ni criterio. | Alta | Pendiente | Condicionado a DP-11. |
| H-41 | RNF-10 | Ambigüedad | La API no define formato, autenticación ni versionado. | Media | Pendiente | Condicionado a DP-24. |
| H-42 | RNF-11 | Ambigüedad | “Flujos críticos” y “hallazgos críticos” no se definen. | Baja | Precisado | Remisión a la definición de flujos críticos. |
| H-43 | RNF-13, RNF-14, RNF-15 | Supuesto no confirmado | RPO/RTO, “dos últimas versiones” y alcance de localización no fueron validados. | Media | Pendiente | Condicionado a DP-14, DP-15 y DP-16. |
| H-44 | RNF-16 | Ambigüedad | “Sincronizada” y “hash o equivalente” no tienen tolerancia ni mecanismo definido. | Media | Precisado | Tolerancia y mecanismo documentados. |
| H-45 | §5.2, §5.5 | Clasificación | Necesidades funcionales y de seguridad formuladas como soluciones, no como carencias. | Media | Precisado | Nota de clasificación y §5.6. |
| H-46 | Anexo B | Trazabilidad | NF-10 no incluía RF-15, que también genera alertas. | Baja | Corregido | NF-10: RF-15, RF-19. |
| H-47 | §2.5 | Contradicción | El MVP “registra y concilia”, pero la conciliación con facturas está en RF-10 (segunda iteración). | Media | Precisado | MVP registra y salda; conciliación en segunda iteración. |
| H-48 | §2.6, Tabla 2.3; §4.2 | Trazabilidad | La tabla saltaba de 2.2 a 2.4 y los códigos P-02, P-03 y P-07 no existen. | Baja | Corregido | Tabla renumerada a 2.3; P-xx se conserva y se documenta. |
| H-49 | Anexo D y Anexo G | Trazabilidad/Convención | Coexistencia de PD y DP sin regla de uso. | Baja | Precisado | Nota de identificadores y mapeo PD→DP. |

### F.5 Requisitos sin hallazgo

| ID | Resultado | Observación |
|---|---|---|
| RF-13 | Sin hallazgo | La entrega con evidencia y la aceptación (RF-14) son complementarias, no duplicadas. |
| RF-24 | Sin hallazgo | El acta se vincula a contrato y versión; no se detectó ambigüedad relevante. |
| RNF-02 | Sin hallazgo | La autorización en el servidor es verificable mediante prueba de manipulación. |
| RNF-12 | Sin hallazgo | El criterio exige finalidad, base, retención y responsable; el rol concreto se decide en DP-23. |

### F.6 Verificaciones de alcance y prioridad

| Verificación | Resultado |
|---|---|
| El MVP incluye procesamiento de pagos | No. Solo registro y saldo. |
| El MVP incluye firma certificada | No. Es supuesto y DP-19. |
| El MVP incluye integraciones ERP/CRM | No. La API es RNF-10 de segunda iteración. |
| El MVP incluye inteligencia artificial | No. |
| El MVP incluye contratación pública | No. Es contexto y DP-20. |
| Prioridad Alta coincide con MVP | Sí, para los 27 RF y 16 RNF. |
| Prioridad Media coincide con segunda iteración | Sí. |
| Prioridad Baja coincide con futuro | Sí. |

## Anexo G. Decisiones pendientes

Las DP no están respondidas ni elegidas por el analista. Cada una mantiene el requisito afectado en estado condicionado. Las opciones son ilustrativas y no agotan alternativas.

**Tabla G.1.** Decisiones pendientes priorizadas

| ID | Pregunta | Requisitos afectados | Opciones (sin elegir) | Impacto | Prioridad |
|---|---|---|---|---|---|
| DP-01 | ¿Quién aprueba un cambio y se exige una o ambas partes? | RF-12, RF-02, RN-04, Tabla 7.2 | (a) Solo Cliente; (b) Cliente y Desarrollador; (c) según tipo o monto. | Flujo, permisos y evidencia. | Alta |
| DP-02 | ¿El Administrador edita contratos o solo los lee para soporte? | AC-01, RF-02, RN-11, Tabla 7.2 | (a) Solo lectura; (b) edición de metadatos; (c) edición completa. | Confidencialidad e integridad. | Alta |
| DP-03 | ¿El Revisor/Auditor emite observaciones dentro del sistema? | AC-04, RN-12, RF-22, Tabla 7.2 | (a) Solo exporta; (b) anotaciones; (c) módulo de hallazgos. | Alcance y permisos. | Alta |
| DP-04 | ¿La separación de funciones se aplica a usuarios y prohíbe la autoaprobación? | RF-02, RF-12, RF-14, RN-04 | (a) Solo por rol; (b) usuarios distintos; (c) reglas por módulo. | Control interno. | Alta |
| DP-05 | ¿Qué secciones y campos son obligatorios en la plantilla? | RF-03, RF-06, RN-02 | (a) Mínimo legal; (b) mapa de Tabla 2.1; (c) configurable por tipo. | Validación y alcance. | Alta |
| DP-06 | ¿La asociación pago–factura es obligatoria? | RF-10, RF-09, RN-07 | (a) Obligatoria; (b) opcional con alerta; (c) por tipo de contrato. | Control financiero. | Media |
| DP-07 | ¿Qué plazo de aceptación aplica y qué efecto tiene el silencio? | RF-14, RF-19, RN-06 | (a) Plazo corto; (b) plazo largo; (c) configurable; silencio: acepta, rechaza o no produce efecto. | Flujo de aceptación. | Alta |
| DP-08 | ¿Toda obligación debe tener plazo y qué estados se usan? | RF-27, RF-26, RN-09 | (a) Siempre; (b) opcional con justificación; (c) por tipo. | Cierre y seguimiento. | Media |
| DP-09 | ¿Qué compone la liquidación y qué significa “estado de obligaciones”? | RF-26, RN-09 | (a) Liquidación mínima; (b) detallada; (c) acta externa adjunta. | Cierre contractual. | Alta |
| DP-10 | ¿Qué acciones se consideran críticas para auditoría? | RF-22, RN-10, RNF-09 | (a) Lista mínima; (b) toda escritura; (c) por módulo. | Volumen y evidencia. | Alta |
| DP-11 | ¿Qué plazo de retención aplica a evidencia, auditoría y datos personales? | RNF-09, RNF-12, RF-18 | (a) Por tipo; (b) plazo legal aplicable; (c) configurable. | Cumplimiento y capacidad. | Alta |
| DP-12 | ¿Cuál es el volumen esperado de contratos, usuarios y documentos? | RNF-05, RNF-06, AS-06 | (a) 500/2.000; (b) otro volumen; (c) piloto inicial. | Rendimiento y capacidad. | Alta |
| DP-13 | ¿Qué disponibilidad mensual se requiere? | RNF-04 | (a) 99,5 %; (b) 99 %; (c) 99,9 %. | Costos y operación. | Media |
| DP-14 | ¿Qué RPO y RTO se aceptan? | RNF-13 | (a) 24 h/8 h; (b) 4 h/2 h; (c) otro. | Respaldo y continuidad. | Media |
| DP-15 | ¿Qué navegadores y dispositivos son obligatorios? | RNF-14 | (a) Dos últimas versiones; (b) lista fija; (c) solo escritorio. | Pruebas y soporte. | Media |
| DP-16 | ¿La localización se limita a español y Colombia? | RNF-15, AS-01 | (a) Solo es-CO; (b) español con moneda configurable; (c) multi-idioma. | Alcance. | Baja |
| DP-17 | ¿Se exige WCAG 2.1 AA o una versión posterior? | RNF-08 | (a) 2.1 AA; (b) 2.2 AA; (c) no exigible en MVP. | Esfuerzo y pruebas. | Media |
| DP-18 | ¿Qué protocolo de usabilidad y criterio de éxito se usará? | RNF-07 | (a) Cinco participantes y 15 minutos; (b) otro protocolo; (c) sin prueba formal. | Validación de usabilidad. | Media |
| DP-19 | ¿Se requiere firma electrónica o digital en el MVP? | RF-12, RF-14, AS-05 | (a) Sin firma; (b) firma electrónica simple; (c) firma digital certificada. | Alcance, costo y arquitectura. | Alta |
| DP-20 | ¿El cliente puede ser una entidad pública? | AS-03, §3.5 | (a) Solo privado; (b) público; (c) ambos. | Normativa aplicable. | Alta |
| DP-21 | ¿Los pagos solo se registran o también se procesan? | RF-09, RF-10, AS-07 | (a) Registrar; (b) registrar y conciliar; (c) procesar. | Cumplimiento e integraciones. | Alta |
| DP-22 | ¿El Revisor/Auditor es un actor obligatorio? | AC-04, AS-10 | (a) Obligatorio; (b) opcional; (c) no incluir. | Permisos y auditoría. | Media |
| DP-23 | ¿ContratoTech es responsable o encargado del tratamiento y qué categorías trata? | RF-18, RNF-12, NI-05 | (a) Responsable; (b) encargado; (c) ambos según el caso. | Obligaciones de datos. | Alta |
| DP-24 | ¿Qué formatos de exportación e integraciones son obligatorios? | RF-20, RF-23, RNF-10 | (a) CSV y JSON; (b) PDF y CSV; (c) definir por integración. | Interoperabilidad. | Media |
| DP-25 | ¿Qué parámetros de sesión, intentos y TLS se adoptan? | RF-01, RNF-01, RNF-03 | (a) Valores moderados; (b) valores estrictos; (c) configurables. | Seguridad y usabilidad. | Media |
| DP-26 | ¿Con qué anticipación, canal y calendario se generan las alertas? | RF-08, RF-15, RF-19 | (a) Correo y panel; (b) solo panel; (c) configurable por evento. | Operación y seguimiento. | Media |

## Anexo H. Checklist de calidad de requisitos

### H.1 Criterios de calidad aplicados

| N.º | Criterio | Definición | Resultado | Evidencia |
|---|---|---|---|---|
| 1 | Identificador único | Cada necesidad, requisito, actor y regla tiene un código estable. | Cumple | No se renumeró; DP es un rango nuevo. |
| 2 | Necesidad de origen | Todo requisito declara una necesidad existente. | Cumple | Anexo B y columnas de las tablas 6.1–6.3. |
| 3 | Claridad | Una sola interpretación razonable. | Parcial | H-09, H-10, H-24, H-25, H-30, H-35. |
| 4 | Verificabilidad | Criterio observable y medible. | Parcial | H-18, H-19, H-23, H-31, H-32, H-34. |
| 5 | Coherencia | No contradice necesidades, reglas, actores ni otros requisitos. | Parcial | H-05 a H-08, H-10, H-47. |
| 6 | Completitud | Incluye condiciones, estados, roles, datos y excepciones. | Parcial | H-08, H-11 a H-13, H-20, H-33, H-40. |
| 7 | Prioridad | Coherente con la tabla de iteraciones. | Cumple | Verificación en §6.5 y F.6. |
| 8 | Duplicidad | No repite otro requisito sin delimitar. | Parcial | H-15, H-16, H-17, H-27. |
| 9 | Supuestos | Los valores no confirmados están marcados. | Parcial | H-37 a H-39, H-43; Anexo C. |
| 10 | Alcance | No incorpora pagos, firma, ERP/CRM, IA ni contratación pública en el MVP. | Cumple | §6.5, §8.4 y F.6. |
| 11 | Trazabilidad | Cada necesidad tiene requisito y cada requisito tiene necesidad. | Cumple tras corrección | H-46; Anexo B.5. |
| 12 | Citas | Referencias verificables y sin atribuciones falsas. | Corregido | H-01 a H-04. |
| 13 | Estado de aprobación | El documento no se declara aprobado. | Cumple | Portada, §9.4 y pie. |
| 14 | Condicionados | Las decisiones del usuario no se resuelven por el analista. | Cumple | Anexo G. |
| 15 | Sin invención | No se añadieron funcionalidades ni datos no sustentados. | Cumple | Solo se precisaron requisitos existentes. |

### H.2 Resultado por requisito

| ID | Resultado | Hallazgo | Observación |
|---|---|---|---|
| RF-01 | Pendiente | H-18 | Sesión sin plazo; DP-25. |
| RF-02 | Pendiente | H-05, H-06, H-07 | Permisos y separación; DP-02, DP-03, DP-04. |
| RF-03 | Pendiente | H-20 | Secciones obligatorias; DP-05. |
| RF-04 | Precisado | H-21 | Duplicidad de partes. |
| RF-05 | Precisado | H-21 | Inmutabilidad de versión anterior. |
| RF-06 | Precisado | H-15 | Frontera con RF-07. |
| RF-07 | Precisado | H-15, H-22 | Formato del criterio. |
| RF-08 | Precisado | H-23 | Ventana de “próximos”. |
| RF-09 | Precisado | H-24 | Pago acumulado y moneda. |
| RF-10 | Pendiente | H-25 | Asociación con factura; DP-06. |
| RF-11 | Precisado | H-26 | Catálogo de tipos. |
| RF-12 | Pendiente | H-08, H-09 | Aprobación y alcance del cambio; DP-01, DP-04. |
| RF-13 | Sin hallazgo | — | Criterio claro. |
| RF-14 | Pendiente | H-10, H-11 | Criterios y plazo; DP-07. |
| RF-15 | Pendiente | H-27 | Alerta y anticipación; DP-26. |
| RF-16 | Precisado | H-28 | Fecha compromiso. |
| RF-17 | Corregido | H-14 | Doble negación eliminada. |
| RF-18 | Precisado | H-29 | Rol y categorías; DP-23. |
| RF-19 | Pendiente | H-30 | Canal y anticipación; DP-26. |
| RF-20 | Pendiente | H-31 | Formato abierto; DP-24. |
| RF-21 | Precisado | H-32 | Búsqueda por estado y fecha. |
| RF-22 | Pendiente | H-33 | Acciones críticas; DP-10. |
| RF-23 | Pendiente | H-34 | Formatos del paquete; DP-24. |
| RF-24 | Sin hallazgo | — | Criterio claro. |
| RF-25 | Precisado | H-35 | Pendientes del panel. |
| RF-26 | Pendiente | H-12 | Liquidación y estados; DP-09. |
| RF-27 | Pendiente | H-13 | Plazo y estados; DP-08. |
| RNF-01 | Precisado | H-19 | Política de intentos; DP-25. |
| RNF-02 | Sin hallazgo | — | Criterio verificable. |
| RNF-03 | Precisado | H-36 | TLS y cifrado. |
| RNF-04 | Pendiente | H-37 | Disponibilidad; DP-13. |
| RNF-05 | Pendiente | H-37 | Volumen y p95; DP-12. |
| RNF-06 | Pendiente | H-37 | Capacidad; DP-12. |
| RNF-07 | Pendiente | H-38 | Protocolo de usabilidad; DP-18. |
| RNF-08 | Pendiente | H-39 | WCAG; DP-17. |
| RNF-09 | Pendiente | H-40 | Retención; DP-11. |
| RNF-10 | Pendiente | H-41 | API; DP-24. |
| RNF-11 | Precisado | H-42 | Flujos críticos. |
| RNF-12 | Sin hallazgo | — | Criterio suficiente. |
| RNF-13 | Pendiente | H-43 | RPO/RTO; DP-14. |
| RNF-14 | Pendiente | H-43 | Navegadores; DP-15. |
| RNF-15 | Pendiente | H-43 | Localización; DP-16. |
| RNF-16 | Precisado | H-44 | Sincronización e integridad. |

### H.3 Conteo final

| Resultado | Requisitos |
|---|---|
| Pendiente de decisión | 23 |
| Precisado | 15 |
| Corregido | 1 |
| Sin hallazgo | 4 |
| **Total** | **43** |

---

**Fin del documento. Versión 0.2 — revisada, pendiente de aprobación del usuario. No aprobada.**

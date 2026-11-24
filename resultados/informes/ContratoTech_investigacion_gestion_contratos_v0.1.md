# ContratoTech: gestión de contratos de desarrollo de software

## Investigación aplicada, análisis del problema y catálogo preliminar de necesidades, requisitos y actores

| Campo | Valor |
|---|---|
| Proyecto | ContratoTech — Gestión de contratos de desarrollo de software |
| Documento | Informe académico y catálogo preliminar |
| Versión | 0.1 — propuesta para revisión y aprobación del usuario |
| Fecha | 12 de noviembre de 2026 |
| Autor | Agente Analista |
| Estado | Propuesta v0.1, pendiente de revisión y aprobación del usuario. No aprobado. |
| Ruta | `resultados/informes/ContratoTech_investigacion_gestion_contratos_v0.1.md` |
| Fuente principal | `resultados/analisis/investigacion_gestion_contratos_software_v0.1.md` |

> **Advertencia.** Este documento es un análisis académico de requisitos. No constituye asesoría jurídica, no reemplaza la revisión de un abogado y no declara que ContratoTech cumpla una norma. Las afirmaciones jurídicas se apoyan en el informe del investigador y en las fuentes oficiales allí registradas. Las funcionalidades, prioridades y actores son propuestas preliminares que requieren aprobación expresa del usuario.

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

El documento convierte la investigación documental en un texto académico comprensible, explica el problema que ContratoTech busca atender, presenta un catálogo preliminar y trazable de necesidades, requisitos y actores, y deja explícitos los supuestos, limitaciones y preguntas pendientes. **No aprueba requisitos**, no selecciona tecnologías, no diseña la arquitectura técnica y no sustituye la revisión jurídica.

### 1.4 Alcance, método y fuentes

El análisis es documental y exploratorio. Se apoya en el informe `resultados/analisis/investigacion_gestion_contratos_software_v0.1.md`, en la descripción del proyecto y en la política `configuracion/estandares_calidad_seguridad.md`. No se realizaron entrevistas ni observación de procesos; `Documentos/entrada` está vacía. No se consultaron sentencias, doctrina ni estadísticas oficiales, por lo que las afirmaciones sobre frecuencia o impacto son riesgos de práctica, no hechos medidos.

### 1.5 Convenciones de lectura

| Marca | Significado |
|---|---|
| **[H]** | Hecho verificado en fuente oficial o en el informe del investigador. |
| **[P]** | Práctica profesional o recomendación técnica; no es norma legal. |
| **[PROP]** | Propuesta del analista, sujeta a aprobación del usuario. |
| **[SUP]** | Supuesto de trabajo. Si cambia, el análisis se revisa. |
| **[PEND]** | Dato o decisión pendiente de verificación. |

Los identificadores son estables en esta versión. Si el alcance cambia, se crearán nuevas versiones sin reutilizar identificadores con otro significado.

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

**Pagos.** El flujo financiero se vincula al avance: anticipo, hitos y pago final contra aceptación. Controles: calendario, registro de anticipos, facturas y saldos, soporte documental, aprobación facultada y conciliación entre lo pactado, facturado y pagado. El MVP debería **registrar y conciliar**, no procesar pagos **[PROP]**.

**Garantías y soporte.** La garantía cubre defectos; el mantenimiento conserva o mejora el software; el soporte atiende incidentes. Deben delimitarse cobertura, duración, tiempos y costo **[P]**.

### 2.6 Problemas frecuentes sin contrato bien definido

No hay estadísticas verificadas sobre frecuencia. Se presentan como **riesgos documentados por la práctica y la literatura técnica** **[P]**.

**Tabla 2.4.** Problemas y ejemplos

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

Las disposiciones se citan solo cuando fueron verificadas en el informe del investigador o en el texto oficial. Si no se pudo confirmar un artículo, se menciona la norma sin número. Todas las fuentes oficiales se consultaron el 12 de noviembre de 2026.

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
| Decreto 1377 de 2013 | Reglamento de la Ley 1581 | Reglamento parcial; derogatoria parcial registrada | Autorización y aviso de privacidad; verificar parte vigente. |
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

El Decreto 1377 de 2013 reglamenta la Ley 1581; su página oficial registra derogatoria parcial por el Decreto 1081 de 2015, según el informe del investigador **[H]**. No debe citarse como reglamento íntegramente vigente sin verificar la parte aplicable. La incorporación al Decreto 1074 de 2015 fue indicada por el usuario y se registra como **[PEND]** de verificación documental. Para ContratoTech, esto exige identificar si será responsable o encargado, qué datos trata, con qué finalidad, por cuánto tiempo y con qué medidas **[P]**.

### 3.5 Contratación pública y límites del sistema

Si el cliente es una entidad estatal, se aplica el Estatuto General de Contratación. La Ley 80 de 1993 establece los fines de la contratación estatal (Congreso de la República de Colombia, 1993b, art. 3) **[H]** y define los contratos estatales y sus tipos (art. 32) **[H]**. La calificación del contrato de software requiere revisión jurídica **[H]**. La Ley 80 se incluye **solo como contexto**; si se confirma contratación pública, el análisis deberá incorporar reglas adicionales **[PEND]**.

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

### 4.3 Planteamiento del problema

La gestión de contratos de desarrollo de software presenta dificultades porque la información contractual, las decisiones, las entregas, los pagos y la evidencia están dispersos y no siempre vinculados a una versión verificable. Esa dispersión favorece la ambigüedad del alcance, los cambios sin control, las entregas sin criterios objetivos, los pagos sin soporte, la propiedad intelectual no documentada y la pérdida de visibilidad sobre obligaciones y vencimientos. ContratoTech se propone como un sistema web que centraliza el ciclo de vida del contrato y produce trazabilidad, sin sustituir la revisión jurídica ni la decisión de las partes **[PROP]**.

## 5. Identificación de necesidades del sistema

### 5.1 Necesidad y requisito

Una **necesidad** describe una carencia; un **requisito**, una condición verificable para satisfacerla. “Evitar cambios sin control” es una necesidad; “registrar solicitud, impacto y decisión” es un requisito. Las necesidades se clasifican en funcionales, no funcionales, de información y de seguridad; los identificadores son preliminares y no constituyen aprobación.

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

Las 36 necesidades no son independientes: el repositorio sin trazabilidad es solo almacenamiento; la trazabilidad sin roles expone información; los roles sin seguridad no protegen nada. La propuesta debe leerse como un sistema de relaciones.

## 6. Requisitos del sistema

### 6.1 Naturaleza preliminar

Los requisitos son **preliminares y propuestos**. No han sido aprobados, no sustituyen la validación con usuarios y no seleccionan tecnología. Cada criterio de aceptación es también una propuesta. La prioridad **Alta** se asocia al MVP propuesto; **Media** a una segunda iteración; **Baja** a funcionalidades futuras. Esta asociación es una recomendación, no una decisión aprobada.

### 6.2 Requisitos funcionales

**Tabla 6.1.** Requisitos funcionales RF-01 a RF-14

| ID | Requisito | Prioridad | Necesidad | Criterio de aceptación |
|---|---|---|---|---|
| RF-01 | Autenticación con credenciales y sesiones controladas. | Alta | NF-12, NS-06 | Credenciales válidas acceden solo al panel del usuario; inválidas dan error genérico; la sesión expira por inactividad. |
| RF-02 | Roles y permisos por módulo y contrato. | Alta | NF-12, NS-01 | El rol asignado impide acciones no permitidas y el intento queda registrado. |
| RF-03 | Creación de contrato desde plantilla con secciones obligatorias. | Alta | NF-02, NI-01 | No permite marcar “completo” si falta una sección obligatoria; muestra cuáles faltan. |
| RF-04 | Registro de partes, representantes y contacto. | Alta | NF-02, NI-02 | Registra al menos dos partes con identificación y representante; valida campos obligatorios. |
| RF-05 | Versionado de contrato y anexos con historial. | Alta | NF-01, NF-09 | Nueva versión con autor, fecha y motivo; la anterior sigue consultable y la vigente se identifica. |
| RF-06 | Alcance y entregables estructurados. | Alta | NF-03, NI-01 | Cada entregable tiene ID y descripción; no se acepta un entregable sin criterio de aceptación. |
| RF-07 | Criterios de aceptación objetivos. | Alta | NF-03, NF-05 | Cada entregable registra al menos un criterio con condición y método; rechaza criterios vacíos. |
| RF-08 | Cronograma e hitos con responsables. | Media | NF-03, NF-06 | Hitos con fecha y responsable; el panel muestra vencidos y próximos. |
| RF-09 | Registro de precio, anticipos, pagos y saldos. | Alta | NF-06, NI-03 | Calcula saldo; no permite pago mayor al total sin advertencia y justificación. |
| RF-10 | Registro de facturas y soportes. | Media | NF-06, NI-03 | Cada pago puede asociarse a una factura; muestra pagos sin factura y facturas sin pago. |
| RF-11 | Solicitud de cambio con justificación. | Alta | NF-04 | La solicitud tiene ID, solicitante, fecha, tipo y estado “pendiente”; no modifica el contrato vigente. |
| RF-12 | Aprobación de cambios con impacto y efecto. | Alta | NF-04, NF-09 | Cambio aprobado genera versión y actualiza plazo o precio; rechazado conserva motivo; ambos con auditoría. |
| RF-13 | Registro de entrega con evidencia. | Alta | NF-05, NF-09 | La entrega se asocia a entregable y contrato; sin evidencia no se marca “entregada”. |
| RF-14 | Aceptación o rechazo con observaciones y plazo. | Alta | NF-05, NF-09 | La aceptación exige criterios o justificación; el rechazo exige observaciones; muestra fecha límite y estado. |

**Tabla 6.2.** Requisitos funcionales RF-15 a RF-27

| ID | Requisito | Prioridad | Necesidad | Criterio de aceptación |
|---|---|---|---|---|
| RF-15 | Garantías con cobertura y vencimiento. | Media | NF-07 | Muestra garantías vigentes y vencidas; genera alerta antes del vencimiento. |
| RF-16 | Soporte con prioridad y nivel de servicio. | Media | NF-07 | Cada solicitud tiene estado, prioridad y fecha compromiso; reporta fuera de plazo. |
| RF-17 | PI y licencias con titularidad y terceros. | Alta | NF-08, NI-04 | No marca “completo” sin declaración de titularidad e inventario de terceros, o declaración de que no existen. |
| RF-18 | Datos personales con finalidad y retención. | Alta | NF-02, NI-05, NS-02 | Si se marca “trata datos personales”, exige finalidad, base y plazo de retención. |
| RF-19 | Alertas de hitos, pagos y vencimientos. | Media | NF-10 | La alerta se genera en la fecha y se envía al rol definido; el historial es consultable. |
| RF-20 | Reportes con filtros y exportación. | Media | NF-11, NI-07 | El reporte refleja los datos filtrados y permite exportación en formato abierto. |
| RF-21 | Búsqueda por texto, parte, estado y fecha. | Alta | NF-13 | Encuentra un contrato por ID o parte; solo muestra resultados permitidos. |
| RF-22 | Auditoría de acciones críticas. | Alta | NF-09, NS-04 | Toda acción crítica genera registro no editable; el administrador puede consultarlo y exportarlo. |
| RF-23 | Exportación de expediente completo. | Baja | NF-01, NF-09 | El paquete contiene documentos y metadatos y puede abrirse sin el sistema. |
| RF-24 | Actas con participantes y decisiones. | Media | NF-01, NF-09 | El acta se vincula al contrato y a la versión vigente; incluye fecha, participantes y decisiones. |
| RF-25 | Panel de estado y pendientes. | Alta | NF-11, NF-13 | El panel muestra estado y pendientes del contrato para el rol en una sola vista. |
| RF-26 | Terminación y cierre con liquidación. | Alta | NF-14 | Solo pasa a “cerrado” con causal, fecha y estado de obligaciones; genera auditoría. |
| RF-27 | Obligaciones de las partes con responsable y plazo. | Alta | NF-02, NI-01 | Cada obligación tiene responsable, descripción y plazo; muestra vencidas y su estado. |

### 6.3 Requisitos no funcionales

**Tabla 6.3.** Requisitos no funcionales

| ID | Categoría | Requisito | Prioridad | Necesidad | Criterio de aceptación |
|---|---|---|---|---|---|
| RNF-01 | Seguridad | Autenticación robusta y protección de credenciales. | Alta | NNF-01, NS-06 | Revisión confirma hashing seguro con sal, sin contraseñas en texto plano y con límite de intentos. |
| RNF-02 | Seguridad | Autorización en el servidor. | Alta | NNF-01, NS-01 | Un rol no autorizado recibe denegación aunque manipule la interfaz. |
| RNF-03 | Seguridad | Cifrado en tránsito y en reposo. | Alta | NNF-01, NS-02 | Producción exige HTTPS y una prueba verifica cifrado de datos sensibles. |
| RNF-04 | Disponibilidad | Objetivo de disponibilidad monitoreado. | Media | NNF-03 | Objetivo propuesto de 99,5 % mensual, medido con monitoreo; validar con el usuario. |
| RNF-05 | Rendimiento | Tiempo de respuesta adecuado. | Media | NNF-04 | Con el volumen de referencia, el percentil 95 de consultas típicas es menor a 2 segundos. |
| RNF-06 | Rendimiento | Capacidad y escalabilidad. | Media | NNF-04 | Soporta el volumen de referencia sin degradación superior al 20 %; supuesto inicial: 500 contratos y 2.000 usuarios. |
| RNF-07 | Usabilidad | Tareas guiadas con ayuda mínima. | Alta | NNF-02 | Un usuario nuevo crea un contrato guiado en 15 minutos o menos, con prueba de cinco participantes. |
| RNF-08 | Accesibilidad | Criterios de accesibilidad en flujos críticos. | Media | NNF-07 | Lista basada en WCAG 2.1 AA sin fallos críticos en flujos principales. |
| RNF-09 | Cumplimiento | Auditabilidad e integridad. | Alta | NNF-09, NS-04 | Un usuario no puede modificar ni eliminar registros de auditoría; retención documentada. |
| RNF-10 | Interoperabilidad | API documentada y formatos abiertos. | Media | NNF-06 | API con documentación, autenticación y formato definido; exportación probada. |
| RNF-11 | Mantenibilidad | Modularidad y pruebas automatizadas. | Media | NNF-05 | Arquitectura documentada; flujos críticos con pruebas; análisis estático sin hallazgos críticos. |
| RNF-12 | Cumplimiento | Protección de datos personales. | Alta | NNF-08, NS-02 | Cada tratamiento tiene finalidad, base de autorización, retención y responsable identificados. |
| RNF-13 | Disponibilidad | Respaldo y recuperación. | Alta | NNF-03, NS-05 | Prueba de restauración documentada; objetivos propuestos RPO ≤ 24 h y RTO ≤ 8 h. |
| RNF-14 | Usabilidad | Compatibilidad. | Media | NNF-02 | Funciona en las dos últimas versiones de navegadores mayoritarios y de 360 px a 1920 px. |
| RNF-15 | Usabilidad | Localización. | Baja | NNF-02 | Interfaz en español, textos centralizados y formato de fecha y moneda configurable. |
| RNF-16 | Seguridad | Evidencia con sello de tiempo. | Alta | NNF-09, NS-03 | Eventos críticos registran fecha y hora sincronizada; integridad verificada con hash o equivalente. |

### 6.4 Reglas de negocio

**Tabla 6.4.** Reglas de negocio

| ID | Regla | Requisitos relacionados |
|---|---|---|
| RN-01 | Un contrato solo puede tener una versión vigente; las anteriores se conservan. | RF-05 |
| RN-02 | Un contrato no se marca “completo” si faltan secciones obligatorias. | RF-03 |
| RN-03 | Todo entregable debe tener al menos un criterio de aceptación. | RF-06, RF-07 |
| RN-04 | Un cambio no se ejecuta sin decisión registrada de las partes facultadas. | RF-11, RF-12 |
| RN-05 | Una entrega no se marca “entregada” sin evidencia. | RF-13 |
| RN-06 | Una aceptación exige criterios cumplidos o justificación; un rechazo exige observaciones. | RF-14 |
| RN-07 | El pago acumulado no puede superar el valor pactado sin advertencia y justificación. | RF-09 |
| RN-08 | Si se tratan datos personales, se exige finalidad, base y plazo de retención. | RF-18 |
| RN-09 | El contrato no se cierra con obligaciones pendientes sin registro y responsable. | RF-26, RF-27 |
| RN-10 | Las acciones críticas se registran con autor, fecha, objeto y resultado. | RF-22 |
| RN-11 | El Administrador no aprueba contenido contractual ni cambios. | RF-02, RF-12 |
| RN-12 | El Revisor/Auditor no crea, edita ni aprueba; solo consulta y reporta. | RF-02, RF-22 |

### 6.5 Priorización del MVP

**Tabla 6.5.** Alcance por iteración

| Iteración | Requisitos | Propósito |
|---|---|---|
| MVP (Alta) | RF-01 a RF-07, RF-09, RF-11 a RF-14, RF-17, RF-18, RF-21, RF-22, RF-25, RF-26, RF-27; RNF-01, RNF-02, RNF-03, RNF-07, RNF-09, RNF-12, RNF-13, RNF-16 | Núcleo de registro, alcance, cambios, aceptación, PI, datos, evidencia y acceso. |
| Segunda iteración (Media) | RF-08, RF-10, RF-15, RF-16, RF-19, RF-20, RF-24; RNF-04, RNF-05, RNF-06, RNF-08, RNF-10, RNF-11, RNF-14 | Cronograma, facturación, garantías, soporte, alertas, reportes y actas. |
| Futuro (Baja) | RF-23; RNF-15 | Exportación completa y localización avanzada. |

El MVP no incluye procesamiento de pagos, firma certificada, integraciones ERP/CRM, inteligencia artificial ni contratación pública. Estas capacidades podrían evaluarse después, pero no forman parte del alcance descrito **[PROP]**.

## 7. Identificación de actores

### 7.1 Actores del sistema

Se identifican cuatro actores. Los tres primeros son obligatorios según la descripción; el cuarto se propone porque la evidencia y la auditoría requieren una figura de consulta independiente **[PROP]**.

**Tabla 7.1.** Actores y responsabilidades

| ID | Actor | Descripción | Funciones y responsabilidades | Permisos generales | Necesidades |
|---|---|---|---|---|---|
| AC-01 | Administrador | Responsable de la operación y configuración. | Gestionar usuarios, roles, plantillas y parámetros; coordinar respaldos; no aprobar contenido contractual ni sustituir revisión jurídica. | Administración completa; lectura de contratos para soporte; sin aprobación contractual. | NF-12, NNF-01, NNF-03, NNF-05, NS-01, NS-04, NS-05 |
| AC-02 | Cliente | Parte que encarga el desarrollo o servicio. | Definir necesidades y alcance; revisar propuestas; aceptar o rechazar; aprobar cambios; registrar pagos; solicitar soporte; validar PI y datos. | Crear, consultar y editar sus contratos; aprobar aceptaciones y cambios; consultar pagos y evidencia. | NF-02, NF-03, NF-05, NF-06, NF-07, NF-08, NF-11, NF-13 |
| AC-03 | Desarrollador | Parte que diseña, construye, entrega o mantiene. | Proponer alcance y entregables; registrar entregas; solicitar cambios; gestionar soporte; declarar componentes y licencias. | Crear, consultar y editar contratos asignados; registrar entregas; solicitar cambios; consultar pagos. | NF-03, NF-04, NF-05, NF-07, NF-08, NF-10 |
| AC-04 | Revisor/Auditor | Figura interna o externa de revisión. | Revisar contratos, evidencia y bitácora; emitir observaciones; exportar reportes; no aprobar ni modificar. | Lectura de contratos y evidencia autorizados; exportación; sin creación, edición ni aprobación. | NF-01, NF-08, NF-09, NF-11, NNF-09, NS-03, NS-04 |

### 7.2 Matriz de permisos por módulo

Convenciones: **C** crear, **R** consultar, **E** editar, **A** aprobar, **—** sin acceso.

**Tabla 7.2.** Matriz de permisos

| Módulo | Administrador | Cliente | Desarrollador | Revisor/Auditor |
|---|---|---|---|---|
| Contratos y versiones | R, E | C, R, E | C, R, E | R |
| Partes y obligaciones | R | C, R, E | C, R, E | R |
| Alcance y entregables | R | C, R, E, A | C, R, E | R |
| Cambios | R | C, R, A | C, R, A | R |
| Entregas | R | R, A | C, R, E | R |
| Aceptación y rechazo | R | A, R | R | R |
| Pagos y facturación | R | C, R, E, A | R | R |
| Garantías y soporte | R | C, R, A | C, R, E | R |
| PI y licencias | R | R, A | C, R, E | R |
| Datos personales | R | C, R, E, A | R | R |
| Alertas | C, R, E | R, E | R, E | R |
| Reportes | R | R | R | R |
| Auditoría | R | R | R | R |
| Usuarios y roles | C, R, E, A | — | — | — |
| Plantillas y configuración | C, R, E, A | R | R | R |

### 7.3 Separación de funciones

La matriz evita que una sola persona solicite, apruebe y verifique la misma decisión. El Administrador no aprueba contenido contractual; el Revisor/Auditor consulta y reporta, pero no modifica. Es una recomendación de control interno **[P]**, no una obligación legal general.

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
| M-10 | Alertas | Avisar vencimientos y plazos. | NF-10 | RF-19 |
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

El MVP se concentra en registro confiable y trazabilidad. Incluye contratos y versiones, partes y obligaciones, alcance y aceptación, cambios, pagos registrados, PI, datos personales, roles, búsqueda, bitácora, panel y cierre. La segunda iteración amplía cronograma, facturación, garantías, soporte, alertas, reportes y actas. El futuro incluye exportación completa y localización avanzada.

Los supuestos críticos son: proyecto académico en Colombia; usuarios con competencias digitales básicas; MVP para contratos privados; revisión jurídica disponible; pagos registrados pero no procesados; sin firma certificada en el MVP; volumen inicial moderado. El detalle está en el Anexo C.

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

### 9.3 Limitaciones

El documento se basa en investigación documental y en la descripción del usuario. No hay entrevistas, documentos de entrada ni datos empíricos. No se seleccionaron tecnologías ni se diseñó la arquitectura. Las necesidades y requisitos son preliminares. Las referencias jurídicas se limitan a disposiciones verificadas; su vigencia y aplicación deben verificarse antes de usarlas en un contrato real.

## 10. Referencias bibliográficas

Todas las fuentes se consultaron el 12 de noviembre de 2026. Las normas se verificaron en versiones consolidadas o institucionales.

Comunidad Andina. (1993). *Decisión 351: Régimen común sobre derecho de autor y derechos conexos*. https://www.comunidadandina.org/StaticFiles/DocOf/DEC351.pdf

Congreso de la República de Colombia. (1982). *Ley 23 de 1982, sobre derechos de autor*. https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_0023_1982.htm

Congreso de la República de Colombia. (1993a). *Ley 44 de 1993, por la cual se modifica y adiciona la Ley 23 de 1982*. http://www.secretariasenado.gov.co/senado/basedoc/ley_0044_1993.html

Congreso de la República de Colombia. (1993b). *Ley 80 de 1993, por la cual se expide el Estatuto General de Contratación de la Administración Pública*. http://www.secretariasenado.gov.co/senado/basedoc/ley_0080_1993.html

Congreso de la República de Colombia. (1999). *Ley 527 de 1999, por medio de la cual se define y reglamenta el acceso y uso de los mensajes de datos, del comercio electrónico y de las firmas digitales*. http://www.secretariasenado.gov.co/senado/basedoc/ley_0527_1999.html

Congreso de la República de Colombia. (2000). *Ley 603 de 2000, por la cual se modifica el artículo 47 de la Ley 222 de 1995*. http://www.secretariasenado.gov.co/senado/basedoc/ley_0603_2000.html

Congreso de la República de Colombia. (2012). *Ley 1581 de 2012, por la cual se dictan disposiciones generales para la protección de datos personales*. http://www.secretariasenado.gov.co/senado/basedoc/ley_1581_2012.html

Congreso de la República de Colombia. (2018). *Ley 1915 de 2018, por medio de la cual se modifica la Ley 23 de 1982*. https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1915_2018.htm

Estados Unidos de Colombia. (1873). *Ley 84 de 1873, Código Civil*. http://www.secretariasenado.gov.co/senado/basedoc/codigo_civil_pr045.html (art. 1495); http://www.secretariasenado.gov.co/senado/basedoc/codigo_civil_pr046.html (art. 1502); http://www.secretariasenado.gov.co/senado/basedoc/codigo_civil_pr063.html (arts. 2053-2054)

ISO. (2026). *ISO/IEC/IEEE 12207:2026*. https://www.iso.org/standard/63712.html

ISO/IEC/IEEE. (2017). *ISO/IEC/IEEE 12207:2017, Systems and software engineering — Software life cycle processes*. https://www.iso.org/standard/63712.html


Presidencia de la República de Colombia. (1971). *Decreto 410 de 1971, Código de Comercio*. http://www.secretariasenado.gov.co/senado/basedoc/codigo_comercio_pr025.html (arts. 822-845) y http://www.secretariasenado.gov.co/senado/basedoc/codigo_comercio_pr026.html (arts. 846-871)

Presidencia de la República de Colombia. (1989). *Decreto 1360 de 1989, por el cual se reglamenta la protección del software*. https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=10575

Presidencia de la República de Colombia. (2013). *Decreto 1377 de 2013, por el cual se reglamenta parcialmente la Ley 1581 de 2012*. https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=53646


## Anexo A. Glosario de términos

| Término | Definición de trabajo |
|---|---|
| Aceptación | Decisión de recibir un entregable por considerarlo conforme. |
| Alcance | Funcionalidades, entregables, integraciones, exclusiones y supuestos de un proyecto. |
| Contrato | Acuerdo de voluntades que crea, regula o extingue obligaciones. |
| Criterio de aceptación | Condición objetiva y verificable para aceptar un entregable. |
| Dato personal | Información vinculada o asociable a una persona natural determinada o determinable. |
| Derecho moral | Derecho del autor a la paternidad, integridad y otras facultades perpetuas e irrenunciables. |
| Derecho patrimonial | Derecho de explotación económica, que puede cederse o licenciarse. |
| Entregable | Resultado concreto puesto a disposición del cliente. |
| Evidencia | Registro que permite demostrar que una acción o decisión ocurrió. |
| Firma electrónica | Método electrónico que identifica al iniciador y puede ser confiable. |
| Firma digital | Firma electrónica basada en certificados y criptografía, con reglas de la Ley 527. |
| Garantía | Compromiso de corregir defectos durante un periodo y condiciones. |
| Mensaje de datos | Información generada, enviada, recibida o archivada por medios electrónicos. |
| Necesidad | Carencia o problema que el sistema debe atender. |
| Requisito | Condición verificable para satisfacer una necesidad. |

## Anexo B. Matriz de trazabilidad necesidad → requisito

Cada necesidad tiene al menos un requisito y cada requisito declara una necesidad de origen. No se identificaron requisitos huérfanos.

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
| NF-10 | RF-19 |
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

## Anexo C. Supuestos del análisis

**Tabla C.1.** Supuestos de trabajo

| ID | Supuesto | Impacto si no se cumple |
|---|---|---|
| AS-01 | Proyecto académico para el contexto colombiano. | Cambiarían normas y alcance. |
| AS-02 | Usuarios con competencias digitales básicas. | Habría que reforzar usabilidad y capacitación. |
| AS-03 | MVP para contratos privados, no públicos. | Se incorporaría la Ley 80 de 1993 y reglas adicionales. |
| AS-04 | Revisión jurídica disponible para validar plantillas. | Aumentaría el riesgo legal. |
| AS-05 | Sin firma electrónica certificada en el MVP. | Cambiarían requisitos, costos y arquitectura. |
| AS-06 | Volumen inicial de 500 contratos y 2.000 usuarios. | Se recalcularían rendimiento y capacidad. |
| AS-07 | Pagos registrados, no procesados. | Procesar pagos exigiría cumplimiento e integraciones. |
| AS-08 | Sin inteligencia artificial para generar contratos. | Se añadirían requisitos de revisión, sesgos y privacidad. |
| AS-09 | Sin documentos en `Documentos/entrada` ni entrevistas. | El alcance se basa solo en la descripción y la investigación. |

## Anexo D. Preguntas pendientes para el usuario

**Tabla D.1.** Preguntas priorizadas

| ID | Pregunta | Prioridad | Por qué importa |
|---|---|---|---|
| PD-01 | ¿Quién crea el contrato y quién lo aprueba? | Alta | Define flujo, permisos y separación de funciones. |
| PD-02 | ¿Qué tipos de contrato se gestionarán en el MVP? | Alta | Determina campos, validaciones y reportes. |
| PD-03 | ¿Se requiere firma electrónica o digital en el MVP? | Alta | Cambia requisitos, integraciones y costos. |
| PD-04 | ¿Qué datos personales se tratarán y quién es responsable o encargado? | Alta | Activa obligaciones de la Ley 1581. |
| PD-05 | ¿El cliente puede ser una entidad pública? | Alta | Define si aplica la Ley 80 de 1993. |
| PD-06 | ¿Existen contratos, plantillas o actas que puedan analizarse? | Alta | Permite validar el proceso real. |
| PD-07 | ¿Qué volumen de contratos, usuarios y documentos se espera? | Alta | Afecta rendimiento y capacidad. |
| PD-08 | ¿Qué integraciones son obligatorias? | Alta | Define interoperabilidad. |
| PD-09 | ¿Qué reportes necesita cada actor? | Media | Evita reportes que no se usan. |
| PD-10 | ¿Qué plazos de aceptación y qué efecto tendrá el silencio? | Media | Define el flujo de aceptación. |

## Anexo E. Notas de verificación y limitaciones

1. **Documentos de entrada.** `Documentos/entrada` fue verificada y está vacía. No se analizaron contratos, plantillas, actas ni documentos internos.
2. **Entrevistas.** No se realizaron entrevistas, encuestas ni observación de procesos.
3. **Fuente jurídica.** El marco legal se apoya en `resultados/analisis/investigacion_gestion_contratos_software_v0.1.md`, que no fue modificado ni sobrescrito.
4. **Artículos y jurisprudencia.** Solo se citaron artículos verificados; cuando no se pudo verificar uno, se mencionó la norma sin número. No se verificaron estadísticas, sentencias ni doctrina.
5. **Decreto 1377 de 2013.** El informe registra derogatoria parcial por el Decreto 1081 de 2015. La incorporación al Decreto 1074 de 2015 fue indicada por el usuario y queda como **[PEND]**.
6. **Estándares.** ISO/IEC/IEEE 12207:2017 fue retirado el 29 de abril de 2026 y reemplazado por ISO/IEC/IEEE 12207:2026. Los estándares son de acceso pago; solo se consultaron fichas públicas.
7. **Calificación y asesoría.** La calificación contractual depende del caso y requiere revisión jurídica. Este documento no constituye asesoría jurídica ni reemplaza a un abogado.
8. **Aprobaciones y originales.** No se crearon registros en `resultados/aprobaciones`; no se modificaron `Documentos/entrada`, el informe del investigador ni archivos de código.
9. **Trazabilidad y prioridades.** Cada RF y RNF declara una necesidad de origen; cada necesidad aparece en el Anexo B. Las prioridades son propuestas del analista, no aprobación ni compromiso.
10. **Alcance tecnológico y fecha.** No se seleccionaron tecnologías ni arquitectura. Documento elaborado el 12 de noviembre de 2026.

---

**Fin del documento. Versión 0.1 — propuesta para revisión y aprobación del usuario. No aprobado.**





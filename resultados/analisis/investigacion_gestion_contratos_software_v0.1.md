# Investigación documental sobre la gestión de contratos de desarrollo de software en Colombia

**Proyecto:** ContratoTech  
**Documento:** Investigación documental preliminar  
**Versión:** 0.1 (borrador para revisión)  
**Fecha de elaboración:** 12 de noviembre de 2026  
**Elaborado por:** Agente Investigador  
**Estado:** preliminar, pendiente de validación por el usuario  
**Ruta:** `resultados/analisis/investigacion_gestion_contratos_software_v0.1.md`

> **Advertencia.** Este documento es un insumo académico y de investigación para la definición del proyecto. No constituye asesoría jurídica ni reemplaza la revisión de un abogado habilitado. Las normas se verificaron en fuentes oficiales o institucionales el 12 de noviembre de 2026; su vigencia y aplicación al caso concreto deben confirmarse antes de tomar decisiones contractuales.

## 1. Objetivo de la investigación

### 1.1 Objetivo general

Investigar y analizar la información documental disponible sobre la gestión de contratos de desarrollo de software en Colombia, con el fin de comprender el problema, el contexto normativo, los actores, los procesos y las restricciones que deben considerarse antes de definir los requisitos y diseñar una solución para el proyecto ContratoTech.

### 1.2 Objetivos específicos

1. Identificar el marco jurídico colombiano aplicable a la creación, contratación, explotación y protección del software.
2. Reconocer las reglas contractuales y probatorias relevantes para la formación, ejecución, modificación y terminación de contratos de software.
3. Identificar obligaciones asociadas al tratamiento de datos personales y a la contratación pública que puedan incidir en el proyecto.
4. Contrastar el marco legal con estándares técnicos y buenas prácticas de ingeniería de software y gestión de proyectos.
5. Detectar vacíos, contradicciones, riesgos y datos faltantes que impidan avanzar con información completa.
6. Formular preguntas y recomendaciones para la siguiente fase de levantamiento de requisitos.

### 1.3 Preguntas de investigación

- ¿Qué normas regulan la propiedad intelectual del software en Colombia y qué debe preverse en un contrato de desarrollo?
- ¿Cómo se forman, interpretan y prueban los contratos de software en el régimen civil y mercantil colombiano?
- ¿Qué obligaciones surgen cuando el software trata datos personales o cuando el cliente es una entidad pública?
- ¿Qué prácticas contractuales y técnicas reducen la ambigüedad, el retrabajo y los conflictos?
- ¿Qué información falta para definir el alcance de ContratoTech sin inventar necesidades?

### 1.4 Alcance y método

La investigación es **documental y exploratoria**. Se consultaron fuentes normativas oficiales o institucionales (Secretaría del Senado, Función Pública, Cancillería, Comunidad Andina), estándares internacionales y páginas de organismos emisores. No se realizaron entrevistas, encuestas ni observación de procesos reales. Tampoco se dispone de documentos internos del proyecto: las carpetas Documentos/entrada, Documentos/referencias y Documentos/procesados no contienen archivos.

Cada dato jurídico se contrastó, cuando fue posible, con el texto publicado por una fuente oficial. Se registró la fecha de consulta y se dejaron como **NO VERIFICADOS** los aspectos que no pudieron confirmarse. Las afirmaciones sobre el proyecto, sus usuarios o sus futuras funcionalidades se presentan como **hipótesis o recomendaciones**, no como hechos.

**Limitaciones principales:** no hay contexto de negocio suministrado por el usuario; no se consultaron sentencias ni doctrina por no contar con fuentes verificables en esta sesión; el texto completo de algunas normas pagas o extensas no pudo revisarse artículo por artículo; y varias normas colombianas se consultaron en compilaciones que pueden estar desactualizadas, por lo que se priorizaron las versiones consolidadas más recientes.

### 1.5 Definiciones de trabajo

- **Software o programa de computador:** conjunto de instrucciones expresadas en lenguaje natural o codificado que permite a un computador ejecutar una función (Comunidad Andina, 1993, art. 3; Presidencia de la República de Colombia, 1989, art. 3).
- **Contrato de desarrollo de software:** acuerdo de voluntades por el cual una parte se obliga a diseñar, construir, adaptar o entregar un producto de software y otra a pagar un precio, con independencia de la denominación que las partes le den.
- **Obra por encargo:** obra creada en cumplimiento de un contrato de prestación de servicios o de trabajo; el autor conserva la titularidad originaria de los derechos morales y patrimoniales, pero se presume la transferencia de los patrimoniales al encargante o empleador si el contrato consta por escrito y en la medida necesaria para sus actividades habituales (Congreso de la República de Colombia, 1982, art. 20).
- **Datos personales:** información vinculada o asociable a personas naturales determinadas o determinables (Congreso de la República de Colombia, 2012, art. 3).

## 2. Información encontrada

### 2.1 Contexto del problema

El software es un bien intangible, dinámico y dependiente de contexto. Su desarrollo rara vez produce un resultado completamente predecible al inicio: los requisitos cambian, aparecen dependencias técnicas, se descubre deuda técnica y la calidad se manifiesta durante la operación. Esta característica estructural explica por qué los contratos que describen el software como una simple "entrega" suelen generar conflictos cuando el resultado no coincide con expectativas no documentadas.

Del análisis normativo y técnico realizado se desprenden presiones recurrentes:

1. **Ambigüedad de alcance.** Si el contrato no define funcionalidades, criterios de aceptación, exclusiones y supuestos, el cliente y el proveedor pueden interpretar de forma distinta el mismo entregable.
2. **Gestión de cambios.** Los cambios de alcance, plazo o precio requieren un procedimiento verificable; de lo contrario, se ejecutan sin evidencia y se discuten al final.
3. **Titularidad y licenciamiento.** La ley presume ciertas transferencias, pero no sustituye la negociación de derechos, licencias, reutilización de componentes y software de terceros.
4. **Evidencia y trazabilidad.** La aceptación, las observaciones, las correcciones y las aprobaciones deben poder probarse; un correo o un mensaje de datos puede tener valor jurídico, pero su conservación y autenticidad deben gestionarse.
5. **Datos personales y seguridad.** Cuando el software trata información de personas, aparecen obligaciones de autorización, finalidad, seguridad y responsabilidad.
6. **Contratación pública.** Si el cliente es una entidad estatal, se suman reglas de transparencia, selección, ejecución y responsabilidad que cambian el diseño del proceso contractual.

Estas presiones no prueban por sí solas la existencia de un mercado específico ni justifican cifras de mercado. **No se verificaron estadísticas oficiales** sobre accidentalidad contractual, litigios o adopción de herramientas; por tanto, este documento no presenta datos cuantitativos. Cualquier cifra que se incorpore en fases posteriores deberá provenir de una fuente verificable y citarse con su metodología.

### 2.2 Marco normativo colombiano

La Tabla 1 resume las normas identificadas y su relación con la gestión de contratos de software.

**Tabla 1.** Normas relevantes y aporte al proyecto

| Norma | Materia principal | Artículos o apartados relevantes | Relevancia para ContratoTech |
|---|---|---|---|
| Ley 23 de 1982 | Derecho de autor | Arts. 2, 4, 20, 21, 27, 30 | Titularidad, obra por encargo, duración, derechos morales |
| Decreto 1360 de 1989 | Protección del software | Arts. 1 a 3 | Reconoce el software como creación literaria y define sus elementos |
| Decisión Andina 351 de 1993 | Derecho de autor andino | Art. 3 | Define programa de ordenador y armoniza la protección regional |
| Ley 44 de 1993 | Derechos de autor y conexos | Arts. 1, 2 y 67 | Ajustes al régimen de autores y derechos conexos |
| Ley 1915 de 2018 | Reforma al derecho de autor | Arts. 1, 4, 10, 11 y 37 | Presunciones, plazo de personas jurídicas, titulares derivados |
| Código Civil | Obligaciones y contratos | Arts. 1495, 1502, 2053, 2054 | Definición, requisitos y contrato de obra |
| Código de Comercio | Actos y contratos mercantiles | Arts. 822, 824, 845, 846, 863, 864, 867, 868, 871 | Formación, oferta, aceptación, pena, imprevisión, buena fe |
| Ley 527 de 1999 | Mensajes de datos y comercio electrónico | Arts. 5, 6, 7, 10 a 14, 28 y 29 | Contratación electrónica, firma, prueba y conservación |
| Ley 1581 de 2012 | Protección de datos personales | Arts. 3, 4, 6, 8, 9, 10, 17, 23 y 26 | Tratamiento, autorización, derechos, deberes y sanciones |
| Decreto 1377 de 2013 | Reglamentación de la Ley 1581 | Reglamento parcial | Autorización y aviso de privacidad; derogado parcialmente |
| Ley 80 de 1993 | Contratación estatal | Arts. 3 y 32 | Fines y tipología de contratos estatales |
| Ley 603 de 2000 | Cumplimiento de derechos de autor | Arts. 1 a 3 | Informe de gestión sobre propiedad intelectual en sociedades |

*Fuente: elaboración propia a partir de las normas citadas en el apartado 9.*

#### 2.2.1 Derecho de autor y protección del software

La Ley 23 de 1982 protege las obras científicas, literarias y artísticas y enumera, de forma abierta, las creaciones comprendidas (Congreso de la República de Colombia, 1982, art. 2). El texto legal no menciona expresamente el software. Esa omisión no dejó al software sin protección: el Decreto 1360 de 1989 lo asimiló a las creaciones literarias y precisó que comprende el programa, su descripción y el material auxiliar (Presidencia de la República de Colombia, 1989, arts. 1 a 3). En el ámbito andino, la Decisión 351 de 1993 define el programa de ordenador como una creación intelectual expresada mediante un lenguaje o código que permite ejecutar funciones (Comunidad Andina, 1993, art. 3).

La consecuencia práctica es que el software se protege por derecho de autor y que la protección recae sobre la expresión, no sobre las ideas o funcionalidades abstractas. Para el contrato, esto implica distinguir entre:

- el **código fuente y el código objeto**;
- la **documentación** y los materiales auxiliares;
- los **componentes de terceros** y las licencias que los rigen;
- los **datos** del cliente, que pueden tener protección propia o estar sujetos a la Ley 1581;
- las **marcas, nombres comerciales y secretos empresariales**, que se rigen por otras normas.

El artículo 20 de la Ley 23 de 1982 es central para el proyecto. En obras creadas en cumplimiento de un contrato de prestación de servicios o de trabajo, el autor es titular originario de los derechos patrimoniales y morales; sin embargo, **se presume** que los derechos patrimoniales fueron transferidos al encargante o al empleador, en la medida necesaria para el ejercicio de sus actividades habituales. La presunción exige que el contrato conste por escrito (Congreso de la República de Colombia, 1982, art. 20). Esta regla no equivale a una cesión total automática: el alcance de la transferencia depende de la actividad habitual del encargante y de lo pactado. Además, los derechos morales permanecen en el autor, aunque la Ley 1915 de 2018 introdujo presunciones probatorias y reglas sobre titulares derivados (Congreso de la República de Colombia, 2018, arts. 1 y 10).

Sobre la duración, existe una confusión frecuente que conviene despejar. El artículo 21 de la Ley 23 de 1982 mantiene la protección durante la vida del autor y **ochenta (80) años** después de su muerte; en obras en colaboración, desde la muerte del último coautor (Congreso de la República de Colombia, 1982, art. 21). La Ley 1915 de 2018 no redujo ese plazo: modificó el artículo 27 para fijar en **70 años** el plazo de las obras cuyo titular del derecho de autor sea una persona jurídica, contados desde la primera publicación autorizada o, si esta no existe dentro de los 50 años siguientes a la creación, desde la creación (Congreso de la República de Colombia, 2018, art. 4). También modificó el artículo 2 de la Ley 44 de 1993 para fijar la duración de los derechos conexos: vida más 80 años para personas naturales y 70 años para personas jurídicas (Congreso de la República de Colombia, 2018, art. 11).

La duración es relevante, pero lo decisivo es quién puede explotar el software y bajo qué modalidad.

Los derechos morales son perpetuos, inalienables e irrenunciables (Congreso de la República de Colombia, 1982, art. 30). Esto plantea un límite a cláusulas que pretendan impedir toda mención del autor o autorizar cualquier deformación sin consecuencias. En la práctica, el contrato puede regular el ejercicio de la paternidad (por ejemplo, créditos en la interfaz o en la documentación) y las modificaciones permitidas, pero no puede privar al autor de sus derechos morales.

#### 2.2.2 Formación, ejecución y prueba del contrato

El contrato es un acuerdo de dos o más partes para constituir, regular o extinguir una relación jurídica patrimonial (Presidencia de la República de Colombia, 1971, art. 864). El Código Civil define el contrato o convención como el acto por el cual una parte se obliga para con otra a dar, hacer o no hacer alguna cosa (Estados Unidos de Colombia, 1873, art. 1495). Para obligarse se requiere capacidad legal, consentimiento exento de vicios, objeto lícito y causa lícita (art. 1502). En materia mercantil, los principios del derecho civil se aplican de forma supletoria, salvo regla especial (Presidencia de la República de Colombia, 1971, art. 822), y los comerciantes pueden obligarse verbalmente, por escrito o por cualquier modo inequívoco; cuando la ley exige solemnidad, el negocio no se forma hasta cumplirla (art. 824).

La oferta debe contener los elementos esenciales del negocio y comunicarse al destinatario (Presidencia de la República de Colombia, 1971, art. 845). Una vez comunicada, la propuesta es irrevocable y su revocación puede generar indemnización (art. 846). Las partes deben proceder de buena fe exenta de culpa en el período precontractual (art. 863), y el contrato se celebra, salvo estipulación en contrario, en el lugar de residencia del proponente y cuando este recibe la aceptación (art. 864).

Para el software, la consecuencia es directa: **la claridad de la oferta y de la aceptación define el alcance obligacional**. Un correo con una propuesta incompleta, una cotización sin supuestos o una aceptación verbal pueden producir un contrato, pero de contenido incierto. Por eso conviene que la oferta identifique entregables, criterios de aceptación, cronograma, precio, supuestos, exclusiones y responsabilidades.

El Código Civil regula la confección de una obra material y la determinación del precio cuando este no se fija (Estados Unidos de Colombia, 1873, arts. 2053 y 2054); su aplicación al software exige calificación jurídica. La calificación exacta de un contrato de software —obra, prestación de servicios, suministro o una combinación— depende de su contenido y requiere análisis jurídico. Esa calificación incide en obligaciones, riesgos y terminación.

Dos instituciones protegen la ejecución frente a desequilibrios. La cláusula penal permite pactar una prestación para el caso de incumplimiento o mora; si la obligación principal está determinada en dinero, la pena no puede superar su monto, y si no lo está, el juez puede reducirla cuando sea manifiestamente excesiva (Presidencia de la República de Colombia, 1971, art. 867). La revisión por circunstancias extraordinarias, imprevistas o imprevisibles permite pedir ajustes o terminación en contratos de ejecución sucesiva, periódica o diferida, salvo contratos aleatorios o de ejecución instantánea (art. 868). Los contratos deben celebrarse y ejecutarse de buena fe y obligan no solo a lo pactado, sino a lo que corresponda a su naturaleza, la ley, la costumbre o la equidad (art. 871).

La Ley 527 de 1999 aporta el régimen de los mensajes de datos. No se niegan efectos jurídicos, validez ni fuerza obligatoria a la información por estar en forma electrónica (Congreso de la República de Colombia, 1999, art. 5). El requisito de escrito se satisface si la información es accesible para consulta posterior (art. 6); el de firma, si se usa un método que identifique al iniciador y sea confiable y apropiado (art. 7). Los mensajes de datos son admisibles como prueba y se valoran según la sana crítica, la confiabilidad del sistema de generación, archivo, conservación e identificación del iniciador (arts. 10 y 11). Su conservación exige accesibilidad, formato fiel y conservación de la información que permita identificar origen, destino, fecha y hora (art. 12). La oferta y la aceptación pueden expresarse por mensaje de datos (art. 14).

Estas reglas son relevantes para un sistema de gestión contractual porque permiten que la plataforma produzca evidencia con valor probatorio potencial, siempre que garantice integridad, trazabilidad, control de acceso, sellos de tiempo y conservación. La tecnología por sí sola no crea autenticidad: la gobernanza de la evidencia sí.

La firma digital tiene reglas específicas: cuando se fija en un mensaje de datos se presume que el suscriptor quería acreditar el mensaje y vincularse con su contenido, y su uso tiene la misma fuerza que la firma manuscrita si cumple atributos de unicidad, verificación, control exclusivo y vinculación con la información (art. 28). Las entidades de certificación deben cumplir requisitos y acreditarse (art. 29).

#### 2.2.3 Protección de datos personales

La Ley 1581 de 2012 regula el tratamiento de datos personales. Define autorización, base de datos, dato personal, encargado, responsable y titular (Congreso de la República de Colombia, 2012, art. 3). El tratamiento debe sujetarse a principios de legalidad, finalidad, libertad, veracidad, transparencia, acceso y circulación restringida, seguridad y confidencialidad (art. 4). Los datos sensibles tienen protección reforzada y su tratamiento está prohibido salvo excepciones legales (art. 6). El titular tiene derechos a conocer, actualizar, rectificar, solicitar prueba de la autorización, ser informado, presentar quejas y revocar la autorización (art. 8).

La autorización debe ser previa e informada y obtenerse por cualquier medio que pueda consultarse después (art. 9). No se requiere en los casos legales, como información pública, orden judicial, urgencia médica o fines históricos, estadísticos o científicos (art. 10). El responsable debe garantizar el ejercicio de los derechos, conservar la autorización, informar la finalidad, proteger la información con medidas de seguridad y actualizar los datos (art. 17). La Superintendencia de Industria y Comercio puede imponer multas de hasta 2.000 salarios mínimos mensuales legales vigentes, suspensión de actividades, cierre temporal o inmediato, entre otras sanciones (art. 23). La transferencia internacional a países sin nivel adecuado de protección está prohibida, salvo excepciones (art. 26).

El Decreto 1377 de 2013 reglamenta la Ley 1581; su página oficial indica que fue **derogado parcialmente** por el Decreto 1081 de 2015 (Presidencia de la República de Colombia, 2013). Por tanto, no debe citarse como reglamento íntegramente vigente sin verificar la parte aplicable.

Para un sistema de gestión contractual, esto implica identificar si la plataforma será responsable o encargada del tratamiento, si trata datos de empleados, proveedores o usuarios, con qué finalidad, por cuánto tiempo y con qué medidas de seguridad. También exige cláusulas de encargo, instrucciones documentadas, confidencialidad, seguridad, subencargos, incidentes y devolución o eliminación de datos.

#### 2.2.4 Contratación pública y cumplimiento

Si el cliente es una entidad estatal, el contrato se rige por el Estatuto General de Contratación de la Administración Pública. La Ley 80 de 1993 establece que los servidores públicos deben buscar el cumplimiento de los fines estatales, la continua y eficiente prestación de los servicios y la efectividad de los derechos e intereses de los administrados (Congreso de la República de Colombia, 1993, art. 3). También define los contratos estatales como actos jurídicos generadores de obligaciones y enumera, de forma no taxativa, sus tipos (art. 32). La calificación de un contrato de software como obra, consultoría, prestación de servicios o suministro debe hacerse con el régimen aplicable y con revisión jurídica.

Además, la Ley 603 de 2000 exige que el informe de gestión incluya el estado de cumplimiento de las normas sobre propiedad intelectual y derechos de autor (Congreso de la República de Colombia, 2000, art. 1), y permite a las autoridades tributarias verificar ese cumplimiento (art. 2). En el sector público, esto se conecta con inventarios de licencias y con la prohibición de usar software no autorizado.

### 2.3 Estándares técnicos y buenas prácticas

Los estándares internacionales no son leyes colombianas y solo obligan si las partes los incorporan al contrato, si una norma remite a ellos o si una entidad los adopta. Aun así, aportan vocabulario y procesos que reducen la ambigüedad.

- **ISO/IEC/IEEE 12207.** La edición de 2017 establece un marco común de procesos del ciclo de vida del software, con procesos, actividades y tareas aplicables a la adquisición, suministro, desarrollo, operación y mantenimiento (ISO/IEC/IEEE, 2017). Esa edición fue **retirada el 29 de abril de 2026** y reemplazada por ISO/IEC/IEEE 12207:2026 (ISO, 2026). Para un contrato nuevo, citar la edición de 2017 como referencia vigente sería incorrecto; debe verificarse la edición aplicable y, si se adopta, definir su versión.
- **ISO/IEC/IEEE 29119.** La serie define conceptos, procesos, documentación y técnicas de prueba. La parte 1 corresponde a la edición 2022; las partes 2, 3 y 4 a la edición 2021; y la parte 5 a la edición 2024 (ISO/IEC JTC 1/SC 7, s. f.). Es útil para estructurar criterios de aceptación, evidencia de pruebas y reportes.
- **SWEBOK v4.0.** El Guide to the Software Engineering Body of Knowledge, aprobado en octubre de 2024, organiza 18 áreas de conocimiento, entre ellas requisitos, arquitectura, diseño, construcción, pruebas, operaciones, mantenimiento, configuración, gestión, calidad y seguridad (IEEE Computer Society, 2024). Sirve como mapa de competencias y de actividades, no como plantilla contractual.

La conclusión es que el contrato debe **seleccionar y versionar** los estándares que adopte. Decir "se aplicarán buenas prácticas" sin identificar estándar, versión, alcance y evidencia exigible produce una obligación indeterminada.

### 2.4 Materias contractuales identificadas

Del análisis normativo y técnico se desprende un conjunto de materias que un contrato de desarrollo de software debería abordar. No constituyen una lista obligatoria ni una plantilla legal; son un mapa para verificar vacíos.

1. **Objeto y alcance.** Descripción del producto, módulos, integraciones, exclusiones, supuestos y dependencias del cliente.
2. **Entregables y criterios de aceptación.** Qué se entrega, en qué formato, con qué documentación y cómo se verifica.
3. **Cronograma e hitos.** Fechas, dependencias, responsables y consecuencias del retraso.
4. **Precio y pagos.** Modalidad (fijo, por tiempo, por hitos), moneda, impuestos, reajustes y condiciones de pago.
5. **Gestión de cambios.** Solicitud, evaluación de impacto, aprobación, registro y efecto en plazo y precio.
6. **Aceptación y correcciones.** Plazos de revisión, criterios objetivos, silencio, rechazo motivado y reproceso.
7. **Garantía y soporte.** Alcance, duración, niveles de servicio, ventanas de atención y exclusiones.
8. **Propiedad intelectual.** Titularidad, cesión o licencia, derechos morales, reutilización, componentes de terceros y código abierto.
9. **Confidencialidad.** Información cubierta, excepciones, plazo, devolución y destrucción.
10. **Datos personales.** Roles, finalidades, autorizaciones, seguridad, subencargos, incidentes y eliminación.
11. **Seguridad.** Requisitos, pruebas, gestión de vulnerabilidades, acceso y respuesta a incidentes.

La ausencia de cualquiera de estas materias no invalida el contrato, pero traslada el riesgo a la interpretación posterior. En software, los vacíos más costosos suelen ser el alcance, la aceptación, los cambios y la propiedad intelectual.

### 2.5 Contradicciones, ambigüedades y vacíos

La investigación encontró varios puntos que deben tratarse con cuidado:

- **El software no aparece nombrado en la Ley 23 de 1982.** Su protección se construye por asimilación (Decreto 1360 de 1989) y por el régimen andino (Decisión 351 de 1993). Es una protección válida, pero exige argumentar la calificación en lugar de citar una norma específica.
- **Confusión sobre la duración.** Circulan versiones que atribuyen a la Ley 1915 de 2018 una reducción general a 70 años. El texto verificado muestra que el artículo 21 conserva vida más 80 años para personas naturales y que el plazo de 70 años aplica a obras cuyo titular es una persona jurídica (art. 27). Además, algunas páginas de consulta reproducen textos desactualizados; por eso se priorizó la versión consolidada de la Secretaría del Senado.
- **Reglamento de datos personales parcialmente derogado.** El Decreto 1377 de 2013 no está íntegramente vigente: su página oficial registra derogatoria parcial por el Decreto 1081 de 2015. Citarlo sin esa precisión puede inducir a error.
- **Estándar de ciclo de vida retirado.** ISO/IEC/IEEE 12207:2017 fue retirado en 2026 y reemplazado por la edición 2026. Un contrato que lo cite debe actualizar la referencia.
- **Calificación del contrato.** No hay una regla única que diga que todo contrato de software es de obra o de servicios. La calificación depende del objeto, el precio, la autonomía del proveedor y el riesgo; es una cuestión jurídica que no debe resolver el equipo técnico por sí solo.
- **Ausencia de datos empíricos.** No se verificaron estadísticas oficiales sobre conflictos, sobrecostos o adopción de herramientas. Tampoco se consultaron sentencias. Las afirmaciones sobre "frecuencia" o "impacto" deben formularse como hipótesis hasta contar con evidencia.

Estos vacíos no impiden continuar con la investigación, pero sí impiden presentar conclusiones cuantitativas o jurídicamente definitivas.

## 3. Necesidades identificadas

Las siguientes necesidades son **preliminares y derivadas del análisis documental**. Deben validarse con el usuario y con evidencia del proceso actual antes de convertirse en requisitos. No son funcionalidades aprobadas.

### 3.1 Información y trazabilidad

- Repositorio único del contrato, sus versiones, anexos, propuestas, actas y comunicaciones relevantes.
- Vínculo entre cada entregable, su obligación contractual, su criterio de aceptación y su evidencia.
- Registro de cambios de alcance, plazo o precio con solicitante, justificación, aprobación y efecto.
- Línea de tiempo verificable y evidencia íntegra, disponible y con control de acceso.

### 3.2 Proceso contractual

- Plantillas y listas de verificación para reducir omisiones.
- Flujos de revisión y aprobación con roles y responsabilidades.
- Aceptaciones y rechazos con plazos y criterios objetivos.
- Control de garantías, soporte, niveles de servicio y vencimientos.

### 3.3 Propiedad intelectual y cumplimiento

- Inventario de componentes de terceros, licencias y restricciones.
- Distinción entre titularidad, cesión, licencia y derechos morales.
- Verificación de licencias antes de reutilizar código y documentación de la procedencia del software.

### 3.4 Datos y seguridad

- Clasificación de la información y identificación de datos personales.
- Roles de responsable y encargado, finalidades y bases de autorización.
- Minimización, control de acceso, registro de auditoría, gestión de incidentes y eliminación.

### 3.5 Colaboración y adopción

- Visibilidad para cliente, proveedor, gerente de proyecto, legal, seguridad y usuarios.
- Separación de funciones: quien solicita, quien aprueba y quien verifica.
- Alertas, búsquedas e indicadores de cumplimiento, retrasos, cambios e incidentes.

Estas necesidades sugieren que el proyecto no es solo un repositorio: es un sistema de **registro, coordinación y evidencia** de obligaciones.

## 4. Actores involucrados

Los actores se identifican de forma genérica, porque no se dispone de la estructura organizacional. El análisis de requisitos deberá confirmar cuáles existen y qué responsabilidades tienen.

- **Cliente o contratante:** necesita estado, evidencia, cambios y aceptaciones; sin ello, aparecen expectativas no gestionadas.
- **Usuarios finales:** necesitan requisitos claros y retroalimentación; su ausencia reduce la adopción.
- **Proveedor o desarrollador:** necesita reglas claras, pagos y protección de su propiedad intelectual; sin ellas, hay retrabajo y disputas.
- **Gerente de proyecto:** necesita plan, dependencias, alertas e indicadores para detectar desviaciones a tiempo.
- **Área legal:** necesita contratos, cláusulas, evidencia y vigencias para reducir riesgo jurídico.
- **Compras o contratación:** necesita documentos, aprobaciones y trazabilidad del proceso.
- **Seguridad y responsable de datos:** necesitan inventario, accesos, vulnerabilidades, finalidades y gestión de incidentes.
- **Auditoría y entes de control:** necesitan registros completos, fechados e íntegros.

El cliente no es un actor único: negocio, compras, legal, seguridad, TI y usuarios pueden tener intereses distintos. La definición de requisitos deberá decidir quién es el usuario primario y quiénes son consultados o informados.

## 5. Riesgos y restricciones

### 5.1 Jurídicos y contractuales

- Cláusulas ambiguas sobre alcance, aceptación y cambios.
- Titularidad o licencias mal resueltas que impiden explotar el software.
- Roles y autorizaciones insuficientes en datos personales.
- Diseño contractual privado aplicado a una entidad pública.
- Uso de fuentes desactualizadas o de estándares retirados.

### 5.2 Técnicos y operativos

- Alcance creciente sin control de cambios.
- Integraciones frágiles con sistemas del cliente y terceros.
- Seguridad incorporada tarde y evidencia insuficiente o alterable.
- Dependencia de personas y deuda técnica.

### 5.3 Organizacionales

- Baja adopción por carga administrativa percibida.
- Roles difusos y responsabilidad diluida.
- Datos dispersos en correos, carpetas y herramientas personales.

### 5.4 Restricciones

- No se puede emitir asesoría jurídica ni sustituir la revisión de un abogado.
- No se deben usar datos reales de producción ni exponer secretos.
- No se debe inventar normativa, jurisprudencia, cifras ni necesidades.
- No se conocen presupuesto, plazo, equipo ni tecnología objetivo.
- Varios estándares son de acceso pago; solo se verificaron fichas públicas.

## 6. Información faltante

1. **Contexto organizacional:** sector, tamaño, país o países, y si el cliente es público, privado o mixto.
2. **Problema actual:** dónde se gestionan hoy los contratos, quién lo hace y qué fallas se presentan.
3. **Proceso actual:** etapas, documentos, aprobaciones, tiempos, herramientas y puntos de dolor.
4. **Usuarios:** roles, cantidad, nivel técnico, frecuencia y expectativas.
5. **Portafolio:** cantidad y tipos de contratos, montos, duración, modalidades y criticidad.
6. **Herramientas e integraciones:** gestores documentales, ERP, CRM, correo, firma electrónica y mesas de ayuda.
7. **Seguridad y datos:** clasificación, retención, cifrado, autenticación, auditoría y residencia.
8. **Proyecto:** presupuesto, plazo, equipo, tecnología permitida y criterios de éxito.
9. **Gobierno:** patrocinador, aprobadores, responsables de aceptación y proceso de cambios.
10. **Evidencia:** contratos, plantillas, actas, correos o informes que puedan analizarse con autorización.

También falta evidencia externa: estadísticas oficiales, jurisprudencia, doctrina y estudios de mercado. No es imprescindible para iniciar el levantamiento, pero sí para sostener afirmaciones cuantitativas.

## 7. Preguntas para el usuario

Las preguntas se agrupan por tema. No es necesario responderlas todas de una vez; el objetivo es priorizar las que desbloquean la siguiente fase.

### 7.1 Problema y contexto

1. ¿Qué problema concreto quiere resolver ContratoTech y cómo se manifiesta hoy?
2. ¿Quiénes lo sufren y qué hacen actualmente para mitigarlo?
3. ¿El proyecto es para una organización privada, una entidad pública o ambas?
4. ¿Opera solo en Colombia o también en otros países?

### 7.2 Usuarios y proceso

5. ¿Qué roles usarán el sistema y cuáles solo recibirán información?
6. ¿Cómo se gestiona hoy un contrato desde la solicitud hasta la terminación?
7. ¿Qué documentos y aprobaciones existen en cada etapa?
8. ¿Dónde se producen los retrasos, errores o conflictos con mayor frecuencia?

### 7.3 Contratos y datos

9. ¿Qué tipos de contrato se gestionan y qué cláusulas son críticas?
10. ¿Cómo se define el alcance, se aceptan entregables y se aprueban cambios?
11. ¿Cómo se gestionan la propiedad intelectual, las licencias y el software de terceros?
12. ¿Qué datos personales o confidenciales se tratarán y con qué finalidad?
13. ¿Qué requisitos de seguridad, auditoría, retención y disponibilidad existen?
14. ¿Se firma electrónicamente? ¿Qué valor probatorio se necesita?

### 7.4 Proyecto

15. ¿Cuál es el resultado mínimo que haría útil el sistema en una primera versión?
16. ¿Quién aprueba alcance, presupuesto y cambios?
17. ¿Qué restricciones de plazo y equipo existen?
18. ¿Cómo se medirá el éxito?

## 8. Recomendaciones

### 8.1 Antes de diseñar

- **Validar el problema con el usuario.** No convertir las necesidades preliminares en requisitos sin entrevistas y evidencia del proceso actual.
- **Mapear el proceso real.** Documentar etapas, actores, documentos, aprobaciones, excepciones y tiempos.
- **Definir un alcance mínimo.** Priorizar repositorio, trazabilidad y control de cambios antes de automatizaciones complejas.
- **Acordar un glosario.** "Entregable", "aceptación", "cambio", "hito" y "garantía" deben tener un significado único.

### 8.2 Contrato y cumplimiento

- **Listas de verificación contractual.** Revisar las materias del apartado 2.4 y marcar las aplicables.
- **Separar plantilla de asesoría.** El sistema puede ayudar a verificar, pero la aprobación jurídica debe ser humana y documentada.
- **Versionar contrato y anexos.** Toda afirmación sobre el alcance debe rastrearse a una versión concreta.
- **Criterios de aceptación verificables.** Evitar "calidad satisfactoria" sin parámetros.
- **Cambios con flujo formal.** Solicitud, impacto, aprobación, nuevo plazo o precio y actualización del contrato.
- **Inventario de propiedad intelectual y licencias.** Incluir código de terceros, código abierto, documentación, datos y marcas.
- **Revisar datos personales y contratación pública** antes de definir el flujo.

### 8.3 Evidencia y seguridad

- **Diseñar la evidencia desde el inicio.** Cada aceptación, rechazo o cambio debe generar un registro con autor, fecha, versión y contenido.
- **Proteger la integridad.** Controles de acceso, auditoría, respaldos y, cuando se requiera, sellos de tiempo o firmas.
- **Definir retención y eliminación.** No conservar datos más tiempo del necesario.
- **Aplicar seguridad y privacidad desde el diseño.** Clasificar, minimizar, cifrar cuando corresponda y gestionar incidentes.

### 8.4 Estándares y gobierno

- **Seleccionar estándares con propósito.** Definir qué problema resuelven y qué evidencia exigen.
- **Versionar la referencia.** Si el contrato cita ISO/IEC/IEEE 12207, indicar edición y fecha; la edición 2017 fue retirada en 2026.
- **Usar 29119 como marco de pruebas y SWEBOK/PMBOK como mapas de conocimiento.** Ayudan a identificar áreas, no sustituyen el juicio del equipo.
- **Nombrar responsables funcional y técnico.** Sin dueños claros, las decisiones se diluyen.
- **Separar solicitud, aprobación y verificación.** Control básico de integridad y auditoría.

### 8.5 Advertencia final

Este documento es una **investigación preliminar**. No reemplaza el análisis de requisitos, la arquitectura, las pruebas, la revisión de seguridad ni la auditoría. Su valor está en identificar el terreno, separar hechos de hipótesis y formular preguntas útiles. Las afirmaciones jurídicas definitivas requieren la revisión de un abogado con acceso a los documentos del caso.

## 9. Fuentes consultadas

Todas las fuentes se consultaron el **12 de noviembre de 2026**. Las normas colombianas se verificaron en versiones consolidadas o institucionales; cuando una página mostraba texto desactualizado, se contrastó con otra fuente y se advierte en el cuerpo del documento.

### 9.1 Normas y documentos jurídicos

Comunidad Andina. (1993). *Decisión 351: Régimen común sobre derecho de autor y derechos conexos*. https://www.comunidadandina.org/StaticFiles/DocOf/DEC351.pdf

Congreso de la República de Colombia. (1982). *Ley 23 de 1982, sobre derechos de autor*. https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_0023_1982.htm

Congreso de la República de Colombia. (1993a). *Ley 44 de 1993, por la cual se modifica y adiciona la Ley 23 de 1982*. http://www.secretariasenado.gov.co/senado/basedoc/ley_0044_1993.html

Congreso de la República de Colombia. (1993b). *Ley 80 de 1993, por la cual se expide el Estatuto General de Contratación de la Administración Pública*. http://www.secretariasenado.gov.co/senado/basedoc/ley_0080_1993.html

Congreso de la República de Colombia. (1999). *Ley 527 de 1999, por medio de la cual se define y reglamenta el acceso y uso de los mensajes de datos, del comercio electrónico y de las firmas digitales*. http://www.secretariasenado.gov.co/senado/basedoc/ley_0527_1999.html

Congreso de la República de Colombia. (2000). *Ley 603 de 2000, por la cual se modifica el artículo 47 de la Ley 222 de 1995*. http://www.secretariasenado.gov.co/senado/basedoc/ley_0603_2000.html

Congreso de la República de Colombia. (2012). *Ley 1581 de 2012, por la cual se dictan disposiciones generales para la protección de datos personales*. http://www.secretariasenado.gov.co/senado/basedoc/ley_1581_2012.html

Congreso de la República de Colombia. (2018). *Ley 1915 de 2018, por medio de la cual se modifica la Ley 23 de 1982*. https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1915_2018.htm

Estados Unidos de Colombia. (1873). *Ley 84 de 1873, Código Civil*. http://www.secretariasenado.gov.co/senado/basedoc/codigo_civil_pr045.html (art. 1495); http://www.secretariasenado.gov.co/senado/basedoc/codigo_civil_pr046.html (art. 1502); http://www.secretariasenado.gov.co/senado/basedoc/codigo_civil_pr063.html (arts. 2053-2054)

Presidencia de la República de Colombia. (1971). *Decreto 410 de 1971, Código de Comercio*. http://www.secretariasenado.gov.co/senado/basedoc/codigo_comercio_pr025.html (arts. 822-845) y http://www.secretariasenado.gov.co/senado/basedoc/codigo_comercio_pr026.html (arts. 846-871)

Presidencia de la República de Colombia. (1989). *Decreto 1360 de 1989, por el cual se reglamenta la protección del software*. https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=10575

Presidencia de la República de Colombia. (2013). *Decreto 1377 de 2013, por el cual se reglamenta parcialmente la Ley 1581 de 2012*. https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=53646

### 9.2 Estándares y marcos de referencia

IEEE Computer Society. (2024). *Guide to the Software Engineering Body of Knowledge (SWEBOK), version 4.0*. https://www.computer.org/education/bodies-of-knowledge/software-engineering

ISO. (2026). *ISO/IEC/IEEE 12207:2026*. https://www.iso.org/standard/63712.html

ISO/IEC/IEEE. (2017). *ISO/IEC/IEEE 12207:2017, Systems and software engineering — Software life cycle processes*. https://www.iso.org/standard/63712.html

ISO/IEC JTC 1/SC 7. (s. f.). *ISO/IEC/IEEE 29119 series: Software testing*. https://committee.iso.org/sites/jtc1sc7/home/projects/flagship-standards/isoiecieee-29119-series.html

Project Management Institute. (2021). *A guide to the project management body of knowledge (PMBOK guide)* (7.ª ed.). https://www.pmi.org/pmbok-guide-standards

### 9.3 Notas de verificación

- La definición de programa de ordenador de la Decisión 351 (art. 3) se corroboró en una reproducción secundaria (vLex) y se contrastó con el texto oficial en PDF; la extracción automática del PDF no permitió citar páginas.
- La página de Función Pública de la Ley 23 de 1982 mostraba una versión desactualizada; por eso se usó la compilación de la Cancillería y se verificaron los artículos 21 y 27 en el texto consolidado.
- La página de ISO confirma que ISO/IEC/IEEE 12207:2017 fue retirada el 29 de abril de 2026 y reemplazada por ISO/IEC/IEEE 12207:2026.
- No se verificaron estadísticas oficiales, jurisprudencia ni doctrina. Cualquier afirmación de ese tipo queda pendiente.
- No se consultaron los textos completos de los estándares pagos; solo sus fichas públicas, resúmenes y páginas oficiales.
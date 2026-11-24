# Revisión independiente de seguridad y privacidad
## Propuesta funcional ContratoTech v0.2

| Campo | Valor |
|---|---|
| Identificador del informe | **RSF-CT-2026-11-22-02** |
| Tipo | Revisión documental independiente de seguridad y privacidad, solo lectura |
| Fecha | **22/11/2026** |
| Autor | Agente de Seguridad |
| Documento revisado | Propuesta funcional ContratoTech v0.2 - usuarios, funcionalidades, reglas, casos de uso y trazabilidad |
| Versión revisada | 0.2 (Markdown y DOCX) |
| Rutas revisadas | resultados/documentacion/Propuesta_Funcional_ContratoTech_v0.2.md y resultados/documentacion/Propuesta_Funcional_ContratoTech_v0.2.docx |
| Tamaño / SHA-256 del MD | 100.670 bytes / 1D1E8009EE4F5769BDD55F9ABE5A4D18AE1F1158B918E5933015AD013A18679C |
| Tamaño / SHA-256 del DOCX | 47.211 bytes / 0D512E7EE10B6B01A46D13CB6F2634ABE2366F8942863306CBE04129ACA73A9B |
| Estado del documento revisado | Propuesta de trabajo. **NO aprobada.** Sin registro de aprobación. |
| Resultado | **NO CONFORME** desde seguridad y privacidad funcional |
| Clasificación | Uso interno - informe de seguridad |

> **Advertencia.** Este informe no modifica la propuesta revisada, no aprueba requisitos, no certifica seguridad, no sustituye la aprobación del usuario ni la revisión jurídica, y no autoriza arquitectura, tecnología, diseño, código ni desarrollo. Es una revisión documental y estática. No se ejecutó la aplicación, no se instalaron dependencias, no se hicieron pruebas destructivas y no se inspeccionó código. Los controles descritos en la propuesta son funcionales y verificables en pruebas; **ninguno se declara implementado**.

---

## 1. Alcance

### 1.1 Incluido

Se revisaron, en la propuesta v0.2:

1. Autenticación, sesión, intentos, TLS y MFA (F-01, RNF-01, RNF-03, DP-25).
2. Autorización por organización, contrato y objeto; matriz de permisos O-01 a O-27; mínimo privilegio; separación de funciones; prohibición de autoaprobación; acceso de soporte; Administrador y Revisor/Auditor.
3. AF-05 (permisos y autoaprobación), AF-06 (pagos sin soporte) y AF-07 (concentración administrativa), y su relación con RSF-01, RSF-06 y RSF-09.
4. Privacidad: rol responsable/encargado (DP-23), finalidad, base, minimización, retención (DP-11), datos sensibles, derechos del titular y obligaciones del encargado.
5. Bitácora: integridad, sello de tiempo, restricción de acceso y registro de lecturas sensibles.
6. Exportación y descargas: permisos, formatos, alcance, minimización, cifrado, vigencia y fuga de información.
7. Coherencia con las 26 decisiones aprobadas DP-01 a DP-26 y riesgos de seguridad que introduce alguna de ellas.
8. Cobertura declarada de RSF-01 a RSF-23 y de los controles CV-01 a CV-15.

### 1.2 Excluido

- Arquitectura, tecnologías, modelo de datos físico, API, infraestructura, configuración de servidores, dependencias y cadena de suministro.
- Código, pruebas dinámicas, penetración, análisis de vulnerabilidades y escaneo de dependencias.
- Verificación de controles técnicos concretos: hashing de contraseñas, TLS real, cifrado en reposo, gestión de claves, consultas parametrizadas, XSS, CSRF, antimalware y sello de tiempo.
- Asesoría jurídica o certificación de cumplimiento de la Ley 1581 de 2012, la Ley 527 de 1999 u otras normas.
- Aprobación de requisitos, módulos, MVP, arquitectura o desarrollo; aceptación de riesgos en nombre del usuario.

---

## 2. Fuentes, método y limitaciones

### 2.1 Fuentes contrastadas

| Fuente | Uso | Verificación |
|---|---|---|
| resultados/documentacion/Propuesta_Funcional_ContratoTech_v0.2.md | Documento revisado | 100.670 bytes; SHA-256 1D1E...679C |
| resultados/documentacion/Propuesta_Funcional_ContratoTech_v0.2.docx | Documento revisado, apertura y contraste estructural | 47.211 bytes; SHA-256 0D51...3A9B; 39 tablas; sin macros ni relaciones externas |
| resultados/auditorias/revision_seguridad_propuesta_funcional_v0.1.md | RSF-01 a RSF-23 y criterio de severidad | 30.071 bytes; SHA-256 A421...977C |
| resultados/registro_decisiones_usuario_v0.1.md | 26 decisiones aprobadas y 4 tensiones | 15.241 bytes; SHA-256 D419...6A4F |
| resultados/propuestas/ContratoTech_Organizacion_Funcional_y_Estructura_v0.1.md | Base funcional y contraste de regresiones | 43.246 bytes; SHA-256 33A8...E7FF |
| configuracion/estandares_calidad_seguridad.md | Política obligatoria de seguridad y calidad | 4.940 bytes; SHA-256 11BE...C14D |
| resultados/informes/ContratoTech_investigacion_gestion_contratos_v0.2.md | RF, RNF, RN, NS-01 a NS-06 y Anexo G | 101.408 bytes; SHA-256 EA97...6590 |
| resultados/informes/ContratoTech_Informe_Auditoria_v0.1.docx | AUD-01 a AUD-13 y AUD-08 | 21.991 bytes; SHA-256 53D8187C...AB18; AUD-01 a AUD-13 verificados |
| resultados/auditorias/auditoria_propuesta_funcional_v0.1.md | Stub documental | 390 bytes; no se usa como evidencia |

Ninguna fuente fue modificada. El DOCX se abrió extrayendo su XML en memoria y una copia de texto en la carpeta temporal del sistema, fuera del proyecto; el original no se alteró.

### 2.2 Método

1. Lectura completa del .md (1.141 líneas) y extracción del texto del .docx (90.450 caracteres, 2.562 párrafos, 39 tablas).
2. Contraste de cada RSF-01 a RSF-23 con el control, objeto, regla o criterio que la v0.2 cita; cuando la cita no existe o no cubre el riesgo, se registra la diferencia.
3. Revisión de la matriz O-01 a O-27 por rol, por contrato y por estado del objeto; análisis de mal uso: acceso cruzado, edición de la contraparte, autoaprobación, doble membresía, cierre unilateral, descarga masiva, exportación con datos de terceros, abuso administrativo, acceso de soporte y alteración de evidencia.
4. Revisión específica de AF-05, AF-06 y AF-07 y de sus controles CV-01, CV-03, CV-04, CV-05, CV-06, CV-07 y CV-14.
5. Revisión de privacidad: DP-23, DP-11, RF-18, RN-08, F-13, CV-10, CV-12 y CV-13.
6. Revisión de bitácora: DP-10, RF-22, O-19, CV-08, CV-11, RNF-09 y RNF-16.
7. Revisión de sesión, intentos, TLS y MFA: DP-25, F-01, RNF-01, RNF-03 y CV-04.
8. Revisión de exportación: DP-24, F-20, O-26, O-27, CV-13 y RP-13.
9. Contraste con las 26 decisiones y con los 23 RP; identificación de decisiones que introducen riesgo.
10. Verificación estructural del .docx: apertura, integridad del ZIP, ausencia de macros y relaciones externas, y presencia de los identificadores clave.

### 2.3 Limitaciones

| ID | Limitación | Efecto |
|---|---|---|
| L-01 | No existe implementación ni código. | No se puede verificar ningún control técnico; solo se evalúa el diseño funcional. |
| L-02 | No se ejecutaron pruebas dinámicas ni penetración. | No se afirma explotabilidad real ni ausencia de vulnerabilidades. |
| L-03 | No se revisaron arquitectura, tecnologías, base de datos, infraestructura ni dependencias. | Los riesgos de configuración, cifrado, claves, red y cadena de suministro quedan fuera. |
| L-04 | La propuesta no está aprobada y conserva 23 RP. | Varios hallazgos dependen de decisiones del usuario o de diseño; se marcan como pendientes, no como incumplimientos definitivos. |
| L-05 | No hubo entrevistas, contratos reales ni documentos de proceso. | El análisis se basa en los documentos del proyecto; no valida la operación real. |
| L-06 | No se emitió juicio jurídico. | Las referencias a la Ley 1581 y a derechos del titular son de contraste funcional. |
| L-07 | El DOCX se verificó estructuralmente y por identificadores clave. | No se hizo comparación byte a byte de todo el texto; el .md es la referencia de contenido. |
| L-08 | La severidad es funcional y comparativa. | No equivale a CVSS ni a una estimación de probabilidad. |

---

## 3. Resumen ejecutivo

### 3.1 Resultado por severidad

| Severidad | Cantidad | Hallazgos |
|---|---|---|
| Crítica | **0** | Ninguno. No se identificó un compromiso total del sistema en la propuesta funcional. |
| Alta | **4** | RSF2-01, RSF2-02, RSF2-03, RSF2-04. |
| Media | **8** | RSF2-05 a RSF2-12. |
| Baja | **3** | RSF2-13 a RSF2-15. |
| Total | **15** | - |

No se declara que el sistema sea inseguro ni que exista una vulnerabilidad explotable: no hay sistema. Lo que se declara es que la propuesta v0.2, como base funcional de seguridad y privacidad, **no está lista para aceptarse como cerrada**.

### 3.2 Fortalezas verificadas

La v0.2 corrige defectos importantes de la v0.1 y debe conservarlos:

1. **Matriz por objeto y por contrato.** Sustituye la matriz módulo x rol por O-01 a O-27, con alcance por organización, contrato y objeto, y denegación por defecto (sec. 9.1).
2. **Restricción de la bitácora.** O-19 limita la consulta a AC-01 y AC-04 autorizado, por contrato, con registro de acceso; corrige AF-08 y RSF-04.
3. **Pagos con soporte mínimo.** F-11 entra al MVP; el pago sin soporte exigible queda "no soportado" y fuera del saldo conciliado (CV-06); corrige AF-06 en lo esencial.
4. **Controles administrativos.** Doble control, MFA privilegiado, prohibición de autoasignación, acceso de soporte temporal y plantillas versionadas (CV-03, CV-04, CV-05, CV-07, CV-14).
5. **Controles verificables.** CV-01 a CV-15 con prueba explícita; se declaran no implementados.
6. **Trazabilidad.** 27 RF con F, MOD, RN, CU y CA; 26 DP incorporadas; 8 AF tratados; 23 RSF clasificados.
7. **Transparencia.** El documento no afirma aprobación, no certifica seguridad, declara RP-01 a RP-23 y R-01 a R-06, y reconoce la cobertura parcial de RF-25.
8. **Integridad documental.** El DOCX se abre correctamente, no contiene macros ni relaciones externas y conserva los identificadores clave.

### 3.3 Conclusión

La v0.2 es una mejora sustancial frente a la v0.1, pero **no cierra** los riesgos de mayor impacto: la matriz permite editar objetos ya aprobados y datos de la contraparte; la bilateralidad y el cierre no se apoyan en usuarios o partes distintas; no existe flujo de derechos del titular; y varios controles de sesión, TLS, bitácora, exportación y privacidad dependen de parámetros o mecanismos no definidos. El resultado es **NO CONFORME**.

---

## 4. Hallazgos

Convenciones: **RSF2** = hallazgo de esta revisión v0.2. La severidad es funcional, no CVSS. Cada hallazgo indica evidencia verificable en el documento revisado.

### 4.1 Tabla de hallazgos

| ID | Sev. | Hallazgo | Evidencia | Impacto | Corrección recomendada |
|---|---|---|---|---|---|
| **RSF2-01** | **Alta** | La matriz permite editar objetos contractuales después de aprobados, sin exigir solicitud de cambio ni nueva versión. | Sec. 9.2: O-04 Alcance (AC-02 C,R,E,A; AC-03 C,R,E), O-05 Criterios (AC-02 C,R,E,A; AC-03 C,R,E), O-11 Pago (AC-02 C,R,E), O-13 Soporte (AC-02 C,R,E), O-14 PI (AC-03 C,R,E), O-15 Datos (AC-02 C,R,E,A). Sec. 4.5 declara inmutabilidad de lo decidido; RN-01/RN-04; no hay permiso por estado ni CV de edición posterior. | Una parte puede alterar alcance, criterios, declaraciones de PI/datos o un pago ya conciliado sin decisión bilateral ni versión nueva; el historial y los saldos dejan de ser fiables. | Definir máquina de estados por objeto: E solo en borrador/pendiente; tras aprobación, cambio por solicitud y versión nueva; pagos y soportes inmutables tras conciliación; añadir CV y prueba de intento de edición. |
| **RSF2-02** | **Alta** | Ambas partes pueden editar los datos maestros de la contraparte y sus representantes. | Sec. 9.2: O-01 Contrato (AC-02 y AC-03 C,R,E), O-02 Partes y representantes (AC-02 y AC-03 C,R,E), O-03 Obligaciones (AC-02 y AC-03 C,R,E), sin restricción de "solo su parte". CU-04 permite a AC-02 y AC-03 registrar partes y representantes; CV-09 valida facultad, pero no quién edita la facultad. | Una parte puede modificar identidad, contacto, representante o facultad de la otra; se afecta la atribución de decisiones (RSF-10) y la evidencia de quién decidió. | Separar propiedad por campo y por parte: cada parte edita solo sus datos; la contraparte es lectura; cambios de representante o facultad confirmados por la parte representada; doble confirmación en campos críticos; registrar valor anterior y nuevo. |
| **RSF2-03** | **Alta** | La bilateralidad de cambios y cierre no exige usuarios ni partes distintas; el cierre unilateral no tiene regla ni control. | Sec. 3.1 distingue usuario, parte y membresía, pero no prohíbe que un usuario tenga membresía en ambas partes del mismo contrato. DP-01 exige dos decisiones; O-10 da A a AC-02 y AC-03; O-17 da C,R,E,A a ambos; CV-01 solo impide aprobar a quien registró; CV-02 solo congela la liquidación; CU-26 menciona "cierre unilateral: pendiente de confirmación" como alternativa, no como regla; RP-19 sigue pendiente. | Un usuario con doble membresía puede emitir ambas aprobaciones si no registró la solicitud; una parte puede cerrar y congelar la liquidación sin confirmación de la otra. Se debilita DP-01/DP-04 y RSF-02. | Prohibir la doble membresía de partes en el mismo contrato o exigir dos usuarios/organizaciones distintas para actos bilaterales; exigir confirmación de ambas partes para el cierre o regular el cierre unilateral con causal, notificación y objeción; añadir CV de cambio y cierre. |
| **RSF2-04** | **Alta** | No existe flujo de derechos del titular ni prueba de autorización/revocatoria; RSF-08 sigue abierto. | F-13 solo enumera metadatos; RF-18/RN-08 exigen finalidad, base, categorías, rol, retención y responsable, pero no acceso, rectificación, supresión, revocatoria, oposición ni queja; no hay RF, CU ni CA de derechos; RP-20 reconoce la ausencia; DP-23 solo declara el rol. | El titular no puede ejercer derechos; no hay prueba de autorización ni de revocatoria; las obligaciones de encargado no son operables; riesgo alto de privacidad y cumplimiento. | Añadir RF/CU/CA de derechos: canal, verificación de identidad, plazos, prueba de autorización, revocatoria, remisión al responsable y registro; o restringir expresamente el MVP a datos no personales y declarar la limitación. |
| **RSF2-05** | **Media** | DP-25 no es verificable: no hay valores de sesión, intentos, bloqueo ni TLS; CV-04 solo prueba MFA. | Sec. 5.8 DP-25 exige política estricta, pero los valores numéricos quedan en RP-05; CV-04 solo prueba acceso administrativo/AC-04/exportación sin segundo factor; la verificación de DP-25 menciona invalidación de sesión, pero CV-04 no la incluye; RNF-01 "política estricta" sin hash, intentos ni bloqueo; RNF-03 "TLS" sin versión; RSF-19 se marca "Incorporado" con recertificación en RP-22. | No se puede probar expiración, bloqueo por intentos, TLS mínimo ni invalidación de sesión; riesgo de fuerza bruta y secuestro de sesión; la clasificación "Incorporado" sobreestima el control. | Fijar RP-05 (inactividad, tiempo absoluto, intentos, bloqueo, TLS mínimo, cifrados, HSTS); añadir CV de sesión, intentos, TLS y revocación; exigir MFA también en el acto de firma; reclasificar RSF-19 como parcial. |
| **RSF2-06** | **Media** | La exportación no tiene un permiso uniforme por objeto; la bitácora no tiene permiso de exportación; faltan cifrado/vigencia y control de CSV. | DP-24 declara "exportar es un permiso distinto de leer"; O-26 expediente C(log) para AC-01/AC-04; O-27 reporte R para los cuatro roles; O-19 bitácora R(log) sin permiso de exportación, aunque F-19/CU-22 atribuyen exportación a AC-01/AC-04; CV-13 solo prueba el expediente; RP-13 deja cifrado y vigencia al diseño; no hay control de inyección de fórmulas CSV ni alerta por volumen. | Reportes y bitácora pueden exportarse fuera del alcance previsto; un CSV con campos de usuario puede ejecutar fórmulas al abrirse; un paquete o enlace sin cifrado/expiración expone contratos; la exfiltración se detecta tarde. | Definir permiso de exportación por objeto, distinto de R; restringir reportes; añadir permiso de exportación de bitácora; cifrar paquete/enlace con vigencia; sanear celdas CSV (=, +, -, @); registrar y alertar por volumen. |
| **RSF2-07** | **Media** | La integridad y el sello de tiempo de la bitácora no tienen mecanismo definido; la retención choca con la inmutabilidad. | DP-10, CV-11 y RNF-16 exigen integridad verificable, pero RP-08 deja el mecanismo al diseño; "fuente de tiempo sincronizada" no define fuente confiable ni tolerancia; CV-11 no es verificable sin mecanismo; DP-11 incluye la bitácora en la retención y CV-10 permite "disposición" al vencer; RNF-09 prohíbe a cualquier usuario modificar o eliminar registros de auditoría. | No se puede demostrar detección de alteración ni sello de tiempo confiable; la retención puede destruir evidencia de auditoría o, si no se ejecuta, incumplir el plazo; el administrador podría quedar sin contrapeso técnico. | Definir mecanismo (cadena de hash, WORM o sello de tiempo confiable), verificación periódica y prueba en la exportación; definir retención/archivo/anonimización de la bitácora, bloqueo por litigio y destrucción controlada con doble control; prohibir borrado por usuarios. |
| **RSF2-08** | **Media** | La privacidad operativa está incompleta: no hay categorías sensibles, minimización general, plazos de retención ni registro de instrucciones/encargados. | DP-23 declara el rol, pero no registra instrucciones del Cliente, DPA, subencargados, transferencias ni notificación de brechas; RP-06 deja los plazos; RP-07 deja categorías sensibles e inventario; DP-11 enumera categorías sin plazos; DP-24/CV-12/CV-13 solo minimizan exportaciones y alertas; F-13 solo metadatos. | El dato sensible no se distingue ni se enmascara; la retención no se puede ejecutar; el rol de encargado no se puede demostrar; transferencias y brechas quedan sin tratamiento. | Añadir inventario y clasificación de datos, marcas de sensible y enmascaramiento, calendario de retención, registro de instrucciones/DPA, lista de subencargados, mecanismo de transferencia y notificación de brechas; o restringir el MVP. |
| **RSF2-09** | **Media** | El acceso de soporte no tiene objeto ni permiso propio y puede autoconcederse; las dos funciones administrativas pueden recaer en la misma persona. | Sec. 9.4 separa "administración funcional" y "administración de seguridad", pero "no crea actores nuevos"; no exige personas distintas; CV-03 exige doble control en roles, parámetros críticos y restauración; CV-14 exige acceso "temporal, justificado y registrado", pero no aprobación por otra persona; la navegación incluye "Accesos de soporte", pero sec. 9.2 no tiene O-xx; AC-01 tiene R(log) en O-19. | AC-01 puede autoconcederse acceso de soporte y operar sin contrapeso; la concentración de AF-07 persiste; el acceso de soporte no es auditable como permiso. | Añadir O-28 "Acceso de soporte" con solicitud, aprobación por segunda persona, vigencia, alcance de lectura, notificación a las partes y registro; exigir personas distintas para las dos funciones administrativas o un control compensatorio; reclasificar AF-07 como parcial. |
| **RSF2-10** | **Media** | La cobertura de RSF está sobreestimada y algunas referencias CA-CTRL no corresponden a los controles que dicen verificar. | Sec. 16 declara 17 incorporados, 2 mitigados, 1 pendiente de diseño y 3 pendientes de decisión; esta revisión verifica 7 incorporados, 10 parciales, 1 mitigado y 5 abiertos (sec. 5). Sec. 5.3 DP-03 cita CA-CTRL-06 (CV-06 es pagos); sec. 7.1 cita CA-CTRL-07 para hitos (CV-07 es plantillas) y CA-CTRL-08 para actas (CV-08 es accesos); sec. 12.1 define CA-CTRL-01 a 15 como CV-01 a CV-15. RSF-16 "Incorporado" con RP-15; RSF-18 "Incorporado" con RP-08; RSF-19 "Incorporado" con RP-22. | La tabla de cobertura no es fiable; los controles citados para acta, hito y anotación no verifican esas propiedades; una aprobación podría apoyarse en controles inexistentes. | Usar taxonomía única (requisito incorporado / control definido / verificado); corregir las referencias CA-CTRL; añadir CV de inmutabilidad de acta y de no modificación por anotación; recalcular el recuento y separar residuales. |
| **RSF2-11** | **Media** | RNF-01 perdió el requisito explícito de protección de contraseñas. | La investigación v0.2, RNF-01, exige "algoritmo de hash con sal, ausencia de contraseñas en texto plano, política de intentos y bloqueo"; la v0.2, sec. 14 RNF-01, solo dice "Política estricta; MFA en roles privilegiados" y "CV-04; revisión de configuración"; no hay algoritmo, política de contraseñas ni gestión de secretos. | El requisito de almacenamiento seguro de contraseñas deja de ser explícito; riesgo de hash débil o texto plano en una implementación futura; regresión frente a la fuente. | Restaurar el requisito: Argon2id/bcrypt/scrypt con sal, prohibición de texto plano y cifrado reversible, política de contraseñas, gestión de secretos y prueba de verificación. |
| **RSF2-12** | **Media** | La matriz no identifica las lecturas sensibles que deben registrarse. | DP-10 exige registrar lecturas de documentos, evidencia, datos personales, bitácora y exportaciones; CV-08 lo repite; la convención (log) significa "con registro de acceso"; solo O-19 y O-26 lo llevan; O-07 Entrega, O-13 Soporte, O-14 PI, O-15 Datos y O-16 Liquidación no lo llevan. | El registro de lecturas sensibles no es exigible por objeto; la lectura de soporte de AC-01 sobre datos personales o evidencia queda sin marca; el control CV-08 no se puede probar por objeto. | Añadir (log) a todos los objetos con dato personal, evidencia o liquidación; definir campos de registro; probar lectura, descarga, impresión, exportación y denegación; incluir el acceso de soporte. |
| **RSF2-13** | **Baja** | No hay requisitos de errores genéricos ni de seguridad de aplicación (XSS, CSRF, inyección SQL, codificación de salida). | CA-RF-01 exige error genérico solo en login; no hay requisito de error genérico en autorización, de no revelar existencia de contratos, de no incluir trazas ni datos sensibles en logs; el documento excluye tecnología y no menciona codificación segura, CSRF, XSS ni consultas parametrizadas, aunque la política del proyecto las exige. | En la implementación podría filtrarse información por errores o quedar expuesta a inyección/XSS/CSRF; no es verificable en esta fase. | Añadir requisitos de seguridad de aplicación al diseño: consultas parametrizadas/ORM seguro, codificación de salida, tokens CSRF, errores genéricos con identificador de correlación, logs sin datos sensibles; verificar en revisión de código y pruebas. |
| **RSF2-14** | **Baja** | Las alertas son configurables por evento sin mínimo obligatorio. | DP-26 y CV-12 permiten configurar anticipación, canal y calendario por evento; RP-14 deja valores por defecto; no hay eventos no desactivables. | Una parte puede desactivar avisos de pago sin soporte, plazo de aceptación o garantía por vencer; se debilita la notificación y la evidencia. | Definir eventos obligatorios no desactivables, registrar cambios de configuración y exigir doble control para desactivar alertas críticas. |
| **RSF2-15** | **Baja** | RPO de 24 h para bitácora y decisiones sin aceptación de riesgo documentada. | DP-14 fija RPO <= 24 h y RTO <= 8 h; RNF-13 lo marca "Cerrado"; no hay RPO específico para bitácora, firmas o aceptaciones ni aceptación de riesgo. | Un desastre puede perder hasta 24 h de decisiones, firmas y registros de auditoría; la continuidad de la evidencia contractual queda comprometida. | Reducir el RPO para bitácora/decisiones o documentar la aceptación del riesgo; probar restauración y considerar replicación síncrona. |

### 4.2 Fichas de los hallazgos altos

#### RSF2-01 - Edición posterior a la aprobación

- **Severidad:** Alta.
- **Evidencia:** sec. 9.2, objetos O-04, O-05, O-11, O-13, O-14 y O-15; sec. 4.5; RN-01 y RN-04; ausencia de permiso por estado y de CV de edición posterior.
- **Impacto:** el control de cambios puede eludirse editando directamente el alcance, los criterios, la declaración de PI o de datos, o un pago ya conciliado. La versión anterior no necesariamente se conserva y el saldo puede cambiar sin decisión bilateral.
- **Recomendación:** máquina de estados por objeto; E solo en borrador; tras aprobación, solicitud de cambio y versión nueva; inmutabilidad de pagos y soportes tras conciliación; CV y prueba de intento de edición; registro de valor anterior y nuevo.

#### RSF2-02 - Edición de la contraparte

- **Severidad:** Alta.
- **Evidencia:** sec. 9.2, O-01, O-02 y O-03; CU-04; CV-09.
- **Impacto:** una parte puede alterar la identidad, el contacto, el representante o la facultad de la otra, y luego decidir o hacer decidir en su nombre. Se rompe la atribución de decisiones y la evidencia de facultad.
- **Recomendación:** propiedad por campo y por parte; contraparte en lectura; cambios de representante/facultad confirmados por la parte representada; doble confirmación y registro.

#### RSF2-03 - Bilateralidad y cierre

- **Severidad:** Alta.
- **Evidencia:** sec. 3.1; DP-01; O-10; O-17; CV-01; CV-02; CU-26; RP-19.
- **Impacto:** un usuario con doble membresía puede aprobar ambas partes; una parte puede cerrar y congelar la liquidación sin la otra. La separación de funciones y la evidencia bilateral quedan debilitadas.
- **Recomendación:** prohibir doble membresía o exigir usuarios/organizaciones distintas; cierre bilateral o unilateral regulado con notificación y objeción; CV de cambio y cierre; prueba con dos clientes y dos desarrolladores.

#### RSF2-04 - Derechos del titular

- **Severidad:** Alta.
- **Evidencia:** F-13; RF-18; RN-08; DP-23; RP-20; ausencia de RF/CU/CA de derechos.
- **Impacto:** no se pueden atender acceso, rectificación, supresión, revocatoria u oposición; no hay prueba de autorización; el rol de encargado no es operable.
- **Recomendación:** flujo de derechos con canal, verificación de identidad, plazos, prueba y revocatoria; o restringir el MVP a datos no personales y declararlo.

---

## 5. Verificación de RSF-01 a RSF-23

La tabla siguiente contrasta la clasificación de la v0.2 con la verificación independiente. "Parcial" significa que existe un control o regla, pero no cubre todo el riesgo original o depende de un parámetro/mecanismo no definido. "Abierto" significa que no hay control suficiente y el propio documento lo difiere.

| RSF | Clasificación v0.2 | Verificación independiente | Motivo |
|---|---|---|---|
| RSF-01 | Incorporado | **Parcial** | Sec. 5.3 y CV-01 cubren 10 objetos, pero omiten O-04 Alcance; O-18 Acta no tiene A; la edición posterior a la aprobación no se impide (RSF2-01). |
| RSF-02 | Mitigado; bilateralidad en RP-19 | **Abierto** | CV-02 congela la liquidación, pero no exige cierre bilateral; O-17 permite A a ambas partes sin usuarios distintos; RP-19 sigue pendiente (RSF2-03). |
| RSF-03 | Incorporado | **Incorporado** | Sec. 9.1 define organización -> contrato -> objeto y denegación por defecto; reserva: O-01/O-02 permiten editar a la contraparte (RSF2-02). |
| RSF-04 | Incorporado | **Incorporado** | O-19 restringe la bitácora a AC-01/AC-04 por contrato; reserva: la exportación de bitácora no está en O-19 (RSF2-06). |
| RSF-05 | Incorporado | **Parcial** | CV-08/DP-10 existen, pero (log) solo está en O-19/O-26; las lecturas sensibles de O-07/O-13/O-14/O-15/O-16 no se marcan (RSF2-12); no hay alerta por volumen. |
| RSF-06 | Incorporado (técnica en diseño) | **Parcial** | Dos funciones administrativas y CV-03/04/05/14, pero no exigen personas distintas; el acceso de soporte no tiene objeto ni segunda aprobación (RSF2-09). |
| RSF-07 | Incorporado; cifrado en RP-13 | **Parcial** | CV-13/O-26 cubren el expediente; O-27 da R a todos; falta permiso de bitácora, cifrado/vigencia y control de CSV (RSF2-06). |
| RSF-08 | Pendiente de decisión (RP-20) | **Abierto** | No hay flujo de derechos del titular; F-13 solo metadatos (RSF2-04). |
| RSF-09 | Incorporado | **Parcial** | CV-06 y F-11 cubren el mínimo; el pago/soporte puede editarse tras conciliar (RSF2-01); la conciliación solo la ejerce el Cliente. |
| RSF-10 | Incorporado | **Parcial** | CV-09 exige facultad vigente, pero O-02 permite a la contraparte editar representantes y facultad (RSF2-02). |
| RSF-11 | Pendiente de decisión (RP-07) | **Abierto** | No hay categorías sensibles ni minimización general (RSF2-08). |
| RSF-12 | Incorporado; plazos en RP-06 | **Parcial** | CV-10 define disposición y bloqueo, pero no hay plazos; la retención de bitácora choca con RNF-09 (RSF2-07). |
| RSF-13 | Mitigado | **Mitigado** | DP-01 impone decisión bilateral; no se adoptaron umbrales, residual declarado. |
| RSF-14 | Incorporado | **Incorporado** | DP-07/RN-06 eliminan la aceptación por silencio; reserva: el mecanismo de acuse no está detallado. |
| RSF-15 | Incorporado | **Incorporado** | Hito en MOD-01 y alerta en MOD-06; CA-CTRL-07 está mal citado (RSF2-10), pero la propiedad se corrigió. |
| RSF-16 | Incorporado; RP-15 | **Parcial** | Acta en MOD-01 e inmutable al cerrar; falta confirmación de participantes (RP-15); CA-CTRL-08 está mal citado y no hay CV de inmutabilidad de acta. |
| RSF-17 | Pendiente de diseño (RP-21) | **Abierto** | No hay formatos, tamaños, antimalware, cuarentena ni hash de carga. |
| RSF-18 | Incorporado; mecanismo en RP-08 | **Parcial** | CV-11 no es verificable sin mecanismo; sello de tiempo sin fuente confiable ni tolerancia (RSF2-07). |
| RSF-19 | Incorporado; recertificación en RP-22 | **Parcial** | CV-04 solo prueba MFA; no hay valores de sesión, intentos, bloqueo ni TLS (RSF2-05); recertificación pendiente. |
| RSF-20 | Incorporado | **Incorporado** | CV-12 minimiza el mensaje y registra entrega/fallo; reserva: verificación de destinatario y alertas no obligatorias (RSF2-14). |
| RSF-21 | Pendiente de decisión (RP-23) | **Abierto** | No hay registro de incidentes ni gestión de proveedores. |
| RSF-22 | Incorporado | **Incorporado** | DOCX citado y verificado: 21.991 bytes, SHA-256 53D8187C...AB18, AUD-01 a AUD-13 y AUD-08 localizados; R-05 se mantiene. |
| RSF-23 | Incorporado | **Incorporado** | CV-07 exige versión, segunda firma y trazabilidad de uso; O-22 no tiene A, pero el control está definido. |

**Recuento independiente:** 7 incorporados / 10 parciales / 1 mitigado / 5 abiertos / 0 no aplica = 23.

**Diferencia con la v0.2:** la v0.2 declara 17 incorporados, 2 mitigados, 1 pendiente de diseño y 3 pendientes de decisión. La diferencia se explica porque "Incorporado" se usa para requisitos incluidos, controles definidos y controles aún dependientes de RP-05/06/07/08/13/15/19/22. Esa ambigüedad es el hallazgo RSF2-10.

---

## 6. Matriz de permisos por objeto y por contrato

### 6.1 Lo que se verificó

1. **Modelo de alcance.** Organización -> contrato -> objeto, con denegación por defecto (sec. 9.1). Un rol global no concede acceso sin membresía. Correcto en el diseño.
2. **Mínimo privilegio.** Se retiraron sobrepermisos de la v0.1: AC-01 sin E en obligaciones (O-03), Cliente sin C/E en entrega (O-07), Desarrollador sin A en aceptación (O-08), Cliente sin C/E en PI (O-14). Correcto.
3. **Prohibición de autoaprobación.** Sec. 5.3 enumera 10 objetos y CV-01; hay control, pero incompleto (O-04 no está en la tabla; O-18 no tiene A; la bilateralidad no exige usuarios distintos).
4. **Separación de funciones.** "Nadie decide sobre lo que registró" se declara para criterio, entrega, cambio, pago, PI, datos, acta y cierre; no para alcance ni obligaciones. El Administrador no decide contenido contractual. Correcto en el principio, incompleto en la matriz.
5. **Acceso de soporte.** Se declara temporal, justificado y registrado (CV-14), pero no tiene objeto/permiso propio ni segunda aprobación; AC-01 podría autoconcedérselo (RSF2-09).
6. **Administrador.** Dos funciones administrativas, doble control en roles/parámetros/restauración, MFA, prohibición de autoasignación. Correcto, pero las dos funciones pueden recaer en la misma persona y el doble control no es operable con un solo administrador (R-04, declarado).
7. **Revisor/Auditor.** AC-04 es opcional, por contrato, revocable y no puede ser parte del contrato; consulta, anota y exporta sin alterar estados. Correcto; riesgo R-03 por concentración en AC-01, declarado.

### 6.2 Brechas de la matriz

| Brecha | Objetos afectados | Efecto | Hallazgo |
|---|---|---|---|
| Sin permiso por estado | O-04, O-05, O-11, O-13, O-14, O-15 | Edición posterior a la aprobación/conciliación sin cambio ni versión | RSF2-01 |
| Sin ámbito de parte | O-01, O-02, O-03 | Una parte edita datos y obligaciones de la otra | RSF2-02 |
| Sin exigencia de usuarios/partes distintas | O-10, O-17 | Un usuario con doble membresía aprueba ambas partes; cierre unilateral | RSF2-03 |
| Sin A en acta | O-18 | "Confirmar en solitario" no tiene permiso que lo represente | RSF2-10 |
| Sin A en plantilla | O-22 | "Segunda firma" no tiene permiso que lo represente | RSF2-10 |
| Exportación de reporte con R para todos | O-27 | Exportación no diferenciada de lectura | RSF2-06 |
| Bitácora sin permiso de exportación | O-19 | F-19/CU-22 atribuyen exportación, pero la matriz no la concede | RSF2-06 |
| Sin marca (log) en lecturas sensibles | O-07, O-13, O-14, O-15, O-16 | El registro de lectura no es exigible por objeto | RSF2-12 |
| Sin objeto de acceso de soporte | - | AC-01 puede autoconcederse acceso sin segunda aprobación | RSF2-09 |

### 6.3 Conclusión de la matriz

La matriz v0.2 es una mejora real: pasa de módulo x rol a objeto x rol con alcance por contrato, y retira sobrepermisos. Sin embargo, **no garantiza mínimo privilegio por sí sola**: falta el ámbito de parte, el estado del objeto y la distinción de usuarios en actos bilaterales. Esas tres dimensiones son las que impiden declarar AF-05 cerrado.

---

## 7. AF-05, AF-06 y AF-07

| AF | Estado v0.2 | Verificación independiente | Motivo |
|---|---|---|---|
| AF-05 - Permisos ampliados y autoaprobación | Cerrado con control verificable | **Parcial** | La matriz por objeto y CV-01 existen, pero O-04 Alcance no está en sec. 5.3, O-18 Acta no tiene A y la edición posterior a la aprobación no se impide (RSF2-01/02/03). |
| AF-06 - Pagos sin soporte en el MVP | Cerrado con control verificable | **Parcial (residual)** | F-11 entra al MVP, CV-06 separa registrado/conciliado/no soportado y excluye el no soportado del saldo conciliado. Residual: pago/soporte editable tras conciliación (RSF2-01); conciliación solo del Cliente, sin confirmación de la contraparte. |
| AF-07 - Concentración de poder administrativo | Cerrado con control verificable; residual operativo | **Parcial** | CV-03/04/05/07/14 existen, pero las dos funciones administrativas pueden recaer en la misma persona; el acceso de soporte no tiene objeto ni segunda aprobación; AC-01 puede autoconcedérselo (RSF2-09). |

**AF-06 en detalle.** El control CV-06 es el más sólido de la v0.2: un pago sin soporte exigible queda "no soportado", no entra en el saldo conciliado y se muestra en el panel; la conciliación es un acto separado con usuario distinto cuando el tipo o el umbral lo exigen. La brecha no es el soporte mínimo, sino la **inmutabilidad posterior**: O-11 y O-13 dan E al Cliente sin restricción de estado. Un pago conciliado podría editarse y alterar el saldo sin nueva conciliación. Es un residual de integridad financiera, no una reapertura completa de AF-06.

**AF-07 en detalle.** La v0.2 reconoce el límite de una sola persona administrativa y ordena bloquear en lugar de simular (R-04). Es correcto. Pero el acceso de soporte se queda fuera de la matriz y de la doble aprobación: CV-14 solo exige justificación, vigencia y registro. Si AC-01 es también la administración de seguridad, puede concederse el acceso a sí mismo. La separación de funciones administrativas debe expresar **personas distintas** o un control compensatorio verificable.

---

## 8. Privacidad y datos personales

### 8.1 DP-23 - Rol responsable/encargado

**Lo que hay.** DP-23 exige declarar el rol por contrato y por tratamiento; el campo de RF-18 es obligatorio y no puede quedar vacío; el expediente muestra la base de la determinación. Es correcto como punto de partida.

**Lo que falta.** No hay registro de la instrucción del Cliente cuando ContratoTech actúa como encargado, ni referencia de DPA, subencargados, transferencias internacionales, medidas de seguridad por tratamiento o notificación de brechas. La declaración del rol no convierte la obligación en operativa. RP-07 lo reconoce parcialmente, pero solo para "inventario de tratamientos propios y categorías sensibles"; no cubre el contrato de encargo ni los subencargados. **Hallazgo RSF2-08.**

### 8.2 DP-11 - Retención

**Lo que hay.** Categorías con plazo propio (evidencia contractual, bitácora, datos personales, datos de cuenta), disposición con registro y bloqueo por litigio (CV-10). Correcto en el diseño.

**Lo que falta.** Los plazos concretos quedan en RP-06, de modo que la retención no se puede ejecutar. Además, DP-11 incluye la bitácora en la retención y CV-10 permite "disposición" al vencer, mientras RNF-09 prohíbe modificar o eliminar registros de auditoría. La contradicción no se resuelve: no se define si la bitácora se archiva, se anonimiza, se conserva indefinidamente o se destruye con un proceso controlado. **Hallazgo RSF2-07.**

### 8.3 Finalidad, minimización y datos sensibles

**Lo que hay.** RF-18 exige finalidad, base, categorías, rol, retención y responsable. DP-24, CV-12 y CV-13 minimizan exportaciones y alertas. Correcto.

**Lo que falta.** No hay clasificación de datos sensibles, marcas de sensible, enmascaramiento por defecto ni minimización general en la captura. F-13 solo enumera metadatos. Una categoría sensible quedaría con el mismo tratamiento que una ordinaria. RP-07 lo reconoce, pero no lo resuelve. **Hallazgo RSF2-08.**

### 8.4 Derechos del titular

No existe flujo de acceso, rectificación, supresión, revocatoria, oposición ni queja; no hay prueba de autorización ni de revocatoria. RP-20 lo declara pendiente. Es el vacío de privacidad más importante y el que impide aprobar el tratamiento de datos personales. **Hallazgo RSF2-04.**

### 8.5 Conclusión de privacidad

La v0.2 declara el rol y los campos, pero no opera las obligaciones. Para aprobar, debe existir al menos: inventario y clasificación, base y prueba de autorización, derechos del titular, retención ejecutable, instrucciones/DPA/subencargados y notificación de brechas; o una restricción expresa del MVP a datos no personales.

---

## 9. Bitácora, integridad y sello de tiempo

### 9.1 Acceso

O-19 restringe la bitácora a AC-01 y AC-04 autorizado, por contrato, con registro de acceso. F-19 y CU-22 lo confirman. AC-02 y AC-03 no acceden. Es una corrección correcta de RSF-04/AF-08.

**Reserva:** O-19 no incluye un permiso de exportación, aunque F-19 y CU-22 atribuyen a AC-01/AC-04 la exportación con prueba de integridad. La exportación de bitácora no está representada en la matriz. **Hallazgo RSF2-06.**

### 9.2 Integridad y sello de tiempo

DP-10, CV-11 y RNF-16 exigen registro no editable, integridad verificable y fuente de tiempo sincronizada. El mecanismo queda en RP-08. "Sincronizada" no define fuente confiable, tolerancia ni prueba de sello de tiempo. CV-11 ("alterar un registro -> la verificación falla") no es verificable sin mecanismo. Además, el Administrador no puede alterar la bitácora (CV-11), pero no se define separación técnica entre administración funcional y administración de la bitácora. **Hallazgo RSF2-07.**

### 9.3 Registro de lecturas sensibles

DP-10 y CV-08 exigen registrar lectura, descarga, impresión, exportación y denegación. La matriz solo marca (log) en O-19 y O-26; O-07, O-13, O-14, O-15 y O-16 no lo llevan. El control no es exigible por objeto. **Hallazgo RSF2-12.**

### 9.4 Conclusión

La restricción de acceso está bien resuelta. La integridad, el sello de tiempo, la retención y el registro de lecturas sensibles siguen siendo parciales o no verificables.

---

## 10. Sesión, intentos, TLS y MFA (DP-25)

**Lo que hay.** DP-25 exige política estricta, expiración por inactividad y por tiempo absoluto, bloqueo tras intentos fallidos, invalidación de sesiones al cambiar rol o revocar membresía, TLS obligatorio y MFA para administración, AC-04 y exportación de expediente. CV-04 prueba MFA. Es una base correcta.

**Lo que falta.**

1. No hay valores de inactividad, tiempo absoluto, número de intentos, duración del bloqueo, versión mínima de TLS, cifrados ni HSTS; todo queda en RP-05.
2. CV-04 solo prueba MFA; no prueba expiración, bloqueo, TLS ni invalidación de sesión, aunque la verificación de DP-25 menciona la invalidación.
3. No hay MFA en el acto de firma simple (DP-19); un usuario cuya cuenta sea comprometida podría aceptar, aprobar o cerrar sin segundo factor.
4. No hay ciclo de vida completo de cuentas: alta, baja oportuna, cuentas únicas, recertificación y alerta por acceso anómalo; RP-22 deja la recertificación.
5. RNF-01 perdió el requisito explícito de hash con sal y prohibición de texto plano (RSF2-11).

**Conclusión.** DP-25 es una intención, no una política verificable. **Hallazgo RSF2-05.** Para aprobar, RP-05 debe cerrarse con valores y CV específicos.

---

## 11. Exportación y descargas

**Lo que hay.** DP-24 adopta PDF y CSV; O-26 crea un permiso propio de exportación de expediente (C con registro) para AC-01/AC-04; CV-13 prueba permiso, alcance, manifiesto, minimización y registro; el paquete incluye aviso de confidencialidad. Es una mejora clara frente a la v0.1.

**Brechas.**

1. **Permiso no uniforme.** O-27 "Exportación de reporte" da R a los cuatro roles; no es un permiso de exportación distinto de la lectura, aunque DP-24 lo exige. Un reporte puede contener datos personales y de contrato.
2. **Bitácora sin permiso de exportación.** O-19 no tiene C/R de exportación; F-19/CU-22 la atribuyen a AC-01/AC-04. La matriz y el flujo no coinciden.
3. **Cifrado y vigencia.** RP-13 deja el cifrado del paquete y la vigencia del enlace al diseño; no hay requisito de cifrado, expiración, marca de agua ni límite de descargas.
4. **CSV.** No hay control de inyección de fórmulas: un campo de contrato, observación o anotación puede comenzar por =, +, - o @ y ejecutarse al abrir el CSV en una hoja de cálculo. Es un riesgo concreto de la decisión DP-24.
5. **Detección.** CV-08 registra, pero no hay alerta por volumen anómalo de lecturas o exportaciones; la exfiltración se detecta tarde.

**Conclusión.** La exportación del expediente está bien encaminada; la de reportes y bitácora, el cifrado/vigencia y el CSV no. **Hallazgo RSF2-06.**

---

## 12. Coherencia con las 26 decisiones aprobadas

### 12.1 Incorporación

Las 26 DP están incorporadas en sec. 5 y sec. 19; no se detectó una DP ausente ni duplicada. La v0.2 distingue decisión, regla derivada, verificación y residual. Es correcto y trazable. Siete se declaran cerradas sin residual (DP-01, DP-03, DP-04, DP-09, DP-14, DP-17, DP-20) y 19 con residual. La aprobación consta solo en el registro de decisiones, no en la propuesta.

### 12.2 Decisiones que introducen riesgo de seguridad

| DP | Decisión | Riesgo introducido | Tratamiento |
|---|---|---|---|
| DP-14 | RPO 24 h / RTO 8 h | Pérdida de hasta 24 h de firmas, aceptaciones y bitácora; continuidad de evidencia | RSF2-15; reducir RPO o aceptar riesgo documentado |
| DP-19 | Firma electrónica simple | No repudio débil si la cuenta se comparte o se compromete; no hay MFA en la firma | RSF2-05; MFA/step-up al firmar, evidencia de dispositivo/IP |
| DP-22 | Revisor/Auditor opcional | Concentración de la revisión y la auditoría en AC-01 | R-03 declarado; auditoría externa periódica o revisor obligatorio por contrato de alto valor |
| DP-24 | PDF y CSV | Inyección de fórmulas CSV; exportación de datos personales | RSF2-06; sanear CSV, minimizar, cifrar y limitar vigencia |
| DP-26 | Alertas configurables por evento | Una parte puede desactivar avisos críticos | RSF2-14; eventos obligatorios no desactivables |
| DP-02 | Administrador edita metadatos | Reapertura de autoaprobación si la lista de metadatos no se cierra | RP-03; doble control y lista cerrada |
| DP-04 | Reglas por módulo | Complejidad de implementación; omisiones en alcance/acta | RSF2-01/03; matriz por estado y por usuario |
| DP-06 | Soporte por tipo | Tipos sin soporte obligatorio pueden reproducir P-06 | RP-02; catálogo de tipos y mínimo obligatorio |
| DP-11 | Retención legal | Plazos sin definir; conflicto con bitácora inmutable | RSF2-07; RP-06 y política de archivo |
| DP-21 | Registrar y conciliar | Edición posterior a la conciliación | RSF2-01; inmutabilidad tras conciliar |
| DP-23 | Rol dual | Falta de DPA/instrucciones/subencargados | RSF2-08; documentar el encargo |
| DP-25 | Sesión/TLS estrictos | "Estricto" sin valores no es verificable | RSF2-05; RP-05 |

**Conclusión.** Ninguna decisión contradice la seguridad por sí misma; varias trasladan riesgo al diseño o a la operación. Las más sensibles para la aprobación son DP-14, DP-19, DP-22, DP-24 y DP-26, además de las residuales DP-02/04/06/11/21/23/25.

---

## 13. Otras comprobaciones

| Frente | Resultado | Observación |
|---|---|---|
| Autenticación | Parcial | F-01/RNF-01/CV-04; MFA privilegiado; faltan valores y MFA en firma. |
| Autorización | Parcial | RNF-02 y matriz por objeto; faltan estado, parte y usuarios distintos. |
| Validación de entradas | Parcial | Validaciones de negocio (secciones, criterios, fechas, montos, partes duplicadas); no hay requisitos de validación de contenido malicioso. |
| Inyección SQL | **No verificable** | No hay código, modelo físico ni tecnología; la política exige consultas parametrizadas/ORM seguro; debe verificarse en diseño/código. |
| XSS | **No verificable** | No hay código ni interfaz; no hay requisito de codificación de salida; riesgo en campos de contrato, observaciones y anotaciones. |
| CSRF | **No verificable** | No hay código; no hay requisito de token CSRF para acciones que cambian estado. |
| Protección de contraseñas | **Parcial / regresión** | RNF-01 perdió hash con sal y prohibición de texto plano (RSF2-11). |
| Cifrado en tránsito/reposo | Parcial | RNF-03 exige TLS y reposo, pero sin versión, cifrados, gestión de claves ni alcance exacto. |
| Secretos y variables de entorno | **No aplica / no verificable** | No hay código ni configuración; la política prohíbe secretos en código; se verificará en implementación. |
| Dependencias | **No aplica** | No hay dependencias en la propuesta funcional. |
| Configuraciones inseguras | **No verificable** | No hay infraestructura ni despliegue. |
| Manejo de errores | **Bajo** | Solo error genérico de login; falta error genérico de autorización, no revelar existencia de contratos y logs sin datos sensibles (RSF2-13). |
| Exposición de información | Parcial | Minimización en alertas/exportaciones; faltan clasificación, enmascaramiento y errores genéricos. |

---

## 14. Resultado final

### 14.1 Resultado

**NO CONFORME** desde seguridad y privacidad funcional.

No es **NO VERIFICABLE** porque el documento permite verificar el diseño funcional: la matriz, los controles, las reglas y los criterios son contrastables. Lo que no es verificable son los controles técnicos (TLS, cifrado, hashing, sello de tiempo, antimalware), que no existen en esta fase.

### 14.2 Motivos que impiden aprobar

1. **RSF2-01 (Alta):** objetos aprobados editables sin control de cambios ni versión nueva.
2. **RSF2-02 (Alta):** una parte puede editar datos, obligaciones y representantes de la otra.
3. **RSF2-03 (Alta):** bilateralidad y cierre no exigen usuarios/partes distintas; cierre unilateral sin regla.
4. **RSF2-04 (Alta):** no hay flujo de derechos del titular ni prueba de autorización/revocatoria.
5. **RSF2-05 (Media):** DP-25 sin valores ni controles de sesión, intentos y TLS; CV-04 solo MFA.
6. **RSF2-06 (Media):** exportación de reportes/bitácora, cifrado/vigencia y CSV sin control suficiente.
7. **RSF2-07 (Media):** integridad/sello de tiempo de bitácora sin mecanismo; retención vs inmutabilidad.
8. **RSF2-08 (Media):** privacidad operativa incompleta (sensibles, retención, DPA, subencargados).
9. **RSF2-09 (Media):** acceso de soporte sin objeto ni segunda aprobación; concentración administrativa.
10. **RSF2-10 (Media):** cobertura RSF sobreestimada y referencias CA-CTRL incorrectas.

### 14.3 Condiciones para un resultado CONFORME

1. Cerrar RSF2-01/02/03: permisos por estado y por parte, prohibición de doble membresía, bilateralidad y cierre con usuarios/partes distintas, CV y pruebas.
2. Cerrar RSF2-04 y RSF2-08: derechos del titular, base/prueba de autorización, clasificación de sensibles, retención ejecutable, DPA/instrucciones/subencargados y brechas; o restringir el MVP a datos no personales.
3. Cerrar RSF2-05: valores de RP-05 y CV de sesión, intentos, bloqueo, TLS y revocación; MFA en firma.
4. Cerrar RSF2-06: permiso de exportación por objeto, bitácora, cifrado/vigencia, saneamiento CSV y alerta por volumen.
5. Cerrar RSF2-07: mecanismo de integridad/sello de tiempo, verificación periódica, retención/archivo de bitácora y destrucción controlada.
6. Cerrar RSF2-09: objeto de acceso de soporte con segunda aprobación y personas distintas para las funciones administrativas.
7. Corregir RSF2-10: referencias CA-CTRL, taxonomía de cobertura y recuento RSF.
8. Restaurar RSF2-11 y resolver RSF2-12/13/14/15.

### 14.4 Lo que este informe no declara

- No declara que exista una vulnerabilidad explotable: no hay sistema.
- No declara que la propuesta sea insegura en su totalidad; reconoce mejoras sustanciales.
- No certifica seguridad, privacidad ni cumplimiento normativo.
- No aprueba la propuesta ni acepta riesgos en nombre del usuario.
- No sustituye la revisión jurídica, la revisión de arquitectura ni las pruebas de implementación.

---

## 15. Verificación del documento DOCX

| Comprobación | Resultado |
|---|---|
| Apertura del .docx | **Sí.** Se abrió como paquete ZIP y se extrajo word/document.xml. |
| Integridad del paquete | 6 entradas: [Content_Types].xml, _rels/.rels, word/document.xml, word/styles.xml, docProps/core.xml, docProps/app.xml. |
| Macros | **No.** No existe vbaProject.bin ni contenido VBA. |
| Relaciones externas | **No.** No hay relaciones externas en word/_rels/document.xml.rels (el archivo no existe o está vacío). |
| Tablas | 39 tablas. |
| Párrafos | 2.562 párrafos. |
| Texto extraído | 90.450 caracteres. |
| Identificadores | 23 RSF, 26 DP, 27 O, 15 CV, 8 AF, 27 CU, 23 RP. |
| Secciones clave | Sec. 9.2 Matriz de permisos, sec. 16 Cobertura RSF, sec. 17 AF-01 a AF-08 presentes. |
| Contraste con el .md | Coinciden los identificadores clave y las secciones verificadas; no se hizo comparación byte a byte de todo el texto. El .md es la referencia de contenido. |
| Modificación del original | **No.** El hash y el tamaño se registraron antes y después de la lectura; no cambiaron. |

**Declaración:** el .docx **pudo abrirse y verificarse** estructuralmente y por contenido clave. No se detectaron macros ni relaciones externas. La verificación no sustituye una revisión de accesibilidad, formato o integridad semántica completa del binario.

---

## 16. Declaración de independencia y no modificación

Este informe fue elaborado por el Agente de Seguridad como revisión independiente. No se modificó ninguno de los documentos revisados; solo se creó este archivo en resultados/auditorias/revision_seguridad_propuesta_funcional_v0.2.md. No se instalaron dependencias, no se ejecutaron pruebas destructivas y no se accedió a carpetas externas al proyecto. No se exponen secretos ni credenciales.

**Fin del informe - RSF-CT-2026-11-22-02. Resultado: NO CONFORME.**
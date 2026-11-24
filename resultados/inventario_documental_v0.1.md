# Inventario documental de ContratoTech — v0.1

| Campo | Valor |
|---|---|
| Proyecto | ContratoTech |
| Documento | Inventario documental |
| Versión | 0.1 |
| Fecha | 21 de noviembre de 2026 |
| Autor | Agente Orquestador |
| Estado | Borrador de trabajo. No aprobado. |
| Alcance | Inventario y diagnóstico. No desarrolla ni corrige documentos. |

> Revisión de solo lectura sobre la estructura existente. No se ejecutaron investigaciones externas ni se modificó ningún documento previo. El contenido de los archivos `.docx` no se verificó directamente.

## 1. Documentos existentes y estado

| # | Ruta | Tipo | Versión | Estado | Completitud |
|---|---|---|---|---|---|
| 1 | `AGENTS.md` | Instrucciones del proyecto | Vigente (21/11/2026) | Vigente | Completo |
| 2 | `configuracion/estandares_calidad_seguridad.md` | Política obligatoria | — | Vigente | No revisado en esta pasada |
| 3 | `resultados/analisis/investigacion_gestion_contratos_software_v0.1.md` | Investigación documental | 0.1 | Borrador, no validado | Completo (9 secciones) |
| 4 | `resultados/analisis/patrones_funcionales_gestion_contratos_v0.1.md` | Insumo funcional (CLM) | 0.1 | Insumo, no aprobado | Completo (6 secciones) |
| 5 | `resultados/analisis/informe_revision_requisitos_v0.2.md` | Revisión de requisitos | 0.2 | Cerrado con hallazgos | Completo (49 hallazgos) |
| 6 | `resultados/informes/ContratoTech_investigacion_gestion_contratos_v0.1.md` | Requisitos y catálogo | 0.1 | Superado por v0.2 | Completo, obsoleto |
| 7 | `resultados/informes/ContratoTech_investigacion_gestion_contratos_v0.2.md` | Requisitos y catálogo | 0.2 | Pendiente de aprobación | Completo (10 secciones + anexos A–H) |
| 8 | `resultados/informes/ContratoTech_Analisis_Requisitos_v0.2.docx` | Requisitos (binario) | 0.2 | No citado por ningún documento | **No verificado**; posible duplicado del #7 |
| 9 | `resultados/informes/ContratoTech_Informe_Auditoria_v0.1.docx` | Auditoría (binario) | 0.1 | No citado por la propuesta | **No verificado**; según auditoría v1.0 contiene AUD-01 a AUD-13 |
| 10 | `resultados/propuestas/ContratoTech_Organizacion_Funcional_y_Estructura_v0.1.md` | Organización funcional y MVP | 0.1 | **NO CONFORME**; no aprobada | Completa (535 líneas) |
| 11 | `resultados/auditorias/auditoria_propuesta_funcional_v0.1.md` | Auditoría | 0.1 | **Incompleto** | Stub de 11 líneas, sin hallazgos ni conclusión |
| 12 | `resultados/auditorias/revision_seguridad_propuesta_funcional_v0.1.md` | Revisión de seguridad | v0.1 del objeto | **NO CONFORME** | Completa (23 hallazgos RSF) |
| 13 | `resultados/auditorias/Auditoria_Organizacion_Funcional_ContratoTech_v1.0.md` | Auditoría independiente | 1.0 | **NO CONFORME** | Completa (8 hallazgos AF) |

## 2. Documentos faltantes

| # | Documento faltante | Ruta prevista | Bloquea |
|---|---|---|---|
| F-01 | Registro de aprobación de requisitos y alcance | `resultados/aprobaciones/aprobacion_requisitos.md` | Arquitectura y desarrollo |
| F-02 | Registro de aprobación de arquitectura | `resultados/aprobaciones/aprobacion_arquitectura.md` | Diseño y desarrollo |
| F-03 | Documento de arquitectura y tecnologías | `resultados/arquitectura/` | Diseño |
| F-04 | Diseño técnico (modelo de datos, API, interfaz) | `resultados/arquitectura/` o `proyectos/proyecto_actual/docs/` | Implementación |
| F-05 | Plan y casos de prueba | `resultados/pruebas/` | Verificación |
| F-06 | Evidencias de pruebas | `resultados/pruebas/` | Cierre |
| F-07 | Registro de decisiones del usuario (respuestas a DP-01 a DP-26) | `resultados/aprobaciones/` o `resultados/analisis/` | Requisitos y arquitectura |
| F-08 | Documentación técnica y manual de usuario | `plantillas/documentacion/` → `resultados/informes/` | Entrega |
| F-09 | Plantillas de requisitos, arquitectura y documentación | `plantillas/` | Estandarización |
| F-10 | Informe de auditoría final y de cierre | `resultados/auditorias/` | Cierre |

Además: `Documentos/entrada`, `Documentos/referencias`, `Documentos/procesados`, `resultados/arquitectura`, `resultados/pruebas`, `resultados/aprobaciones` y las 6 subcarpetas de `proyectos/proyecto_actual` están **vacías**.

## 3. Documentos que requieren correcciones

| # | Documento | Problema | Acción requerida |
|---|---|---|---|
| C-01 | Propuesta funcional v0.1 (#10) | AF-01 a AF-08 y RSF-01 a RSF-23 abiertos; cobertura nominal de RF-25; permisos con autoaprobación; bitácora abierta a todos | Corregir y emitir v0.2 |
| C-02 | Auditoría stub (#11) | 11 líneas, sin hallazgos ni conclusión | Completar o retirar con autorización |
| C-03 | Requisitos v0.1 (#6) | Superado por v0.2 | Marcar como obsoleto; no borrar |
| C-04 | DOCX de requisitos (#8) | Posible duplicado no citado del #7 | Reconciliar con el `.md` o retirar con autorización |
| C-05 | DOCX de auditoría (#9) | No citado por la propuesta (causa de AF-01) | Incorporarlo como fuente en la propuesta corregida |
| C-06 | Requisitos v0.2 (#7) | 26 DP abiertas; 20 hallazgos pendientes | Resolver DP y registrar decisiones |
| C-07 | Propuesta funcional (#10) | Declara seguridad y auditoría "no verificable" pese a que ambos informes existen | Corregir afirmación y trazabilidad |

## 4. Prioridad de elaboración

| Orden | Documento | Motivo |
|---|---|---|
| 1 | Registro de decisiones del usuario (F-07) | Desbloquea requisitos, propuesta y arquitectura |
| 2 | Propuesta funcional corregida v0.2 (C-01) | Cierra AF y RSF; habilita aprobación |
| 3 | Aprobación de requisitos y alcance (F-01) | Puerta obligatoria del flujo |
| 4 | Arquitectura y tecnologías (F-03) | Solo tras F-01 |
| 5 | Aprobación de arquitectura (F-02) | Puerta obligatoria |
| 6 | Diseño técnico (F-04) | Depende de arquitectura aprobada |
| 7 | Plan y casos de prueba (F-05) | Depende del diseño |
| 8 | Documentación de usuario (F-08) | Depende de implementación |
| 9 | Auditoría final (F-10) | Cierre |

## 5. Dependencias entre documentos

```
Investigación (#3) + Patrones (#4)
        └─> Requisitos v0.2 (#7) <─ Revisión (#5)
                 └─> Propuesta funcional (#10)
                          ├─> Auditoría (#13) y Seguridad (#12)
                          └─> Correcciones (C-01)
                                   └─> Aprobación de requisitos (F-01)
                                            └─> Arquitectura (F-03)
                                                     └─> Aprobación de arquitectura (F-02)
                                                              └─> Diseño (F-04)
                                                                       └─> Implementación
                                                                                └─> Pruebas (F-05/F-06)
                                                                                         └─> Auditoría final (F-10)
```

Dependencias críticas:
- La propuesta funcional depende de los requisitos v0.2 y de las decisiones DP.
- La aprobación de requisitos depende de la propuesta corregida y de las DP resueltas.
- La arquitectura depende de la aprobación de requisitos.
- El diseño depende de la aprobación de arquitectura.
- Las pruebas dependen de la implementación y del diseño.

## 6. Conclusión

La documentación cubre la fase de investigación, requisitos y organización funcional, pero **no existe ningún registro de aprobación** y la propuesta funcional está **NO CONFORME**. El primer documento a elaborar es el **registro de decisiones del usuario (F-07)**, seguido de la **propuesta funcional corregida v0.2**.

**Fin del inventario — v0.1. No aprueba documentos ni autoriza arquitectura o desarrollo.**

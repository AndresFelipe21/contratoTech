# Verificación técnica provisional — Módulo 2 (Expediente y versiones)

| Campo | Valor |
|---|---|
| Proyecto | ContratoTech |
| Documento | Verificación técnica provisional del módulo 2 |
| Versión | 0.1 |
| Fecha | 22 de noviembre de 2026 |
| Autor | Agente Orquestador |
| Estado | **Provisional. No sustituye Tester, Seguridad ni Auditoría independientes.** |
| Objeto | `proyectos/proyecto_actual/backend/` (identidad + expediente) |

> Las revisiones independientes siguen sin poder ejecutarse por límite del proveedor. Este documento registra la verificación del orquestador y **no simula** revisiones independientes.

## 1. Pruebas ejecutadas

| Comprobación | Comando | Resultado |
|---|---|---|
| Suite completa | `python -m unittest discover -s proyectos/proyecto_actual/tests -v` | **80 pruebas, 80 OK**, 9,455 s |
| Migración 001→002 sobre BD existente | Verificación del Desarrollador | Aplicada sin pérdida |
| `PRAGMA journal_mode` | Verificación del Desarrollador | `wal` |

## 2. Correcciones del módulo 1

| ID | Corrección | Estado |
|---|---|---|
| VP-S-01 | Validación de `Origin`/`Referer` en login | **Corregido** (residual: clientes sin cabeceras) |
| VP-S-04 | Protección del último administrador activo | **Corregido** con prueba |
| VP-A-01 | WAL activado en cada conexión | **Corregido** con prueba |

## 3. Revisión del módulo 2

### 3.1 Verificado como correcto

- Alta de contrato con partes, miembros y versión 1 en borrador.
- Código correlativo `CT-AAAA-NNNN` generado dentro de `BEGIN IMMEDIATE`.
- Versiones **append-only** por triggers: UPDATE y DELETE fallan.
- Contratos sin DELETE; cierre por estado.
- Activación con eventos `superseded` y `activated`; una sola versión vigente.
- Permisos por rol y por membresía; denegaciones auditadas.
- Aislamiento entre clientes; AC-01 lectura total.
- CSRF obligatorio en escrituras.
- Validación de partes (cliente y desarrollador obligatorios) y de miembros.
- Contenido canonizado y limitado a 32 KiB.

### 3.2 Hallazgos

| ID | Severidad | Hallazgo | Evidencia | Recomendación |
|---|---|---|---|---|
| VP2-01 | Media | **Activación concurrente sin control optimista:** el contrato y la versión se leen fuera de la transacción; `set_current_version` no compara la versión previa. Dos activaciones simultáneas pueden intercalarse y la última gana sin detectar conflicto. | `application/contract_service.py` líneas 381-404 | Añadir `WHERE current_version_number = ?` y fallar con 409 si cambió. |
| VP2-02 | Media | **Revelación de existencia:** un no miembro recibe 403 si conoce el ID; se distingue de un ID inexistente (404). | `contract_service.py` `_load`/`_deny` | Decidir entre 403 auditable o 404 para no revelar existencia. |
| VP2-03 | Media | **Sin modelo de organizaciones:** el creador puede añadir como miembro a cualquier usuario activo, sin consentimiento ni límite de organización. | `_prepare_members` líneas 495-513 | Introducir organización o invitación aceptada antes de producción. |
| VP2-04 | Baja | **Rollback implícito:** se puede activar una versión anterior y dejar la vigente atrás; no hay regla explícita. | `activate_version` | Documentar si el rollback está permitido y con qué motivo. |
| VP2-05 | Baja | **Base de copia ambigua:** si la vigente es anterior a la última versión, la nueva versión copia la vigente y no la última. | `create_version` líneas 314-339 | Definir la base (vigente o última) y documentarlo. |
| VP2-06 | Baja | El estado `closed` es terminal y no se puede reabrir; no hay excepción administrativa. | `update_contract` | Confirmar si se requiere reapertura con doble control. |

## 4. Coherencia documental

| Comprobación | Resultado |
|---|---|
| Documentación del módulo 2 | Creada: `docs/README_modulo_expediente.md` |
| Decisiones técnicas del módulo 2 | Creadas: `resultados/arquitectura/decisiones_tecnicas_modulo2_v0.1.md` |
| README de identidad actualizado (último administrador) | Corregido |
| Trazabilidad F-03/F-04/RF-03/04/05/RN-01/RN-02 | Presente en código, migración y pruebas |
| Registro de aprobación | No existe; no se creó |
| Documentos previos modificados | Ninguno |

## 5. Resultado

| Dimensión | Resultado |
|---|---|
| Pruebas funcionales | **CONFORME** (80/80) |
| Seguridad | **NO CONFORME provisional** (3 medios, 3 bajos) |
| Coherencia documental | **CONFORME provisional** |
| Revisiones independientes | **NO VERIFICABLE** |

El módulo 2 es funcional y trazable, pero no puede declararse estable hasta corregir VP2-01 y resolver VP2-02/VP2-03.

## 6. Decisión pendiente del usuario

**AC-03 (Desarrollador) no puede crear contratos** en la implementación. La matriz O-01 de la propuesta le concede "C". Es una decisión de alcance y permisos que requiere confirmación expresa.

## 7. Próximos pasos

1. Decidir si AC-03 puede crear contratos.
2. Corregir VP2-01 (control optimista de activación).
3. Resolver VP2-02 (403 vs 404) y VP2-03 (organizaciones).
4. Reintentar Tester, Seguridad y Auditor independientes.
5. Módulo 3: alcance, entregables y aceptación (F-05, F-06, F-07).

## 8. Adenda — 23 de noviembre de 2026

| Punto | Resolución |
|---|---|
| AC-03 y creación de contratos | **Resuelto por decisión del usuario (22/11/2026):** AC-03 puede crear contratos; implementado y probado. |
| VP2-01 (activación concurrente) | **Corregido:** `WHERE current_version_number = ?`; 409 `activation_conflict`; prueba añadida. |
| VP2-02 (403 vs 404) | Sigue pendiente de decisión. |
| VP2-03 (organizaciones) | Sigue pendiente; se traslada al módulo 3 como VP3-02. |
| Suite | 107 pruebas, 107 OK (82 previas + 25 del módulo 3). |

**Fin del informe provisional.**

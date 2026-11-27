# Verificación — cláusulas y condiciones por versión (v0.1)

| Campo | Valor |
|---|---|
| Proyecto | ContratoTech |
| Documento | Verificación de la implementación de cláusulas y condiciones |
| Versión | 0.1 |
| Fecha | 25 de noviembre de 2026 |
| Estado | **Implementado y verificado de forma provisional.** No sustituye Tester, Seguridad ni Auditoría independientes. |
| Base funcional | Propuesta v0.3, F-03/RF-03/RN-02 y acta de aprobación v1.1 |
| Alcance | Cláusulas estructuradas dentro de cada versión del contrato |

## 1. Qué se implementó

- `content.clauses` como lista ordenada por posición, con `key` opcional,
  `type` (`clause`/`condition`), `title`, `text` y `required`.
- Validación y normalización en el backend al crear contrato y al crear versión.
- Compatibilidad con versiones heredadas basadas solo en `content.sections`.
- Editor de cláusulas en el alta y en la nueva versión, con tipo, clave, título,
  texto, obligatoriedad y botones Subir/Bajar/Quitar.
- Renderizado en el detalle de versión con número, tipo, clave, obligatoriedad,
  título y texto (conserva saltos de línea).
- Detección de cláusulas abusivas sobre `clauses`, además de `sections`.

No se añadieron requisitos, reglas legales ni dependencias.

## 2. Archivos

| Archivo | Cambio |
|---|---|
| `proyectos/proyecto_actual/backend/contrato_tech/domain/contracts.py` | Constantes, `validate_clauses` y normalización en `serialize_content` |
| `proyectos/proyecto_actual/backend/contrato_tech/domain/legal.py` | Advertencias legales sobre `clauses` |
| `proyectos/proyecto_actual/backend/contrato_tech/application/legal_service.py` | Corrección de `get_by_id` → `get` en cuatro llamadas |
| `proyectos/proyecto_actual/backend/contrato_tech/infrastructure/contract_repositories.py` | Nuevo `member_role` |
| `proyectos/proyecto_actual/frontend/js/forms.js` | `clausesFromContent` y `clausesEditor` |
| `proyectos/proyecto_actual/frontend/js/views/contract_create.js` | Alta con cláusulas desde el catálogo |
| `proyectos/proyecto_actual/frontend/js/views/contract_detail.js` | Render y nueva versión con cláusulas |
| `proyectos/proyecto_actual/tests/test_clauses.py` | Siete pruebas nuevas |
| `proyectos/proyecto_actual/docs/README_modulo_expediente.md` | Contrato de API y reglas |
| `proyectos/proyecto_actual/docs/README_frontend.md` | Vistas, trazabilidad y verificación |
| `resultados/arquitectura/decisiones_tecnicas_modulo2_v0.1.md` | DM2-16 a DM2-18 |

## 3. Pruebas ejecutadas

| Comprobación | Resultado |
|---|---|
| `python -m unittest discover -s proyectos/proyecto_actual/tests -p "test_clauses.py" -v` | **7/7 OK** |
| `python -m unittest discover -s proyectos/proyecto_actual/tests -v` | **136/142 OK**; 6 fallos ajenos a cláusulas (detalle abajo) |
| `node --check` en `forms.js`, `contract_create.js`, `contract_detail.js` | OK |
| Navegador con base temporal (`127.0.0.1:8091`) | Alta, render, nueva versión y conservación de v1 |

Fallos ajenos detectados en la suite completa:

1. `test_legal_compliance` (4 errores): usa `create_contract` y `self.client`,
   helpers que no existen en las pruebas actuales.
2. `test_contracts.ContractClausesAndDeleteTest.test_eliminar_borrador_y_proteger_activo`:
   usa `self.create_contract`, helper ausente.
3. `test_contracts.ContractVersionTest.test_versiones_son_inmutables`: espera que
   DELETE de versiones falle, pero la migración 004 permite borrar borradores.

No se corrigieron para no alterar pruebas del módulo 4 sin autorización.

## 4. Verificación en navegador

Base temporal: `C:\Users\fcast\AppData\Local\Temp\opencode\contratotech_clauses_test\clauses.db`.
La base real del proyecto no se tocó.

1. Alta de contrato: siete cláusulas obligatorias precargadas desde
   `GET /contracts/clauses` (objeto, alcance, propiedad intelectual, pagos,
   garantías, confidencialidad, protección de datos).
2. La segunda cláusula se cambió a `condition` y el texto de la primera se envió
   con salto de línea.
3. El detalle de la versión mostró: orden 1–7, tipo «Cláusula»/«Condición»,
   etiqueta «Obligatoria», clave, título y texto con salto de línea.
4. «Nueva versión» precargó las siete cláusulas con su tipo y contenido.
5. Al guardar la versión 2, el historial mostró dos versiones y el detalle de v2
   reflejó el título ajustado; v1 conservó su contenido original.

## 5. Pendientes y límites

- El backend valida la estructura, pero no exige que estén todas las cláusulas
  obligatorias del catálogo (RP-04/RN-02).
- No hay biblioteca legal versionada ni plantillas por tipo de contrato.
- El orden es la posición en la lista; no se admiten dos cláusulas con la misma
  `key` dentro de una versión.
- Persisten los fallos de prueba del módulo 4 indicados arriba.
- Revisiones independientes de Tester, Seguridad y Auditoría siguen no
  verificables por límite del proveedor.
- No se hizo commit, push ni despliegue.

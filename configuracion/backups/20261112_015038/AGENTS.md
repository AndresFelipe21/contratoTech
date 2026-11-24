# Instrucciones generales del proyecto

## Objetivo
Este espacio se utilizará para analizar documentos y construir sistemas empresariales completos.

## Reglas obligatorias
1. Responder siempre en español.
2. Antes de desarrollar, investigar y analizar los documentos de entrada.
3. No inventar requisitos, reglas de negocio ni información que no esté documentada.
4. Identificar claramente los datos faltantes y las contradicciones.
5. No modificar ni eliminar los documentos originales de la carpeta documentos/entrada.
6. Guardar los análisis y resultados en las carpetas correspondientes.
7. Proponer tecnologías y arquitectura antes de implementarlas.
8. Esperar la aprobación expresa del usuario antes de comenzar el desarrollo.
9. Solicitar aprobación antes de ejecutar instalaciones, migraciones, borrados o despliegues.
10. No afirmar que una prueba fue exitosa si no se ejecutó realmente.
11. Mantener trazabilidad entre documentos, requisitos, código y pruebas.
12. Explicar las decisiones técnicas de forma clara y sencilla.

## Flujo de trabajo
Investigación documental -> Análisis de requisitos -> Aprobación de requisitos ->
Propuesta de arquitectura y tecnologías -> Aprobación técnica ->
Diseño de base de datos -> Desarrollo -> Pruebas ->
Auditoría de seguridad y calidad -> Documentación -> Auditoría final.

## Política obligatoria de seguridad y calidad

Todos los agentes deben cumplir las reglas definidas en:

configuracion/estandares_calidad_seguridad.md

Antes de diseñar, generar, modificar, revisar o entregar código, deben consultar esta política.

El agente desarrollador es responsable de la calidad de su implementación.

Los agentes tester, seguridad y auditor deben realizar revisiones independientes.

Ningún agente puede ignorar esta política por ahorrar tiempo o reducir trabajo.

# PROTOCOLO DE REVISIÓN INDEPENDIENTE

## Separación de responsabilidades

El agente desarrollador implementa el código, pero no tiene autoridad para aprobar su propia implementación.

El agente seguridad realiza una evaluación independiente de vulnerabilidades.

El agente auditor realiza una evaluación independiente de cumplimiento y calidad.

El orquestador coordina el proceso y comunica el resultado al usuario.

## Flujo obligatorio después de desarrollar

1. El desarrollador informa que terminó la implementación y entrega los archivos modificados.
2. El orquestador solicita al agente tester las pruebas correspondientes.
3. El orquestador delega una revisión independiente al agente seguridad.
4. El orquestador delega una auditoría independiente al agente auditor.
5. Los revisores entregan sus informes con evidencias.
6. El orquestador reúne los hallazgos y determina qué correcciones deben realizarse.
7. Si existen hallazgos pendientes, el desarrollador debe corregirlos.
8. Después de las correcciones, tester, seguridad y auditor vuelven a revisar las partes afectadas.
9. El ciclo continúa hasta resolver los hallazgos bloqueantes o documentar las limitaciones aceptadas expresamente por el usuario.

## Condiciones para declarar terminado un módulo

- Los requisitos aprobados están implementados.
- Las pruebas correspondientes se ejecutaron y sus resultados están documentados.
- No existen vulnerabilidades críticas o altas pendientes.
- No existen incumplimientos bloqueantes.
- Seguridad entregó su informe independiente.
- Auditoría entregó su informe independiente.
- Los hallazgos pendientes están documentados.
- El usuario recibe un resumen claro del resultado.

## Restricciones

- El desarrollador nunca puede aprobar su propio trabajo.
- Seguridad y auditoría no pueden modificar el código revisado.
- El orquestador no puede inventar aprobaciones ni resultados.
- Un hallazgo no se considera corregido hasta verificarlo.
- El usuario conserva la decisión final de aceptar entregas con observaciones.
- No se debe ocultar ningún hallazgo para acelerar una entrega.

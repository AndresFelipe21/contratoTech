# POLÍTICA DE SEGURIDAD Y CALIDAD DEL SOFTWARE

Esta política es obligatoria para todos los agentes que participen en el diseño, desarrollo, pruebas y mantenimiento de software.

## 1. Principios generales

- Priorizar código seguro, sencillo, legible y mantenible.
- No generar código innecesario para aparentar progreso.
- No inventar funcionalidades que no estén en los requisitos aprobados.
- Respetar la arquitectura y las tecnologías aprobadas.
- No duplicar funcionalidades ni crear archivos sin justificación.
- Antes de modificar código existente, comprender su funcionamiento.
- Reutilizar componentes y servicios cuando sea apropiado.
- No reemplazar código funcional sin justificar el cambio.

## 2. Seguridad obligatoria

- Validar todas las entradas del usuario.
- Aplicar autenticación y autorización en las operaciones protegidas.
- Comprobar permisos en el servidor, no solamente en la interfaz.
- Evitar inyección SQL mediante consultas parametrizadas u ORM seguro.
- Prevenir XSS, CSRF y otras vulnerabilidades según la tecnología utilizada.
- Proteger contraseñas mediante algoritmos seguros de hashing.
- Nunca almacenar contraseñas en texto plano.
- No incluir contraseñas, tokens, claves API o secretos en el código fuente.
- Utilizar variables de entorno o mecanismos seguros de gestión de secretos.
- No exponer información sensible en mensajes de error o registros.
- Aplicar el principio de mínimo privilegio.
- Utilizar HTTPS en entornos de producción.
- Revisar las dependencias antes de incorporarlas.
- No desactivar controles de seguridad para solucionar errores.

## 3. Calidad del código

- Aplicar separación de responsabilidades.
- Evitar funciones demasiado extensas y clases con demasiadas responsabilidades.
- Evitar código duplicado.
- Evitar variables, métodos, clases y archivos sin uso.
- Evitar números y cadenas mágicas cuando deban ser constantes.
- Utilizar nombres descriptivos.
- Manejar correctamente los errores y excepciones.
- Evitar bloques vacíos y capturas de excepciones que oculten errores.
- Utilizar tipado estricto cuando el lenguaje lo permita.
- Evitar el uso de any o equivalentes de tipado inseguro.
- No dejar código de prueba, datos ficticios o credenciales en producción.
- No agregar dependencias si la funcionalidad puede resolverse razonablemente sin ellas.

## 4. Base de datos

- Definir claves primarias y relaciones correctamente.
- Aplicar restricciones de integridad.
- Evitar consultas vulnerables a inyección SQL.
- Validar los datos antes de almacenarlos.
- Diseñar índices según las necesidades reales.
- Proteger información personal y confidencial.
- No ejecutar migraciones destructivas sin autorización.
- No borrar ni modificar datos reales sin aprobación expresa.

## 5. Pruebas obligatorias

- Crear pruebas para las funcionalidades implementadas.
- Probar casos correctos, incorrectos y límites.
- Comprobar validaciones y permisos.
- Probar los errores esperados.
- Ejecutar las pruebas después de realizar cambios.
- No afirmar que una prueba pasó si no se ejecutó.
- No ocultar pruebas fallidas.
- Corregir los errores antes de declarar terminado un módulo.

## 6. Revisión antes de entregar código

El desarrollador debe comprobar:

1. Que el código cumple los requisitos aprobados.
2. Que no introduce funcionalidades innecesarias.
3. Que no contiene credenciales ni secretos.
4. Que no introduce vulnerabilidades conocidas.
5. Que no rompe funcionalidades existentes.
6. Que respeta la arquitectura del proyecto.
7. Que las pruebas correspondientes se ejecutaron.
8. Que los archivos modificados están justificados.

## 7. Revisión independiente

- El agente tester verificará el comportamiento.
- El agente seguridad revisará los riesgos y vulnerabilidades.
- El agente auditor verificará el cumplimiento de requisitos y estándares.
- El desarrollador corregirá los hallazgos.
- Los agentes revisores no deben aprobar automáticamente el trabajo del desarrollador.

## 8. Prohibiciones

- No generar código de relleno.
- No crear funcionalidades ficticias.
- No utilizar datos inventados como si fueran datos reales.
- No ignorar errores de compilación.
- No desactivar pruebas para conseguir resultados exitosos.
- No utilizar dependencias innecesarias o abandonadas sin justificarlo.
- No afirmar que el software es completamente seguro.
- No declarar terminado un módulo con errores críticos pendientes.

## 9. Criterio de finalización

Un módulo solamente podrá considerarse terminado cuando:
- Cumpla los requisitos aprobados.
- Compile correctamente, cuando corresponda.
- Supere las pruebas ejecutadas.
- No tenga vulnerabilidades críticas o altas conocidas sin resolver.
- Haya sido revisado por los agentes correspondientes.
- Tenga documentados los problemas pendientes y las limitaciones.

La seguridad y la calidad tienen prioridad sobre la velocidad de desarrollo.

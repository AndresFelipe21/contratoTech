# Autorización de desarrollo provisional — ContratoTech

| Campo | Valor |
|---|---|
| Proyecto | ContratoTech |
| Documento | Autorización de desarrollo con documentación provisional |
| Fecha | 22 de noviembre de 2026 |
| Otorgada por | Usuario (único aprobador) |
| Registrada por | Agente Orquestador |
| Estado | **Vigente como autorización provisional. No es aprobación de requisitos ni de arquitectura.** |

## 1. Instrucción del usuario

El usuario instruyó iniciar el desarrollo técnico del MVP aunque la documentación funcional no esté aprobada, con soluciones provisionales documentadas, sin instalar dependencias, sin migraciones destructivas y sin publicar el proyecto.

## 2. Alcance de la autorización

- Permite crear código, pruebas y documentación técnica **provisional** en `proyectos/proyecto_actual` y `resultados/arquitectura`.
- Permite implementar por módulos pequeños y verificables.
- **No** aprueba los requisitos v0.2, la propuesta funcional v0.2 ni la arquitectura.
- **No** cierra los hallazgos AF-01 a AF-08 ni RSF-01 a RSF-23.
- **No** autoriza instalaciones, migraciones destructivas, despliegues ni publicación.
- **No** convierte en definitiva ninguna decisión técnica provisional.

## 3. Condiciones

1. Toda decisión técnica provisional se registra con su motivo, consecuencia y estado.
2. Todo requisito implementado conserva trazabilidad a RF/F/RN/CU.
3. Lo no aprobado se marca como provisional en código y documentación.
4. Los documentos originales y versiones anteriores no se modifican.
5. Tester, Seguridad y Auditor revisan de forma independiente antes de considerar estable un módulo.

## 4. Riesgos asumidos y documentados

| Riesgo | Consecuencia |
|---|---|
| Requisitos no aprobados | El alcance puede cambiar y invalidar implementación. |
| Auditoría y seguridad NO CONFORME | Se implementa sobre una base con hallazgos abiertos. |
| Decisiones técnicas provisionales | Pueden requerir retrabajo. |
| Sin arquitectura aprobada | La estructura puede cambiar antes de producción. |

## 5. Vigencia

La autorización se mantiene hasta que el usuario la revoque, apruebe formalmente requisitos y arquitectura, o se alcance un hito que requiera decisión expresa.

**No sustituye los registros `aprobacion_requisitos.md` ni `aprobacion_arquitectura.md`, que no existen.**

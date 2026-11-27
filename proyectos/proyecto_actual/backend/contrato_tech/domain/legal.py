"""Modelo de dominio del modulo 4: cumplimiento normativo, evidencia digital y PQRS.

Reglas puras: sin base de datos, sin HTTP y sin acceso al reloj del sistema.
Trazabilidad: Const. Arts. 15, 16, 78, 334-335; Ley 1581/2012; Decreto 1377/2013;
Ley 527/1999; Decreto 2364/2012; Ley 1480/2011; Ley 2439/2024; Ley 23/1982;
Decisión Andina 351/1993; Decisión Andina 486/2000; Ley 1915/2018; Circular SIC 002/2024.
"""

from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Any, Mapping

from contrato_tech.domain.identity import ConflictError, ValidationError, to_iso

PRIVACY_POLICY_VERSION = "2026.11"
DEFAULT_CONSENT_PURPOSE = (
    "Gestion de cuenta, celebracion y seguimiento de contratos de software, "
    "entregables, firmas electronicas y atencion de PQRS."
)
DEFAULT_SIGNATURE_CONSENT_PREFIX = (
    "Acepto electronicamente el contenido integro de la version del contrato"
)

RADICADO_PATTERN = re.compile(r"^PQRS-(?P<year>[0-9]{4})-(?P<seq>[0-9]{4})$")
RADICADO_MAX_SEQUENCE = 9999

SUBJECT_MIN_LENGTH = 5
SUBJECT_MAX_LENGTH = 200
DESCRIPTION_MIN_LENGTH = 10
DESCRIPTION_MAX_LENGTH = 4_000
RESPONSE_MIN_LENGTH = 5
RESPONSE_MAX_LENGTH = 4_000
CONSENT_TEXT_MIN_LENGTH = 10
CONSENT_TEXT_MAX_LENGTH = 1_000

ALREADY_SIGNED_CODE = "version_already_signed"
ALREADY_SIGNED_MESSAGE = "El usuario ya firmo electronicamente esta version."


class PqrsCategory(str, Enum):
    PETICION = "peticion"
    QUEJA = "queja"
    RECLAMO_GARANTIA = "reclamo_garantia"
    RETRACTO = "retracto"
    REVERSION_PAGO = "reversion_pago"
    HABEAS_DATA = "habeas_data"
    PROPIEDAD_INTELECTUAL = "propiedad_intelectual"


class PqrsStatus(str, Enum):
    RADICADA = "radicada"
    EN_TRAMITE = "en_tramite"
    RESUELTA = "resuelta"
    CERRADA = "cerrada"


class LegalAuditAction(str, Enum):
    PRIVACY_CONSENT_RECORDED = "privacy_consent_recorded"
    PROFILE_RECTIFIED = "profile_rectified"
    PERSONAL_DATA_EXPORTED = "personal_data_exported"
    VERSION_SIGNED = "contract_version_signed"
    PQRS_CREATED = "pqrs_created"
    PQRS_UPDATED = "pqrs_updated"
    AUDIT_CHAIN_VERIFIED = "audit_chain_verified"


LEGAL_NOTICES: dict[str, object] = {
    "policy_version": PRIVACY_POLICY_VERSION,
    "privacy_policy": {
        "title": "Politica de Tratamiento de Datos Personales y Habeas Data",
        "norms": [
            "Constitucion Politica de Colombia, Arts. 15 y 16",
            "Ley 1581 de 2012 (Arts. 2, 4, 5, 8, 9, 10, 17, 18, 23, 25, 26)",
            "Decreto 1377 de 2013 / Decreto 1074 de 2015 (Art. 25)",
            "Circular Externa 002 de 2024 de la SIC (IA y datos personales)",
        ],
        "summary": (
            "Los datos personales (nombre, correo, identificacion fiscal y registros "
            "de firma) se tratan con autorizacion previa, expresa e informada para "
            "gestionar contratos, entregables, evidencia digital y PQRS. Los titulares "
            "pueden conocer, actualizar, rectificar y exportar sus datos desde su "
            "perfil o radicar solicitudes mediante el canal PQRS."
        ),
        "ai_and_sensitive_data": (
            "Conforme a la Circular Externa 002 de 2024 de la SIC y el Art. 5 de la "
            "Ley 1581 de 2012, no se utilizan datos personales, imagen, voz ni datos "
            "biometricos para entrenamiento de modelos de IA sin autorizacion expresa "
            "e informada; el acceso publico a un dato no implica naturaleza publica."
        ),
    },
    "ecommerce_and_consumer": {
        "title": "Informacion al Consumidor, Garantia Legal, Retracto y PQRS",
        "norms": [
            "Constitucion Politica de Colombia, Art. 78",
            "Ley 1480 de 2011 (Arts. 6-8, 29-30, 42-43, 47, 49-51, 53)",
            "Ley 2439 de 2024 (Arts. 3, 4, 6)",
            "Decreto 587 de 2016 / Decreto 1074 de 2015 (Reversion de pagos)",
        ],
        "summary": (
            "ContratoTech provee informacion veraz y verificable sobre su alcance. "
            "Cuando exista relacion de consumo, aplican las reglas de garantia legal "
            "supletiva (Ley 1480 Arts. 6-8), derecho de retracto dentro de 5 dias "
            "habiles con reembolso maximo en 15 dias calendario (Art. 47 y Ley 2439 "
            "Art. 3), reversion de pagos por fraude o incumplimiento (Art. 51) y "
            "prohibicion de clausulas abusivas (Arts. 42-43). El canal PQRS genera "
            "numero de radicado, fecha y hora para seguimiento."
        ),
    },
    "electronic_evidence": {
        "title": "Mensajes de Datos, Integridad y Firma Electronica",
        "norms": [
            "Ley 527 de 1999 (Arts. 5, 7, 8, 10 y 28)",
            "Decreto 2364 de 2012 (compilado en Decreto 1074 de 2015)",
            "Decreto 333 de 2014 (Entidades de certificacion digital)",
        ],
        "summary": (
            "Las versiones contractuales, bitacoras y firmas electronicas conservan "
            "integridad mediante resumenes criptograficos SHA-256, sellado temporal "
            "UTC, identificacion del firmante y trazabilidad append-only."
        ),
    },
    "intellectual_property": {
        "title": "Propiedad Intelectual, Marcas e IA",
        "norms": [
            "Ley 23 de 1982, Decisión Andina 351 de 1993, Ley 44 de 1993, Ley 1915 de 2018",
            "Decision Andina 486 de 2000 (Propiedad Industrial y Marcas)",
            "Codigo Penal Arts. 271, 272 y 306",
        ],
        "summary": (
            "Los contratos distinguen derechos morales irrenunciables y derechos "
            "patrimoniales sobre software, exigen respeto a licencias de terceros y "
            "marcas registradas, y documentan el aporte creativo humano cuando se "
            "emplean herramientas de apoyo con IA."
        ),
    },
    "fintech_disclaimer": {
        "title": "Deslinde de Actividad Financiera y Pagos",
        "norms": [
            "Constitucion Politica de Colombia, Arts. 334 y 335",
            "Ley 1328 de 2009, Ley 1735 de 2014 (SEDPE), Decreto 1357 de 2018",
            "Ley 1266 de 2008 y Ley 2157 de 2021 (Habeas data financiero)",
            "Codigo Penal Arts. 316 y 316A",
        ],
        "summary": (
            "ContratoTech es una plataforma de gestion documental y contractual. "
            "No capta, custodia ni intermedia recursos del publico, no opera "
            "billeteras ni financiacion colaborativa, ni realiza reportes a "
            "centrales de riesgo. Los pagos pactados se ejecutan directamente "
            "entre Cliente y Desarrollador."
        ),
    },
}

_ABUSIVE_PATTERNS: tuple[tuple[re.Pattern[str], str, str], ...] = (
    (
        re.compile(r"exoneraci[oó]n\s+total\s+de\s+responsabilidad|sin\s+responsabilidad\s+alguna", re.I),
        "Ley 1480 de 2011, Arts. 42 y 43",
        "Posible clausula de exoneracion total de responsabilidad (riesgo de ineficacia de pleno derecho en relaciones de consumo).",
    ),
    (
        re.compile(r"renuncia\s+(?:al|a\s+su)\s+derecho\s+de\s+retracto|renuncia\s+a\s+la\s+reversi[oó]n", re.I),
        "Ley 1480 de 2011, Arts. 42, 43, 47 y 51; Ley 2439 de 2024",
        "Posible renuncia anticipada al derecho de retracto o reversion de pago.",
    ),
    (
        re.compile(r"sin\s+garant[ií]a\s+alguna|renuncia\s+a\s+toda\s+garant[ií]a", re.I),
        "Ley 1480 de 2011, Arts. 6, 7, 8 y 43",
        "Posible exclusion de la garantia legal minima de calidad e idoneidad.",
    ),
    (
        re.compile(r"cesi[oó]n\s+de\s+derechos\s+morales|renuncia\s+a\s+derechos\s+morales", re.I),
        "Ley 23 de 1982, Art. 30; Decision Andina 351 de 1993, Art. 11",
        "Los derechos morales de autor son inalienables e irrenunciables; solo pueden cederse derechos patrimoniales.",
    ),
)


def compute_document_sha256(
    *, title: str, scope_summary: str, content: Mapping[str, Any]
) -> str:
    """Hash SHA-256 canonico del contenido de una version contractual (Ley 527/1999)."""
    canonical = json.dumps(
        {
            "title": title,
            "scope_summary": scope_summary,
            "content": dict(content),
        },
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def compute_evidence_hash(
    *,
    contract_id: str,
    version_number: int,
    user_id: str,
    document_hash: str,
    consent_text: str,
    signed_at: str,
) -> str:
    payload = json.dumps(
        {
            "contract_id": contract_id,
            "version_number": version_number,
            "user_id": user_id,
            "document_hash": document_hash,
            "consent_text": consent_text,
            "signed_at": signed_at,
        },
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
    )
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def detect_abusive_clause_warnings(content: Mapping[str, Any]) -> list[dict[str, str]]:
    """Detecta expresiones de alto riesgo legal en clausulas y secciones."""
    warnings: list[dict[str, str]] = []
    if not isinstance(content, Mapping):
        return warnings
    entries: list[tuple[str, str]] = []
    sections = content.get("sections")
    if isinstance(sections, list):
        for section in sections:
            if not isinstance(section, Mapping):
                continue
            entries.append(
                (
                    str(section.get("key") or "seccion"),
                    str(section.get("text") or ""),
                )
            )
    clauses = content.get("clauses")
    if isinstance(clauses, list):
        for clause in clauses:
            if not isinstance(clause, Mapping):
                continue
            label = str(clause.get("key") or clause.get("title") or "clausula")
            entries.append(
                (
                    label,
                    f"{clause.get('title') or ''}\n{clause.get('text') or ''}",
                )
            )
    for key, text in entries:
        for pattern, norm, message in _ABUSIVE_PATTERNS:
            if pattern.search(text):
                warnings.append({"section": key, "norm": norm, "message": message})
    return warnings


def _clean_text(raw: object, *, field_name: str, minimum: int, maximum: int) -> str:
    if not isinstance(raw, str):
        raise ValidationError(f"{field_name} es obligatorio.")
    value = " ".join(raw.split())
    if not minimum <= len(value) <= maximum:
        raise ValidationError(
            f"{field_name} debe tener entre {minimum} y {maximum} caracteres."
        )
    if any(unicodedata.category(char).startswith("C") for char in value):
        raise ValidationError(f"{field_name} contiene caracteres no permitidos.")
    return value


def validate_pqrs_subject(raw: object) -> str:
    return _clean_text(
        raw, field_name="El asunto", minimum=SUBJECT_MIN_LENGTH, maximum=SUBJECT_MAX_LENGTH
    )


def validate_pqrs_description(raw: object) -> str:
    return _clean_text(
        raw,
        field_name="La descripcion",
        minimum=DESCRIPTION_MIN_LENGTH,
        maximum=DESCRIPTION_MAX_LENGTH,
    )


def validate_pqrs_response(raw: object) -> str:
    return _clean_text(
        raw,
        field_name="La respuesta",
        minimum=RESPONSE_MIN_LENGTH,
        maximum=RESPONSE_MAX_LENGTH,
    )


def validate_consent_text(raw: object, *, version_number: int) -> str:
    if raw is None or (isinstance(raw, str) and not raw.strip()):
        return f"{DEFAULT_SIGNATURE_CONSENT_PREFIX} v{version_number}."
    return _clean_text(
        raw,
        field_name="El texto de aceptacion",
        minimum=CONSENT_TEXT_MIN_LENGTH,
        maximum=CONSENT_TEXT_MAX_LENGTH,
    )


def parse_pqrs_category(raw: object) -> PqrsCategory:
    if isinstance(raw, PqrsCategory):
        return raw
    if isinstance(raw, str):
        try:
            return PqrsCategory(raw.strip().lower())
        except ValueError:
            pass
    raise ValidationError("Categoria de PQRS no valida.")


def parse_pqrs_status(raw: object) -> PqrsStatus:
    if isinstance(raw, PqrsStatus):
        return raw
    if isinstance(raw, str):
        try:
            return PqrsStatus(raw.strip().lower())
        except ValueError:
            pass
    raise ValidationError(
        "Estado de PQRS no valido. Use radicada, en_tramite, resuelta o cerrada."
    )


def format_radicado(year: int, sequence: int) -> str:
    if not 1 <= sequence <= RADICADO_MAX_SEQUENCE:
        raise ConflictError(
            "Se agoto la numeracion de radicados PQRS para el anio.",
            code="radicado_exhausted",
        )
    return f"PQRS-{year:04d}-{sequence:04d}"


def radicado_sequence(radicado: str) -> int:
    match = RADICADO_PATTERN.match(radicado)
    if match is None:
        raise ValueError(f"Radicado no valido: {radicado}")
    return int(match.group("seq"))


@dataclass(frozen=True)
class UserConsent:
    id: str
    user_id: str
    policy_version: str
    purpose: str
    accepted_at: datetime
    ip: str | None
    user_agent: str | None

    def public_dict(self) -> dict[str, object]:
        return {
            "id": self.id,
            "user_id": self.user_id,
            "policy_version": self.policy_version,
            "purpose": self.purpose,
            "accepted_at": to_iso(self.accepted_at),
        }


@dataclass(frozen=True)
class ContractSignature:
    id: str
    contract_id: str
    version_number: int
    user_id: str
    signer_role: str
    signer_name: str
    signer_email: str
    signature_method: str
    document_hash: str
    consent_text: str
    evidence_hash: str
    ip: str | None
    user_agent: str | None
    signed_at: datetime

    def public_dict(self) -> dict[str, object]:
        return {
            "id": self.id,
            "contract_id": self.contract_id,
            "version_number": self.version_number,
            "user_id": self.user_id,
            "signer_role": self.signer_role,
            "signer_name": self.signer_name,
            "signer_email": self.signer_email,
            "signature_method": self.signature_method,
            "document_hash": self.document_hash,
            "consent_text": self.consent_text,
            "evidence_hash": self.evidence_hash,
            "signed_at": to_iso(self.signed_at),
        }


@dataclass(frozen=True)
class PqrsTicket:
    id: str
    radicado: str
    user_id: str
    contract_id: str | None
    category: PqrsCategory
    subject: str
    description: str
    status: PqrsStatus
    response_text: str | None
    responded_by: str | None
    responded_at: datetime | None
    created_at: datetime
    updated_at: datetime

    def public_dict(self) -> dict[str, object]:
        return {
            "id": self.id,
            "radicado": self.radicado,
            "user_id": self.user_id,
            "contract_id": self.contract_id,
            "category": self.category.value,
            "subject": self.subject,
            "description": self.description,
            "status": self.status.value,
            "response_text": self.response_text,
            "responded_by": self.responded_by,
            "responded_at": to_iso(self.responded_at) if self.responded_at else None,
            "created_at": to_iso(self.created_at),
            "updated_at": to_iso(self.updated_at),
        }

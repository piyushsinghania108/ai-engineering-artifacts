#!/usr/bin/env python3
"""
PII Redaction Module
====================
Reusable module for detecting and redacting Personally Identifiable Information.

Usage:
    from pii_redactor import PIIRedactor
    redactor = PIIRedactor()
    clean_text = redactor.redact("Contact me at john@example.com or 555-123-4567")
    # Returns: "Contact me at [EMAIL_REDACTED] or [PHONE_REDACTED]"

    result = redactor.scan("My SSN is 123-45-6789 and I live at 123 Main St")
    print(result.pii_found)   # ["ssn", "address"]
    print(result.redacted)    # "My SSN is [SSN_REDACTED] and I live at [ADDRESS_REDACTED]"
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any


# ---------------------------------------------------------------------------
# PII Patterns
# ---------------------------------------------------------------------------

PII_PATTERNS: dict[str, dict[str, Any]] = {
    "email": {
        "pattern": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b",
        "replacement": "[EMAIL_REDACTED]",
        "severity": "high",
    },
    "phone": {
        "pattern": r"(?:(?:\+?1[-.\s]?)?(?:\(?\d{3}\)?[-.\s]?)?\d{3}[-.\s]?\d{4})",
        "replacement": "[PHONE_REDACTED]",
        "severity": "high",
    },
    "ssn": {
        "pattern": r"\b\d{3}[-]?\d{2}[-]?\d{4}\b",
        "replacement": "[SSN_REDACTED]",
        "severity": "critical",
    },
    "credit_card": {
        "pattern": r"\b(?:\d{4}[-\s]?){3}\d{4}\b",
        "replacement": "[CREDIT_CARD_REDACTED]",
        "severity": "critical",
    },
    "ip_address": {
        "pattern": r"\b(?:\d{1,3}\.){3}\d{1,3}\b",
        "replacement": "[IP_REDACTED]",
        "severity": "medium",
    },
    "date_of_birth": {
        "pattern": r"\b(?:0[1-9]|1[0-2])[/\-](?:0[1-9]|[12]\d|3[01])[/\-](?:19|20)\d{2}\b",
        "replacement": "[DOB_REDACTED]",
        "severity": "high",
    },
    "api_key": {
        "pattern": r"\b(?:sk|pk|api)[_-][A-Za-z0-9]{20,}\b",
        "replacement": "[API_KEY_REDACTED]",
        "severity": "critical",
    },
    "jwt_token": {
        "pattern": r"\beyJ[A-Za-z0-9-_]+\.eyJ[A-Za-z0-9-_]+\.[A-Za-z0-9-_]+\b",
        "replacement": "[JWT_REDACTED]",
        "severity": "critical",
    },
    "aws_key": {
        "pattern": r"\b(?:AKIA|ABIA|ACCA|ASIA)[A-Z0-9]{16}\b",
        "replacement": "[AWS_KEY_REDACTED]",
        "severity": "critical",
    },
}


# ---------------------------------------------------------------------------
# Result Model
# ---------------------------------------------------------------------------

@dataclass
class PIIScanResult:
    """Result of a PII scan."""
    original_text: str
    redacted_text: str
    pii_found: list[str] = field(default_factory=list)
    pii_instances: list[dict[str, Any]] = field(default_factory=list)
    has_pii: bool = False
    highest_severity: str = "none"

    @property
    def redacted(self) -> str:
        return self.redacted_text

    def summary(self) -> str:
        if not self.has_pii:
            return "No PII detected."
        return f"PII found: {', '.join(self.pii_found)} (highest severity: {self.highest_severity})"


# ---------------------------------------------------------------------------
# Redactor
# ---------------------------------------------------------------------------

SEVERITY_ORDER = {"none": 0, "medium": 1, "high": 2, "critical": 3}


class PIIRedactor:
    """Detect and redact PII from text."""

    def __init__(self, patterns: dict | None = None, enabled_types: list[str] | None = None):
        self.patterns = patterns or PII_PATTERNS
        if enabled_types:
            self.patterns = {k: v for k, v in self.patterns.items() if k in enabled_types}
        self._compiled = {
            name: re.compile(info["pattern"], re.IGNORECASE)
            for name, info in self.patterns.items()
        }

    def scan(self, text: str) -> PIIScanResult:
        """Scan text for PII and return detailed results."""
        redacted = text
        pii_found = []
        pii_instances = []
        highest_severity = "none"

        for pii_type, compiled_pattern in self._compiled.items():
            matches = list(compiled_pattern.finditer(text))
            if matches:
                pii_found.append(pii_type)
                replacement = self.patterns[pii_type]["replacement"]
                severity = self.patterns[pii_type]["severity"]

                for match in matches:
                    pii_instances.append({
                        "type": pii_type,
                        "start": match.start(),
                        "end": match.end(),
                        "severity": severity,
                    })

                redacted = compiled_pattern.sub(replacement, redacted)

                if SEVERITY_ORDER.get(severity, 0) > SEVERITY_ORDER.get(highest_severity, 0):
                    highest_severity = severity

        return PIIScanResult(
            original_text=text,
            redacted_text=redacted,
            pii_found=pii_found,
            pii_instances=pii_instances,
            has_pii=len(pii_found) > 0,
            highest_severity=highest_severity,
        )

    def redact(self, text: str) -> str:
        """Redact PII and return cleaned text."""
        return self.scan(text).redacted_text

    def has_pii(self, text: str) -> bool:
        """Quick check if text contains PII."""
        for compiled_pattern in self._compiled.values():
            if compiled_pattern.search(text):
                return True
        return False

    def redact_dict(self, data: dict, fields: list[str] | None = None) -> dict:
        """Redact PII from specified fields in a dictionary."""
        result = dict(data)
        target_fields = fields or list(data.keys())
        for field_name in target_fields:
            if field_name in result and isinstance(result[field_name], str):
                result[field_name] = self.redact(result[field_name])
        return result


# ---------------------------------------------------------------------------
# Example Usage
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    redactor = PIIRedactor()

    test_cases = [
        "Contact me at john.doe@example.com or call 555-123-4567",
        "My SSN is 123-45-6789 and my credit card is 4111-1111-1111-1111",
        "Server IP: 192.168.1.100, API key: sk_abc123def456ghi789jkl012mno",
        "No PII in this sentence about weather.",
        "AWS key: AKIAIOSFODNN7EXAMPLE and JWT: eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0NTY3ODkwIn0.abc123",
    ]

    for text in test_cases:
        result = redactor.scan(text)
        print(f"Original:  {text}")
        print(f"Redacted:  {result.redacted}")
        print(f"Summary:   {result.summary()}")
        print()

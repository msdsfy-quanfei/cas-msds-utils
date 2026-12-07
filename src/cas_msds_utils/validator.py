"""CAS Registry Number normalization, check-digit calculation, and extraction."""

from __future__ import annotations

import re
from typing import List, Optional, Tuple

_DASH_CHARS = "\u2010\u2011\u2012\u2013\u2014\u2212\uff0d"
_CAS_STRICT_RE = re.compile(r"^(\d{2,7})-(\d{2})-(\d)$")
_CAS_SCAN_RE = re.compile(r"(?<!\d)(\d{2,7})[\s\-" + _DASH_CHARS + r"](\d{2})[\s\-" + _DASH_CHARS + r"](\d)(?!\d)")


def _clean_separators(raw: str) -> str:
    cleaned = raw.strip()
    for ch in _DASH_CHARS:
        cleaned = cleaned.replace(ch, "-")
    return cleaned


def compute_cas_check_digit(prefix_digits: str) -> int:
    """Compute the official CAS check digit from the concatenated first two segments.

    Example:
        >>> compute_cas_check_digit("6417")
        5
        >>> compute_cas_check_digit("764701")
        0
    """
    digits = prefix_digits.replace("-", "").strip()
    if not digits.isdigit() or not (4 <= len(digits) <= 9):
        raise ValueError(f"Invalid CAS prefix digits: {prefix_digits!r}")
    total = sum(int(ch) * (idx + 1) for idx, ch in enumerate(reversed(digits)))
    return total % 10


def parse_cas(cas: str) -> Optional[Tuple[str, str, int]]:
    """Parse a CAS string into (part1_without_leading_zeros, part2, check_digit)."""
    if not isinstance(cas, str):
        return None
    cleaned = _clean_separators(cas)
    match = _CAS_STRICT_RE.match(cleaned)
    if not match:
        return None
    part1_raw, part2, check_str = match.groups()
    part1 = part1_raw.lstrip("0") or "0"
    if len(part1) < 2:
        return None
    return part1, part2, int(check_str)


def validate_cas(cas: str) -> bool:
    """Return True if `cas` is a syntactically valid CAS Registry Number with a matching check digit.

    Example:
        >>> validate_cas("64-17-5")
        True
        >>> validate_cas("64-17-6")
        False
    """
    parsed = parse_cas(cas)
    if parsed is None:
        return False
    part1, part2, check_digit = parsed
    return compute_cas_check_digit(part1 + part2) == check_digit


def normalize_cas(cas: str, validate: bool = True) -> str:
    """Normalize a CAS string (strip leading zeros and unify Unicode hyphens).

    Raises ValueError if syntax or check digit is invalid (when validate=True).
    """
    parsed = parse_cas(cas)
    if parsed is None:
        raise ValueError(f"Malformed CAS number: {cas!r}")
    part1, part2, check_digit = parsed
    normalized = f"{part1}-{part2}-{check_digit}"
    if validate and compute_cas_check_digit(part1 + part2) != check_digit:
        expected = compute_cas_check_digit(part1 + part2)
        raise ValueError(
            f"CAS check digit mismatch for {cas!r}: got {check_digit}, expected {expected}"
        )
    return normalized


def extract_cas_numbers(text: str, valid_only: bool = True, unique: bool = True) -> List[str]:
    """Extract CAS Registry Numbers from free-form SDS, BOM, or regulatory text."""
    results: List[str] = []
    seen = set()
    for m in _CAS_SCAN_RE.finditer(text or ""):
        part1 = m.group(1).lstrip("0") or "0"
        if len(part1) < 2:
            continue
        part2 = m.group(2)
        chk = int(m.group(3))
        if valid_only and compute_cas_check_digit(part1 + part2) != chk:
            continue
        candidate = f"{part1}-{part2}-{chk}"
        if unique:
            if candidate in seen:
                continue
            seen.add(candidate)
        results.append(candidate)
    return results

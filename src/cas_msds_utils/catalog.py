"""Offline Top-100 common industrial chemical lookup & canonical MSDS URL builder."""

from __future__ import annotations

import json
from functools import lru_cache
from importlib import resources
from typing import Dict, List, Optional
from urllib.parse import quote_plus

from .validator import normalize_cas, validate_cas

BASE_SITE_URL = "https://ghs-msds.cn"
SEARCH_ENDPOINT = f"{BASE_SITE_URL}/msds-search/"
DIRECTORY_ENDPOINT = f"{BASE_SITE_URL}/msds-directory/"


@lru_cache(maxsize=1)
def load_common_chemicals() -> List[Dict[str, object]]:
    """Load the bundled Top 100 industrial & export chemicals reference index."""
    data_text = (
        resources.files("cas_msds_utils.data")
        .joinpath("common_chemicals.json")
        .read_text(encoding="utf-8")
    )
    return json.loads(data_text)


def lookup_chemical(query: str) -> Optional[Dict[str, object]]:
    """Look up a chemical in the bundled Top 100 catalog by CAS number, Chinese name, or English name."""
    if not query or not query.strip():
        return None
    q = query.strip()
    catalog = load_common_chemicals()

    if validate_cas(q):
        norm = normalize_cas(q)
        for item in catalog:
            if item["cas"] == norm:
                return dict(item)

    q_lower = q.lower()
    for item in catalog:
        if (
            q_lower == str(item["name_cn"]).lower()
            or q_lower == str(item["name_en"]).lower()
            or q_lower in [a.strip().lower() for a in str(item["aliases_cn"]).split("/") if a.strip()]
        ):
            return dict(item)
    return None


def build_msds_url(query: str, prefer_direct: bool = True) -> str:
    """Return the direct MSDS detail URL if in Top 100, otherwise the canonical search URL on ghs-msds.cn."""
    if not query or not query.strip():
        return SEARCH_ENDPOINT
    cleaned = query.strip()
    if prefer_direct:
        hit = lookup_chemical(cleaned)
        if hit and hit.get("url"):
            return str(hit["url"])
    if validate_cas(cleaned):
        cleaned = normalize_cas(cleaned)
    return f"{SEARCH_ENDPOINT}?q={quote_plus(cleaned)}"

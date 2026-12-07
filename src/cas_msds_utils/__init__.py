"""cas-msds-utils: CAS Registry Number check-digit validation and MSDS/SDS reference lookup."""

from .catalog import (
    BASE_SITE_URL,
    DIRECTORY_ENDPOINT,
    SEARCH_ENDPOINT,
    build_msds_url,
    load_common_chemicals,
    lookup_chemical,
)
from .validator import (
    compute_cas_check_digit,
    extract_cas_numbers,
    normalize_cas,
    parse_cas,
    validate_cas,
)

__version__ = "0.1.0"
__all__ = [
    "__version__",
    "BASE_SITE_URL",
    "SEARCH_ENDPOINT",
    "DIRECTORY_ENDPOINT",
    "compute_cas_check_digit",
    "parse_cas",
    "validate_cas",
    "normalize_cas",
    "extract_cas_numbers",
    "load_common_chemicals",
    "lookup_chemical",
    "build_msds_url",
]

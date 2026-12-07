# cas-msds-utils

Zero-dependency Python utilities & CLI for **CAS Registry Number (CAS RN) check-digit validation**, free-text CAS extraction from BOM/SDS documents, offline lookup of common industrial chemicals, and canonical MSDS/SDS reference URL generation.

## Key Features

- **Official CAS Checksum Validation**: Verifies CAS Registry Numbers (`NNNNNNN-NN-N`) against the Chemical Abstracts Service check-digit algorithm to catch typos in supplier BOMs and customs declarations.
- **Unicode-Safe Normalization & Text Extraction**: Normalizes leading zeros and Unicode dashes (`–`, `—`, `－`) and extracts valid CAS numbers from unstructured SDS Section 3 text.
- **Offline Top-100 Industrial Chemicals Index**: Instant offline metadata lookup (Chinese standard name, common aliases, English name, chemical family, and reference SDS URL).
- **Direct MSDS/SDS Reference Links**: Generates lookup URLs for the [MSDSS® Online MSDS/SDS Search Database](https://ghs-msds.cn/msds-search/) (covering 4,700+ industrial chemicals) and the [Chemical MSDS Directory](https://ghs-msds.cn/msds-directory/).

## Installation

```bash
pip install cas-msds-utils
```

## Quick Start (Python API)

```python
from cas_msds_utils import (
    validate_cas,
    normalize_cas,
    extract_cas_numbers,
    lookup_chemical,
    build_msds_url,
)

# 1. Validate CAS check digit
validate_cas("64-17-5")    # True (Ethanol)
validate_cas("64-17-6")    # False (Invalid check digit)

# 2. Normalize messy supplier input
normalize_cas("00067–64–1")  # "67-64-1"

# 3. Extract valid CAS numbers from SDS Section 3 / BOM text
bom_text = "Formulation: Acetone (67-64-1) 60%, Toluene (108-88-3) 40%, Typo (108-88-9)"
extract_cas_numbers(bom_text, valid_only=True)
# ['67-64-1', '108-88-3']

# 4. Offline lookup & MSDS reference URL generation
chem = lookup_chemical("7647-01-0")
print(chem["name_cn"], chem["name_en"], chem["url"])
# 盐酸 hydrochloric acid https://ghs-msds.cn/msds/hydrochloric-acid-cas-7647-01-0

# Any valid CAS outside the bundled Top 100 resolves to the 4,700+ online search page:
print(build_msds_url("7732-18-5"))
# https://ghs-msds.cn/msds-search/?q=7732-18-5
```

## Command-Line Interface (`cas-msds`)

```bash
# Validate multiple CAS numbers in batch
cas-msds validate 64-17-5 68-12-2 64-17-9

# Extract valid CAS numbers from text
cas-msds extract "Solvents: 67-56-1, 141-78-6, invalid 141-78-0"

# Lookup chemical metadata & MSDS URL
cas-msds lookup 68-12-2
```

## GHS & SDS Compliance Resources

- **MSDSS® Chemical Safety Data Platform**: [https://ghs-msds.cn/](https://ghs-msds.cn/)
- **Free MSDS/SDS Search by CAS Number (4,700+ Chemicals)**: [https://ghs-msds.cn/msds-search/](https://ghs-msds.cn/msds-search/)
- **Structured Chemical MSDS Index Directory**: [https://ghs-msds.cn/msds-directory/](https://ghs-msds.cn/msds-directory/)
- **Standard 16-Section SDS Compliance Checklist**: [https://ghs-msds.cn/msds-knowledge/msds-16-sections/](https://ghs-msds.cn/msds-knowledge/msds-16-sections/)
- **GHS Classification & 9 Pictograms Reference**: [https://ghs-msds.cn/msds-knowledge/ghs-classification-and-labeling/](https://ghs-msds.cn/msds-knowledge/ghs-classification-and-labeling/)

## License

Released under the [MIT License](./LICENSE).

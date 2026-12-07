"""Command-line interface for cas-msds-utils."""

from __future__ import annotations

import argparse
import json
import sys
from typing import List, Optional

from .catalog import build_msds_url, lookup_chemical
from .validator import compute_cas_check_digit, extract_cas_numbers, parse_cas, validate_cas


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="cas-msds",
        description="Validate CAS Registry Numbers and generate canonical MSDS/SDS lookup URLs.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_val = sub.add_parser("validate", help="Validate one or more CAS Registry Numbers")
    p_val.add_argument("cas", nargs="+", help="CAS number(s), e.g. 64-17-5 7647-01-0")

    p_ext = sub.add_parser("extract", help="Extract valid CAS numbers from text")
    p_ext.add_argument("text", help="Input BOM / SDS text containing CAS numbers")

    p_lkp = sub.add_parser("lookup", help="Look up a chemical by CAS or name and print MSDS URL")
    p_lkp.add_argument("query", help="CAS number or chemical name, e.g. 67-64-1 or acetone")

    args = parser.parse_args(argv)

    if args.command == "validate":
        exit_code = 0
        for item in args.cas:
            parsed = parse_cas(item)
            if parsed is None:
                print(f"[INVALID] {item} (malformed format, expected NNNNNNN-NN-N)")
                exit_code = 1
                continue
            part1, part2, chk = parsed
            expected = compute_cas_check_digit(part1 + part2)
            if chk == expected:
                norm = f"{part1}-{part2}-{chk}"
                print(f"[VALID]   {norm} -> {build_msds_url(norm)}")
            else:
                print(f"[INVALID] {item} (check digit mismatch: got {chk}, expected {expected})")
                exit_code = 1
        return exit_code

    if args.command == "extract":
        found = extract_cas_numbers(args.text, valid_only=True)
        print(json.dumps({"count": len(found), "cas_numbers": found}, ensure_ascii=False, indent=2))
        return 0

    if args.command == "lookup":
        hit = lookup_chemical(args.query)
        payload = {
            "query": args.query,
            "valid_cas": validate_cas(args.query),
            "catalog_match": hit,
            "msds_url": build_msds_url(args.query),
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())

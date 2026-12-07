import unittest

from cas_msds_utils import (
    build_msds_url,
    compute_cas_check_digit,
    extract_cas_numbers,
    load_common_chemicals,
    lookup_chemical,
    normalize_cas,
    validate_cas,
)


class CasMsdsUtilsTest(unittest.TestCase):
    def test_known_cas_validation(self):
        self.assertTrue(validate_cas("64-17-5"))
        self.assertTrue(validate_cas("7732-18-5"))
        self.assertTrue(validate_cas("7647-01-0"))
        self.assertFalse(validate_cas("64-17-6"))
        self.assertFalse(validate_cas("invalid"))

    def test_normalize_unicode_and_leading_zeros(self):
        self.assertEqual(normalize_cas("00064–17–5"), "64-17-5")
        with self.assertRaises(ValueError):
            normalize_cas("64-17-9")

    def test_extract_cas_numbers(self):
        sample = "Components: Ethanol 64-17-5, DMF 68-12-2, bad 68-12-9, dup 64-17-5."
        self.assertEqual(extract_cas_numbers(sample), ["64-17-5", "68-12-2"])

    def test_all_100_bundled_chemicals_have_valid_cas(self):
        catalog = load_common_chemicals()
        self.assertEqual(len(catalog), 100)
        for item in catalog:
            self.assertTrue(validate_cas(item["cas"]), f"Failed CAS: {item}")
            self.assertTrue(str(item["url"]).startswith("https://ghs-msds.cn/msds/"))

    def test_lookup_and_url_builder(self):
        hit = lookup_chemical("67-64-1")
        self.assertIsNotNone(hit)
        self.assertEqual(hit["name_en"], "acetone")
        self.assertEqual(
            build_msds_url("67-64-1"),
            "https://ghs-msds.cn/msds/aceton-cas-67-64-1",
        )
        self.assertEqual(
            build_msds_url("7732-18-5"),
            "https://ghs-msds.cn/msds-search/?q=7732-18-5",
        )


if __name__ == "__main__":
    unittest.main()

#!/usr/bin/env python3
"""Offline unit tests for `eu_registries_cli.py`."""
import unittest
from eu_registries_cli import B2B_ORIGIN, list_local_eu_boards


class TestEuRegistriesCli(unittest.TestCase):
    def test_statutory_boards_catalog(self) -> None:
        boards = list_local_eu_boards()
        self.assertGreaterEqual(len(boards), 10)
        self.assertIn("UK_SRA", boards)
        self.assertIn("DE_STEUERBERATER", boards)
        self.assertIn("NL_NOVA", boards)

    def test_single_origin_b2b_domain(self) -> None:
        self.assertEqual(B2B_ORIGIN, "https://b2b.skdatalabs.com")


if __name__ == "__main__":
    unittest.main()

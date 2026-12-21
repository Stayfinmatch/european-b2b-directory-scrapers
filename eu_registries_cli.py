#!/usr/bin/env python3
"""Zero-dependency CLI for querying SK Data Labs' European, UK & Swiss regulated B2B registries."""
import json
import sys
import urllib.request

B2B_ORIGIN = "https://b2b.skdatalabs.com"

EU_STATUTORY_BOARDS = {
    "UK_SRA": "Solicitors Regulation Authority (England & Wales)",
    "UK_FCA": "Financial Conduct Authority Register",
    "UK_ARB": "Architects Registration Board",
    "UK_BACP": "British Association for Counselling and Psychotherapy",
    "DE_STEUERBERATER": "German Official Tax Advisors Directory",
    "DE_ANWALTAUSKUNFT": "German Bar Association Lawyers Directory",
    "FR_EXPERTS_COMPTABLES": "Ordre des Experts-Comptables (France)",
    "FR_RGE": "French Certified Energy-Renovation Installers (ADEME RGE)",
    "NL_NOVA": "Netherlands Bar (Nederlandse Orde van Advocaten)",
    "AT_KSW": "Austrian Chamber of Tax Advisors & Public Accountants",
    "CH_DOKTOR": "Swiss FMH Medical Doctors Directory (Doktor.ch)",
}


def list_local_eu_boards() -> dict[str, str]:
    return dict(EU_STATUTORY_BOARDS)


def fetch_live_catalog() -> dict:
    req = urllib.request.Request(
        f"{B2B_ORIGIN}/v1/b2b/registries",
        headers={"Accept": "application/json", "User-Agent": "SKDL-EuRegistriesCli/1.5"},
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    if "--live" in sys.argv:
        data = fetch_live_catalog()
        print(json.dumps(data, indent=2)[:1200])
        return
    for code, title in list_local_eu_boards().items():
        print(f"{code:<24} {title}")


if __name__ == "__main__":
    main()

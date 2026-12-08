import random

from aap.common.taxid import (
    classify_tax_id,
    is_valid_gstin,
    is_valid_iban,
    is_valid_tax_id,
    make_gstin,
    make_iban,
)


def test_gstin_generation_is_valid():
    rnd = random.Random(1)
    for _ in range(200):
        g = make_gstin(rnd, "Acme Traders")
        assert is_valid_gstin(g), g
        assert classify_tax_id(g) == "GSTIN"


def test_gstin_checksum_detects_typo():
    g = make_gstin(random.Random(2), "Acme")
    bad = g[:5] + ("A" if g[5] != "A" else "B") + g[6:]
    assert not is_valid_gstin(bad)


def test_iban():
    rnd = random.Random(3)
    for country in ("DE", "NL", "GB", "IE", "FR"):
        iban = make_iban(rnd, country)
        assert is_valid_iban(iban), iban
    assert is_valid_iban("DE89370400440532013000")
    assert not is_valid_iban("DE89370400440532013001")


def test_ein_and_vat():
    assert is_valid_tax_id("84-1234567")
    assert not is_valid_tax_id("00-1234567")      # 00 is not an IRS prefix
    assert is_valid_tax_id("DE287445193")
    assert classify_tax_id("hello") is None


# ------------------------------------------------ comparing printed and master tax IDs (rule C7), made-up numbers
from aap.common.taxid import strip_tax_label, tax_id_key  # noqa: E402


def test_an_ein_with_or_without_its_dash_is_the_same():
    assert tax_id_key("12-3456789") == tax_id_key("123456789") == "123456789"


def test_a_canadian_business_number_matches_without_its_program_account():
    assert tax_id_key("HST/GST#123456782RT0001") == tax_id_key("123456782")
    assert tax_id_key("GST/HST No.: 123456782 RT 0001") == "123456782"
    assert classify_tax_id("HST/GST#123456782RT0001") == "BN" and is_valid_tax_id("123456782RT0001")


def test_labels_are_stripped_but_numbers_are_not():
    assert strip_tax_label("Tax ID: 12-3456789") == "12-3456789"
    assert strip_tax_label("FEIN 12-3456789") == "12-3456789"
    assert strip_tax_label("DE123456789") == "DE123456789"          # a VAT country code is not a label
    assert classify_tax_id("EIN: 12-3456789") == "EIN"


def test_different_numbers_still_differ():
    assert tax_id_key("12-3456789") != tax_id_key("12-3456780")
    assert tax_id_key("123456782RT0001") != tax_id_key("123456783")
    assert tax_id_key("GB123456789") == "GB123456789"                # not a 9-digit number: kept whole


def test_a_norwegian_vat_number_keeps_its_country_code():
    assert strip_tax_label("NO123456789MVA") == "NO123456789MVA"

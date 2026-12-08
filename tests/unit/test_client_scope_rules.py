"""PO_NOT_FOUND and BANK_NOT_ON_FILE: two controls for a client whose data lacks what they compare against."""

from datetime import date
from types import SimpleNamespace

import pytest

from aap.config import get_settings
from aap.mapping.reference import Reference
from aap.schemas.canonical import CanonicalInvoice
from aap.schemas.fields import Field
from aap.validation.engine import RuleContext
from aap.validation.rules.r07_bank import bank_details
from aap.validation.rules.r10_po import purchase_order

VENDOR = 7


@pytest.fixture
def setting(monkeypatch):
    def set_(**values):
        for k, v in values.items():
            monkeypatch.setenv(k.upper(), v)
        get_settings.cache_clear()
    yield set_
    get_settings.cache_clear()


class _NoPOs:
    def get_po(self, po_number, org_id):
        return None


def _ctx(inv, *, po_required=False, banks=()) -> RuleContext:
    supplier = SimpleNamespace(vendor_id=VENDOR, po_required=po_required)
    ref = Reference(operating_units={}, suppliers={VENDOR: supplier}, sites={}, sites_by_vendor={},
                    banks_by_vendor={VENDOR: list(banks)} if banks else {}, terms={}, currencies={}, uoms={},
                    categories={}, tax_rates=[], tolerances={}, periods=[])
    return RuleContext(inv=inv, session=None, ref=ref, adapter=_NoPOs(), document=None,  # type: ignore[arg-type]
                       today=date(2026, 12, 8))


def _inv(**fields) -> CanonicalInvoice:
    inv = CanonicalInvoice()
    inv.vendor_id = Field(value=VENDOR)
    for k, v in fields.items():
        setattr(inv, k, Field(value=v))
    return inv


# ------------------------------------------------------------------ printed PO not in Oracle
def test_a_printed_po_not_in_oracle_fails_by_default():
    [r] = purchase_order(_ctx(_inv(po_number="420025")))
    assert r.result == "fail" and "not found" in r.message


def test_as_a_reference_it_is_a_warning_for_a_non_po_supplier(setting):
    setting(po_not_found="reference")
    [r] = purchase_order(_ctx(_inv(po_number="420025")))
    assert r.result == "warning" and r.details == {"po_reference": True} and "buyer's reference" in r.message


def test_a_supplier_that_requires_pos_still_fails(setting):
    setting(po_not_found="reference")
    [r] = purchase_order(_ctx(_inv(po_number="420025"), po_required=True))
    assert r.result == "fail"


# ------------------------------------------------------------------ printed bank account, none on file
def test_a_bank_account_with_none_on_file_fails_by_default():
    [r] = bank_details(_ctx(_inv(bank_account="026009593")))
    assert r.result == "fail" and r.details == {"fraud": True}


def test_with_bank_not_on_file_warn_it_is_a_warning(setting):
    setting(bank_not_on_file="warn")
    [r] = bank_details(_ctx(_inv(bank_account="026009593")))
    assert r.result == "warning" and "no bank account on file" in r.message


def test_a_differing_account_still_fails(setting):
    setting(bank_not_on_file="warn")
    on_file = SimpleNamespace(bank_account_num="111000025", iban=None, end_date=None)
    [r] = bank_details(_ctx(_inv(bank_account="026009593"), banks=[on_file]))
    assert r.result == "fail" and "not on the supplier master" in r.message


def test_a_bank_change_notice_still_fails(setting):
    setting(bank_not_on_file="warn")
    [r] = bank_details(_ctx(_inv(bank_account="026009593",
                                 bank_change_notice="Please use new routing number effective immediately")))
    assert r.result == "fail" and r.details == {"fraud": True}

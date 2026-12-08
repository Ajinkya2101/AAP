"""Keying a non-PO invoice the way the supplier's AP clerk keys it (LINE_KEYING=summary,
agents/tools/keying.py): the pattern learnt from past keyed invoices, the keyed lines, what approval and
adapter B get. Made-up values only."""

from datetime import date
from decimal import Decimal

from aap.adapters.base import KeyedInvoice, KeyedLine
from aap.agents.tools.keying import apply_keyed, key_lines, learn
from aap.decide.request import printed_from_invoice
from aap.schemas.canonical import CanonicalInvoice, CanonicalLine
from aap.schemas.fields import Field

D = Decimal


def _past(*lines, n=[0]):  # noqa: B006 - a counter for unique ids
    n[0] += 1
    return KeyedInvoice(invoice_id=n[0], invoice_num=f"P{n[0]}", invoice_date=date(2026, 1, 1), gl_date=None,
                        invoice_amount=sum((D(a) for _, a in lines), D(0)),
                        lines=[KeyedLine(line_number=i, line_type=t, amount=D(a))
                               for i, (t, a) in enumerate(lines, start=1)])


def _inv(*lines, total="118.00", tax=None, freight=None):
    return CanonicalInvoice(
        invoice_amount=Field(value=D(total) if total else None), tax_amount=Field(value=D(tax) if tax else None),
        freight_amount=Field(value=D(freight) if freight else None),
        lines=[CanonicalLine(line_number=i, line_type=t, description=Field(value=f"printed {i}"),
                             amount=Field(value=D(a)))
               for i, (t, a) in enumerate(lines, start=1)])


ONE_LINE = [_past(("ITEM", "50"), ("TAX", "0")) for _ in range(4)]
TAX_APART = [_past(("ITEM", "50"), ("TAX", "4")) for _ in range(3)] + [_past(("ITEM", "20"))]
WITH_MISC = [_past(("ITEM", "80"), ("MISCELLANEOUS", "9")) for _ in range(2)] + [_past(("ITEM", "70"))]


def test_learn_tax_and_layouts():
    assert not learn(ONE_LINE).tax_separate
    p = learn(TAX_APART)
    assert (p.invoices, p.taxed, p.tax_separate) == (4, 3, True)
    p = learn(WITH_MISC)
    assert p.layout_for(2) == ("ITEM", "MISCELLANEOUS")
    assert p.layout_for(1) is None and p.layout_for(3) is None
    # two ITEM lines are one line to the ledger: no layout
    assert learn([_past(("ITEM", "1"), ("ITEM", "2"))] * 2).layout_for(2) is None
    assert not learn([]).tax_separate


def test_default_is_one_item_line_for_the_whole_amount():
    inv = _inv(("ITEM", "60.00"), ("ITEM", "40.00"), ("TAX", "8.00"), total="118.00", tax="8.00", freight="10.00")
    k = key_lines(inv, learn(ONE_LINE))
    assert [(x["line_number"], x["line_type"], x["amount"]) for x in k["lines"]] == [(1, "ITEM", "118.00")]
    assert k["lines"][0]["from_lines"] == [1, 2]
    assert k["tax"] is None and not k["tax_separate"]
    assert "tax 8.00 and freight 10.00 included" in k["reason"]
    # no history: the same, said so
    assert key_lines(inv, learn([]))["lines"][0]["amount"] == "118.00"
    assert "no keyed invoice" in key_lines(inv, learn([]))["reason"]


def test_tax_on_its_own_line_when_the_supplier_is_keyed_so():
    k = key_lines(_inv(("ITEM", "100.00"), total="108.00", tax="8.00"), learn(TAX_APART))
    assert [(x["line_type"], x["amount"]) for x in k["lines"]] == [("ITEM", "100.00")]
    assert (k["tax"], k["tax_separate"]) == ("8.00", True)
    # an invoice without tax from such a supplier: nothing apart
    k = key_lines(_inv(("ITEM", "100.00"), total="100.00"), learn(TAX_APART))
    assert k["tax"] is None and k["lines"][0]["amount"] == "100.00"


def test_the_suppliers_layout_keeps_the_printed_lines_with_its_types():
    k = key_lines(_inv(("ITEM", "80.00"), ("ITEM", "9.00"), total="91.50"), learn(WITH_MISC))
    assert [(x["line_type"], x["amount"]) for x in k["lines"]] == [("ITEM", "82.50"), ("MISCELLANEOUS", "9.00")]
    # a different number of printed lines: one line
    k = key_lines(_inv(("ITEM", "80.00"), ("ITEM", "9.00"), ("ITEM", "2.50"), total="91.50"), learn(WITH_MISC))
    assert [(x["line_type"], x["amount"]) for x in k["lines"]] == [("ITEM", "91.50")]


def test_credit_memo_and_missing_total():
    k = key_lines(_inv(("ITEM", "-30.00"), total="-30.00"), learn(ONE_LINE))
    assert k["lines"][0]["amount"] == "-30.00"
    k = key_lines(_inv(("ITEM", "30.00"), ("ITEM", "5.00"), total=None, tax="2.00"), learn(ONE_LINE))
    assert k["lines"][0]["amount"] == "37.00"
    assert key_lines(_inv(total=None), learn(ONE_LINE)) is None


def test_apply_keyed_replaces_lines_and_folds_the_header_amounts():
    inv = _inv(("ITEM", "60.00"), ("ITEM", "40.00"), total="118.00", tax="8.00", freight="10.00")
    apply_keyed(inv, key_lines(inv, learn(ONE_LINE)))
    assert [(ln.line_type, ln.amount.value, ln.printed) for ln in inv.lines] == [("ITEM", D("118.00"), False)]
    assert inv.tax_amount.value is None and inv.freight_amount.value is None
    assert "8.00" in inv.tax_amount.note

    inv = _inv(("ITEM", "100.00"), total="108.00", tax="8.00")
    apply_keyed(inv, key_lines(inv, learn(TAX_APART)))
    assert inv.tax_amount.value == D("8.00") and inv.lines[0].amount.value == D("100.00")

    from aap.adapters.payload import build_payload
    p = build_payload(inv, source="AAP", strict=False)
    assert [(x.line_type_lookup_code, x.amount) for x in p.lines] == [("ITEM", D("100.00")), ("TAX", D("8.00"))]


def test_adapter_b_gets_the_keyed_lines_in_its_training_form():
    inv = _inv(("ITEM", "60.00"), ("ITEM", "40.00"), total="108.00", tax="8.00")
    printed = printed_from_invoice(inv, key_lines(inv, learn(ONE_LINE)))
    assert printed["lines"] == [{"line_number": 1, "description": None, "quantity": None, "unit_price": None,
                                 "amount": "108.00", "printed_as": None}]
    assert printed["tax"] is None and printed["total"] == "108.00"
    assert len(printed_from_invoice(inv)["lines"]) == 2


def test_compare_includes_keyed_miscellaneous_lines():
    from aap.agents.nodes.decide import compare

    inv = _inv(("ITEM", "80.00"), ("ITEM", "9.00"), total="89.00")
    keyed = key_lines(inv, learn(WITH_MISC))
    answer = {"lines": [{"line_number": 1, "account": "A", "distribution_set": None, "basis": "history"},
                        {"line_number": 2, "account": "M", "distribution_set": None, "basis": "history"}]}
    _, lines = compare(answer, inv, {"site": {}}, [{"line": 1, "account": "A"}, {"line": 2, "account": "X"}], keyed)
    assert [(x["line"], x["agrees"]) for x in lines] == [(1, True), (2, False)]

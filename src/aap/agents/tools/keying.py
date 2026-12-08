"""Key a non-PO invoice the way the supplier's AP clerk keys it (LINE_KEYING=summary).

AP does not copy the printed lines into Oracle. At Krispy Kreme (client delivery, 2026-11): one ITEM line
for the whole invoice amount and a zero tax line from the tax engine, on 9 of 10 invoices. A few
suppliers differ, always the same way for the same supplier:

- tax keyed on its own TAX line (the ITEM line is then the amount without tax);
- a second line of another type (a container keyed as MISCELLANEOUS to its own account).

The pattern is learnt per supplier from its last keyed invoices (`ErpReadPort.get_keyed_invoices`,
strictly before the invoice's date), never from the invoice being keyed:

| Learnt from the history | Keyed lines |
|---|---|
| default, and a supplier without history | one ITEM line = the invoice amount (printed tax and freight folded in) |
| a non-zero TAX line on most past invoices | ITEM = invoice amount - printed tax; the tax stays a TAX line |
| most past invoices with as many lines as printed carry another line type (e.g. ITEM + MISCELLANEOUS) | the printed lines, with those types |

The keyed lines carry no description: AP's line texts are per-invoice references (or empty). The printed
lines stay on the document (extraction, validation, the review screen); GL coding, adapter B and the
Oracle JSON use the keyed lines.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import asdict, dataclass, field
from decimal import Decimal
from typing import Any

from aap.adapters.base import KeyedInvoice
from aap.decide.history import TAX_TYPES

ZERO = Decimal(0)
CENT = Decimal("0.01")
OWN_ACCOUNT = frozenset({"ITEM", "MISCELLANEOUS"})     # keyed line types coded to their own account


@dataclass
class Profile:
    """How AP keyed the supplier's last invoices."""
    invoices: int = 0
    taxed: int = 0                                   # past invoices with a non-zero tax line
    layouts: dict[int, list[Any]] = field(default_factory=dict)   # n lines -> [types, invoices, of n-line invoices]

    @property
    def tax_separate(self) -> bool:
        return self.invoices > 0 and self.taxed * 2 > self.invoices

    def layout_for(self, n: int) -> tuple[str, ...] | None:
        """The line types AP keyed on most past invoices with `n` lines, when that layout is not all
        ITEM lines (several ITEM lines on one account are one line to the ledger) and covers at least
        half of them."""
        if n < 2 or n not in self.layouts:
            return None
        types, count, total = self.layouts[n]
        if all(t == "ITEM" for t in types) or count * 2 < total:
            return None
        return tuple(types)

    def to_dict(self) -> dict[str, Any]:
        return {**asdict(self), "tax_separate": self.tax_separate,
                "layouts": {str(k): v for k, v in self.layouts.items()}}


def _kept(lines: list[Any]) -> list[Any]:
    """The lines AP chose (not tax), the zero ones only when there is nothing else."""
    non_tax = sorted((x for x in lines if x.line_type.upper() not in TAX_TYPES), key=lambda x: x.line_number or 0)
    return [x for x in non_tax if x.amount != 0] or non_tax


def learn(history: list[KeyedInvoice]) -> Profile:
    p = Profile(invoices=len(history))
    by_count: dict[int, Counter] = defaultdict(Counter)
    for inv in history:
        if any(x.line_type.upper() in TAX_TYPES and x.amount != 0 for x in inv.lines):
            p.taxed += 1
        kept = _kept(inv.lines)
        by_count[len(kept)][tuple(x.line_type.upper() for x in kept)] += 1
    for n, c in sorted(by_count.items()):
        types, count = c.most_common(1)[0]
        p.layouts[n] = [list(types), count, sum(c.values())]
    return p


def _money(v: Decimal) -> str:
    return str(v.quantize(CENT))


def key_lines(inv: Any, profile: Profile) -> dict[str, Any] | None:
    """The keyed lines of a canonical invoice, or None when there is nothing to key from (no amount and
    no lines). Amounts are strings (graph state is JSON)."""
    printed = [ln for ln in inv.lines if ln.line_type.upper() not in TAX_TYPES and ln.amount.value is not None]
    printed = [ln for ln in printed if ln.amount.value != 0] or printed
    tax = inv.tax_amount.value or sum((ln.amount.value or ZERO for ln in inv.lines
                                       if ln.line_type.upper() in TAX_TYPES), ZERO)
    total = inv.invoice_amount.value
    if total is None:
        if not printed:
            return None
        total = sum((ln.amount.value for ln in printed), ZERO) + tax + (inv.freight_amount.value or ZERO)
    separate = profile.tax_separate and tax != 0
    layout = profile.layout_for(len(printed))
    lines: list[dict[str, Any]] = []
    if layout:
        # the printed lines with the supplier's line types; what the lines do not add up to (freight,
        # tax folded in, rounding) goes on the first ITEM line
        for n, (ln, kind) in enumerate(zip(printed, layout, strict=True), start=1):
            lines.append({"line_number": n, "line_type": kind, "amount": ln.amount.value,
                          "from_lines": [ln.line_number]})
        rest = total - (tax if separate else ZERO) - sum((x["amount"] for x in lines), ZERO)
        first = next((x for x in lines if x["line_type"] == "ITEM"), lines[0])
        first["amount"] += rest
        how = f"the printed lines as {', '.join(layout)} (the supplier's usual layout)"
    else:
        lines.append({"line_number": 1, "line_type": "ITEM", "amount": total - (tax if separate else ZERO),
                      "from_lines": [ln.line_number for ln in printed]})
        how = "one ITEM line for the whole amount"
    for x in lines:
        x["amount"] = _money(x["amount"])
        x["description"] = None
    folded = [] if separate else ([f"tax {_money(tax)}"] if tax else [])
    if inv.freight_amount.value:
        folded.append(f"freight {_money(inv.freight_amount.value)}")
    basis = (f"{profile.invoices} past invoice(s) of this supplier" if profile.invoices else
             "no keyed invoice of this supplier yet: the usual keying")
    reason = (f"{how}; " + (f"tax {_money(tax)} on its own line (keyed so on {profile.taxed} of "
                            f"{profile.invoices})" if separate else
                            f"{' and '.join(folded)} included" if folded else "no tax")
              + f"; from {basis}")
    return {"lines": lines, "tax": _money(tax) if separate else None, "tax_separate": separate,
            "total": _money(total), "printed_lines": len(printed), "profile": profile.to_dict(), "reason": reason}


def apply_keyed(inv: Any, keyed: dict[str, Any]) -> None:
    """Put the keyed lines on a canonical invoice in place of the printed ones (the version approval
    freezes and the Oracle JSON). Tax and freight folded into the lines leave the header; tax keyed on
    its own line stays (the payload makes its TAX line from the header tax)."""
    from aap.schemas.canonical import CanonicalLine
    from aap.schemas.fields import Field, Method

    lines = []
    for x in keyed["lines"]:
        src = ", ".join(str(n) for n in x.get("from_lines") or [])
        note = "keyed as AP keys this supplier" + (f" (printed line(s) {src})" if src else "")
        lines.append(CanonicalLine(line_number=x["line_number"], line_type=x["line_type"], printed=False,
                                   description=Field(value=x.get("description"), method=Method.derived),
                                   amount=Field(value=Decimal(x["amount"]), method=Method.derived, note=note)))
    inv.lines = lines
    if keyed.get("tax_separate"):
        inv.tax_amount = Field(value=Decimal(keyed["tax"]), method=Method.derived, note="keyed on its own line")
    elif inv.tax_amount.value:
        inv.tax_amount = Field(value=None, method=Method.derived,
                               note=f"printed tax {inv.tax_amount.value} included in the keyed line")
    if inv.freight_amount.value:
        inv.freight_amount = Field(value=None, method=Method.derived,
                                   note=f"printed freight {inv.freight_amount.value} included in the keyed line")

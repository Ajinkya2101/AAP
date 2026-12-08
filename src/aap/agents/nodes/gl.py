"""gl_code (WORKED-EXAMPLE step 7).

PO lines: the account the buyer charged on the PO distribution (EBS copies it; no model),
of the PO (and release) the line is paired with.
Non-PO lines: exact history -> similar history (all top 5 agree, similarity >=
GL_SIM_AUTO) -> LLM chooses among the accounts found, or "review". When the invoice's
store / location maps to a cost center, that cost center replaces the cost-center segment
(GL_COST_CENTER_SEGMENT) of the account: history gives the natural account, the location
gives where the cost lands. Every proposed combination is checked live with ccid_valid.

Keyed lines (LINE_KEYING=summary, nodes/keying.py) are coded instead of the printed ones. A keyed line
has no text of its own, so its account is the one this supplier's invoices were keyed to (most of its
past lines, the same thresholds as exact history), then the location's cost center as above.
"""

from __future__ import annotations

import uuid
from typing import Any

from aap.adapters import get_read_adapter
from aap.config import get_settings
from aap.llm import get_llm
from aap.mapping.choose import choose

from ..context import add, decide, work
from ..state import AgentState, Reason
from ..tools.gl import (
    account_description,
    exact_history,
    majority,
    similar_history,
    supplier_history,
    template_ccid,
)
from ..tools.keying import OWN_ACCOUNT
from .matching import load_pos


def with_cost_center(account: str, cost_center: str, segment: int, separator: str) -> str | None:
    """The account with its cost-center segment replaced; None when the account has no such segment."""
    parts = account.split(separator)
    if not 1 <= segment <= len(parts):
        return None
    parts[segment - 1] = cost_center
    return separator.join(parts)


def gl_code(state: AgentState) -> dict[str, Any]:
    s = get_settings()
    adapter = get_read_adapter()
    gl_lines: list[dict[str, Any]] = []
    with work(state) as w:
        inv = w.inv
        pairs = {p["line"]: p for p in state.get("pairs") or []}
        pos = load_pos(state, inv.org_id.value) if pairs else {}
        cost_center = inv.cost_center.value
        keyed = state.get("keyed")
        targets = ([(x["line_number"], x["description"] or "", x["line_type"]) for x in keyed["lines"]
                    if x["line_type"] in OWN_ACCOUNT] if keyed else
                   [(ln.line_number, ln.description.value or "", None) for ln in inv.item_lines()])
        for number, desc, keyed_type in targets:
            entry: dict[str, Any] = {"line": number, "description": desc}
            p = pairs.get(number)
            po = pos.get(p.get("ref") or state.get("po_number")) if p else None
            pl = next((x for x in po.lines if x.line_num == p["po_line"]), None) if po and p else None
            if pl is not None:
                ship = pl.shipments[0]
                entry.update(account=ship.ccid_concatenated, method="po_distribution", auto=True, confidence=1.0,
                             reason=f"from PO {po.reference} line {pl.line_num} distribution")
            else:
                if keyed_type is not None:
                    entry.update(keyed=keyed_type, **_keyed(w, inv.vendor_id.value, keyed_type))
                else:
                    entry.update(_non_po(w, state, s.gl_sim_auto, inv.vendor_id.value, desc, number))
                moved = with_cost_center(entry["account"], cost_center, s.gl_cost_center_segment,
                                         s.gl_segment_separator) if cost_center and entry.get("account") else None
                if moved and moved != entry["account"]:
                    entry.update(history_account=entry["account"], account=moved,
                                 reason=f"{entry.get('reason')}; cost center {cost_center} from location "
                                        f"{inv.location_ref.value!r}")
            if entry.get("account"):
                check = adapter.ccid_valid(entry["account"], inv.gl_date.value or inv.invoice_date.value)
                entry["ccid"] = check.ccid
                if not check.valid:
                    entry.update(auto=False, reason=(entry.get("reason") or "") + f"; {entry['account']} is not valid "
                                 f"(exists={check.exists}, enabled={check.enabled}, active={check.active_on_date})")
            gl_lines.append(entry)
        decide(w, state, "gl_code", chosen=[(g["line"], g.get("account"), g["method"]) for g in gl_lines],
               reason="; ".join(f"line {g['line']}: {g.get('reason')}" for g in gl_lines))
    review = [g for g in gl_lines if not g.get("auto")]
    out: dict[str, Any] = {"gl_lines": gl_lines}
    if review:
        out["reasons"] = add(state, "reasons", Reason.GL_REVIEW)
        out["notes"] = add(state, "notes", *[f"GL line {g['line']} ({g['description']}): {g.get('account') or 'no account'}"
                                             f" - {g.get('reason')}" for g in review])
    return out


def _keyed(w, vendor_id: int | None, line_type: str) -> dict[str, Any]:  # noqa: ANN001
    """The account of a keyed line: the one this supplier's past lines were keyed to."""
    hist = supplier_history(w.session, vendor_id) if vendor_id else []
    if not hist:
        return dict(account=None, method="none", auto=False, confidence=0.0, reason="no history for this supplier")
    acct, n, total = majority([h.natural_account for h in hist])
    concat = majority([h.concatenated for h in hist if h.natural_account == acct])[0]
    others = sorted({h.natural_account for h in hist if h.natural_account != acct})
    s = get_settings()
    auto = total >= s.gl_exact_min and n / total >= s.gl_exact_auto and line_type == "ITEM"
    reason = f"{n} of {total} past lines of this supplier keyed to {acct}" + (
        f" (also {', '.join(others)})" if others else "")
    if line_type != "ITEM":
        reason += f"; a {line_type} line: its own account is not in the item history"
    return dict(account=concat, method="supplier_history", auto=auto, confidence=round(n / total, 3), reason=reason)


def _non_po(w, state: AgentState, sim_auto: float, vendor_id: int, desc: str,  # noqa: ANN001
            line: int | None = None) -> dict[str, Any]:
    exact = exact_history(w.session, vendor_id, desc)
    if exact:
        acct, n, total = majority([h.natural_account for h in exact])
        concat = majority([h.concatenated for h in exact if h.natural_account == acct])[0]
        if n == total:
            return dict(account=concat, method="exact_history", auto=True, confidence=1.0,
                        reason=f"{total} past line(s) with the same text, all coded {acct}")
        others = sorted({h.natural_account for h in exact if h.natural_account != acct})
        s = get_settings()
        if total >= s.gl_exact_min and n / total >= s.gl_exact_auto:
            return dict(account=concat, method="exact_history", auto=True, confidence=round(n / total, 3),
                        reason=f"{n} of {total} past lines with the same text coded {acct}; "
                               f"{', '.join(others)} ({total - n}) treated as past miscoding")
        return dict(account=concat, method="exact_history", auto=False, confidence=round(n / total, 3),
                    reason=f"{n} of {total} past lines with the same text coded {acct} (also {', '.join(others)})")
    hits = similar_history(w.session, vendor_id, desc)
    if not hits:
        return dict(account=None, method="none", auto=False, confidence=0.0, reason="no history for this supplier")
    accounts = {h.natural_account for h in hits}
    if len(accounts) == 1 and min(h.similarity for h in hits) >= sim_auto:
        acct = accounts.pop()
        return dict(account=template_ccid(w.session, vendor_id, acct), method="similar_history", auto=True,
                    confidence=min(h.similarity for h in hits),
                    reason=f"{len(hits)} of {len(hits)} similar past lines coded {acct}")
    cands = []
    for acct in sorted(accounts):
        past = [h for h in hits if h.natural_account == acct]
        cands.append({"id": acct, "label": f"{acct} = {account_description(w.session, acct)}; past lines: "
                      + "; ".join(f"\"{h.description}\" ({h.similarity:.2f})" for h in past)})
    pick = choose(w.session, get_llm(), document_id=w.doc.id, node="agent.gl_code",
                  question="Choose the GL natural account for this invoice line. Use the past decisions and the "
                           "account descriptions.", value=desc, candidates=cands, allow_review=True,
                  agent_run_id=uuid.UUID(state["run_id"]), line=line)
    if pick.id is None:
        return dict(account=None, method="llm", auto=False, confidence=0.0, reason=f"model: review ({pick.reason})")
    # A model decision always goes to review (WORKED-EXAMPLE 2); the clerk's confirmation
    # is added to the history so the next identical line is coded without a model.
    return dict(account=template_ccid(w.session, vendor_id, pick.id), method="llm", auto=False, confidence=0.5,
                reason=f"model chose {pick.id}: {pick.reason}")

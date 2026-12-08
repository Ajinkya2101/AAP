"""keying (LINE_KEYING=summary): the lines the supplier's AP clerk would key for this non-PO invoice,
learnt from its last keyed invoices (agents/tools/keying.py). gl_code, decide and the Oracle JSON use
them; the printed lines stay on the document."""

from __future__ import annotations

from datetime import date
from typing import Any

from aap.adapters import get_read_adapter
from aap.config import get_settings

from ..context import add, decide, work
from ..state import AgentState
from ..tools.keying import key_lines, learn


def keying(state: AgentState) -> dict[str, Any]:
    s = get_settings()
    if s.line_keying != "summary" or state.get("route") != "non_po":
        return {}
    with work(state) as w:
        inv = w.inv
        as_of: date = inv.gl_date.value or inv.invoice_date.value or date.today()
        history = (get_read_adapter().get_keyed_invoices(inv.vendor_id.value, before=as_of,
                                                         limit=s.keying_history_invoices)
                   if inv.vendor_id.value else [])
        keyed = key_lines(inv, learn(history))
        if keyed is None:
            decide(w, state, "keying", reason="no amount and no lines: the printed lines stand")
            return {}
        keyed["as_of"] = as_of.isoformat()
        decide(w, state, "keying", chosen=keyed["lines"], inputs={"as_of": as_of.isoformat(),
               "history_invoices": len(history), "profile": keyed["profile"]}, reason=keyed["reason"])
    summary = "; ".join(f"line {x['line_number']} {x['line_type']} {x['amount']}" for x in keyed["lines"])
    return {"keyed": keyed,
            "notes": add(state, "notes", f"Keyed as AP keys this supplier: {summary} ({keyed['reason']})")}

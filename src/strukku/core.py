"""Parse + validate a VisionPsy2 receipt answer.

The model reads; this layer checks. Arithmetic mismatches, unreadable fields
and malformed JSON are surfaced as warnings for a human to correct — the app
never silently trusts the model's numbers.
"""
from __future__ import annotations
import json, re
from dataclasses import dataclass, field

@dataclass
class Receipt:
    merchant: str | None
    date: str | None
    items: list[dict]
    subtotal: float | None
    tax: float | None
    discount: float | None
    total: float | None
    currency: str
    raw_answer: str
    warnings: list[str] = field(default_factory=list)

    @property
    def items_sum(self) -> float:
        return round(sum(i["line_total"] for i in self.items), 2)

    def to_dict(self) -> dict:
        return {k: getattr(self, k) for k in
                ("merchant", "date", "items", "subtotal", "tax", "discount",
                 "total", "currency", "warnings")} | {"items_sum": self.items_sum}

def _num(v):
    if v is None: return None
    if isinstance(v, (int, float)): return float(v)
    s = re.sub(r"[^0-9,.\-]", "", str(v))
    # Indonesian format 1.234.567,89 -> 1234567.89 ; plain 1234.56 stays
    if "," in s: s = s.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"-?\d{1,3}(\.\d{3})+", s): s = s.replace(".", "")  # 49.000 = 49000
    try: return float(s)
    except ValueError: return None

def parse_answer(raw: str) -> Receipt:
    m = re.search(r"\{.*\}", raw, re.S)
    if not m:
        raise ValueError(f"No JSON object in model answer: {raw[:200]!r}")
    data = json.loads(m.group(0))
    warnings: list[str] = []
    items = []
    for it in data.get("items") or []:
        qty, unit, line = _num(it.get("qty")) or 1, _num(it.get("unit_price")), _num(it.get("line_total"))
        if line is None and unit is not None: line = round(qty * unit, 2)
        if line is None:
            warnings.append(f"Item '{it.get('name')}' has no readable price — skipped")
            continue
        if unit is not None and abs(qty * unit - line) > 0.01:
            warnings.append(f"Item '{it.get('name')}': qty×unit={qty*unit:,.2f} ≠ line_total={line:,.2f}")
        items.append({"name": str(it.get("name") or "?"), "qty": qty,
                      "unit_price": unit, "line_total": line})
    r = Receipt(data.get("merchant"), data.get("date"), items,
                _num(data.get("subtotal")), _num(data.get("tax")),
                _num(data.get("discount")), _num(data.get("total")),
                str(data.get("currency") or "IDR"), raw, warnings)
    if not items: r.warnings.append("No items could be read")
    if r.subtotal is not None and abs(r.items_sum - r.subtotal) > 0.01:
        r.warnings.append(f"Items sum {r.items_sum:,.2f} ≠ printed subtotal {r.subtotal:,.2f}")
    if r.total is not None:
        expected = (r.subtotal if r.subtotal is not None else r.items_sum) \
            + (r.tax or 0) - (r.discount or 0)
        if abs(expected - r.total) > 0.01:
            r.warnings.append(
                f"Subtotal+tax−discount={expected:,.2f} ≠ printed total {r.total:,.2f} "
                "— check the tricky/blurry lines before trusting this receipt")
    else:
        r.warnings.append("Total unreadable — human must confirm")
    return r

def split_bill(r: Receipt, people: list[str]) -> dict[str, float]:
    """Equal split of the validated total (falls back to items sum)."""
    if not people: raise ValueError("people must be non-empty")
    total = r.total if r.total is not None else r.items_sum
    share = round(total / len(people), 2)
    out = {p: share for p in people}
    out[people[0]] = round(total - share * (len(people) - 1), 2)  # remainder
    return out

def render(r: Receipt) -> str:
    lines = [f"Merchant : {r.merchant or '(unreadable)'}",
             f"Date     : {r.date or '(unreadable)'}", "Items:"]
    lines += [f"  - {i['name']} ×{i['qty']:g} = {i['line_total']:,.2f}" for i in r.items]
    lines += [f"Items sum: {r.items_sum:,.2f} {r.currency}"]
    if r.tax: lines.append(f"Tax      : {r.tax:,.2f}")
    if r.discount: lines.append(f"Discount : -{r.discount:,.2f}")
    lines.append(f"TOTAL    : {r.total:,.2f} {r.currency}" if r.total is not None
                 else "TOTAL    : (unreadable)")
    lines += [f"⚠ {w}" for w in r.warnings] or ["✓ Arithmetic checks passed"]
    return "\n".join(lines)

import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from strukku.backends import MockBackend
from strukku.core import parse_answer, split_bill

ROOT = Path(__file__).resolve().parent.parent
mock = MockBackend(ROOT / "samples/mock_answers.json")

def test_clean_receipt_passes():
    r = parse_answer(mock.ask(ROOT / "samples/warung_clean.png"))
    assert r.total == 49000 and r.items_sum == 49000 and r.warnings == []

def test_tax_discount_receipt_passes():
    r = parse_answer(mock.ask(ROOT / "samples/cafe_tax.png"))
    assert r.total == 36630 and r.warnings == []

def test_blurry_tricky_case_is_flagged_not_trusted():
    r = parse_answer(mock.ask(ROOT / "samples/warung_blurry.png"))
    assert r.items_sum == 49000 and r.total == 46000
    assert any("≠ printed total" in w for w in r.warnings)

def test_indonesian_number_format_and_markdown_fence():
    raw = '```json\n{"merchant":"X","items":[{"name":"A","qty":1,"unit_price":"Rp49.000","line_total":"49.000"}],"subtotal":"49.000","total":"49.000","currency":"IDR"}\n```'
    r = parse_answer(raw)
    assert r.total == 49000 and r.warnings == []

def test_unreadable_total_warns():
    r = parse_answer('{"items":[],"total":null,"currency":"IDR"}')
    assert any("unreadable" in w.lower() for w in r.warnings)

def test_split_bill_sums_to_total():
    r = parse_answer(mock.ask(ROOT / "samples/cafe_tax.png"))
    s = split_bill(r, ["Floo", "A", "B"])
    assert round(sum(s.values()), 2) == 36630

def test_no_json_raises():
    try:
        parse_answer("I cannot read this image.")
        assert False
    except ValueError:
        pass

"""CLI: python -m strukku.cli IMAGE [--backend mock|transformers|llama] [--split A,B,C] [--json]"""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
from .backends import make_backend
from .core import parse_answer, render, split_bill

def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="strukku", description=__doc__)
    p.add_argument("image")
    p.add_argument("--backend", choices=["mock", "transformers", "llama"], default="llama")
    p.add_argument("--answers", default="samples/mock_answers.json",
                   help="canned answers file (mock backend only)")
    p.add_argument("--split", help="comma-separated names for an equal split")
    p.add_argument("--json", action="store_true")
    a = p.parse_args(argv)
    kw = {"answers_path": a.answers} if a.backend == "mock" else {}
    backend = make_backend(a.backend, **kw)
    raw = backend.ask(Path(a.image))
    receipt = parse_answer(raw)
    if a.json:
        out = receipt.to_dict() | {"backend": backend.name, "raw_answer": raw}
        if a.split: out["split"] = split_bill(receipt, a.split.split(","))
        print(json.dumps(out, indent=2, ensure_ascii=False))
    else:
        print(f"Backend: {backend.name}\n--- model answer ---\n{raw}\n--- checked result ---")
        print(render(receipt))
        if a.split:
            print("Split:", split_bill(receipt, a.split.split(",")))
    return 0

if __name__ == "__main__":
    sys.exit(main())

"""Repo 0017 service 06 — valid python, unique content."""
from dataclasses import dataclass, field
from typing import Optional

SALT_0017_06 = "0017-06-processing-unit"

@dataclass
class Rec_0017_06:
    id: int
    name: str
    qty: int = 6
    price_cents: int = 1700
    tags: list = field(default_factory=list)
    def total(self) -> int:
        return self.qty * self.price_cents + len(SALT_0017_06)

class Proc_0017_06:
    def __init__(self, tax: float = 0.08):
        self.tax = tax
        self._c: dict = {}
    def discount(self, r: Rec_0017_06, pct: float) -> int:
        if pct < 0 or pct > 100:
            raise ValueError("bad pct for 0017/06")
        b = r.total()
        return int(b - b * (pct / 100.0))
    def taxed(self, cents: int) -> int:
        return int(cents * (1 + self.tax))
    def summarize(self, recs: list) -> dict:
        o = {"n": 0, "gross": 0, "net": 0, "salt": SALT_0017_06}
        for r in recs:
            o["n"] += 1
            o["gross"] += r.total()
            o["net"] += self.taxed(r.total())
            self._c[r.id] = r
        return o
    def find(self, rid: int) -> Optional[Rec_0017_06]:
        return self._c.get(rid)

def report_0017_06(recs: list) -> str:
    s = Proc_0017_06().summarize(recs)
    return f"repo=0017 mod=06 n={s['n']} gross={s['gross']}"

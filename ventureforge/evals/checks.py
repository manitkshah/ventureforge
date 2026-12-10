"""Deterministic quality checks on a saved report folder. Free, offline and repeatable.

These cover what can be measured without judgment: coverage, citation density, arithmetic,
specificity and actionability. Judgment calls (is the evidence good, does a source support the
claim) are in ``grader.py``.
"""

from __future__ import annotations

import re
from dataclasses import asdict, dataclass, field
from pathlib import Path
from urllib.parse import urlparse

from ..pipeline import weighted_score
from ..report import INLINE_LINK, load_run

# What each stage's instructions ask for, as patterns that must appear in its output.
REQUIRED: dict[str, dict[str, str]] = {
    "framing": {
        "pitch": r"pitch",
        "target customer": r"target customer|beachhead",
        "why now": r"why now",
        "business models": r"business model",
        "riskiest assumptions": r"riskiest assumption",
    },
    "market": {
        "TAM": r"\bTAM\b",
        "SAM": r"\bSAM\b",
        "SOM": r"\bSOM\b",
        "bottom-up sizing": r"bottom[- ]up",
        "growth": r"growth|CAGR",
        "bottom line": r"bottom line",
    },
    "competitors": {
        "comparison table": r"\|.*pric.*\|",
        "reviews": r"review|complain",
        "funding / exits": r"fund|acqui|raised",
        "white space": r"white space|gap",
        "incumbent response": r"incumbent|respond",
    },
    "customers": {
        "where customers talk": r"reddit|forum|communit|review",
        "willingness to pay": r"willingness to pay|already pay|already spend",
        "personas": r"persona",
        "interview guide": r"interview",
        "demand verdict": r"strong|moderate|weak|unproven",
    },
    "economics": {
        "pricing": r"pric",
        "CAC": r"\bCAC\b",
        "LTV": r"\bLTV\b",
        "payback": r"payback",
        "3-year scenarios": r"conservative.*base.*optimistic|three[- ]year|3[- ]year",
        "break-even": r"break[- ]even",
        "sensitivity": r"sensitivit",
    },
    "risks": {
        "regulatory": r"regulat|complian|licens",
        "risk register": r"likelihood.*impact|impact.*likelihood",
        "mitigation": r"mitigat",
        "case studies": r"fail|shut down|struggl",
    },
    "strategy": {
        "positioning": r"positioning",
        "pricing": r"pric",
        "channels": r"channel",
        "first 100 customers": r"first 100",
        "moat": r"moat|defensib",
        "competitive response": r"competitive response|respon",
    },
    "plan": {
        "validation sprint": r"validation",
        "MVP scope": r"\bMVP\b",
        "30/60/90": r"30\s*/\s*60\s*/\s*90|30, 60|90[- ]day",
        "budget": r"budget",
        "KPIs": r"\bKPI",
        "decision gates": r"gate|kill|go/no",
    },
}

# ---------------------------------------------------------------- arithmetic

_SCALE = {"k": 1e3, "K": 1e3, "M": 1e6, "m": 1e6, "B": 1e9, "b": 1e9, "bn": 1e9, "%": 0.01}
_NUM = re.compile(
    r"(?P<lo>\d[\d,]*(?:\.\d+)?)\s*(?P<s1>bn|[kKMmBb%])?\b%?"
    r"(?:\s*(?:–|—|-|to)\s*\$?(?P<hi>\d[\d,]*(?:\.\d+)?))?\s*(?P<s2>bn|[kKMmBb]\b|%)?"
)
_OP = {"×": "*", "x": "*", "X": "*", "*": "*", "÷": "/", "/": "/", "+": "+", "−": "-"}


@dataclass
class Num:
    lo: float
    hi: float

    @property
    def is_range(self) -> bool:
        return self.lo != self.hi


def _num(m: re.Match) -> Num:
    s2 = m.group("s2")
    s1 = m.group("s1") or (s2 if m.group("hi") else None)
    lo = float(m.group("lo").replace(",", "")) * _SCALE.get(s1 or "", 1)
    hi_raw = m.group("hi")
    hi = float(hi_raw.replace(",", "")) * _SCALE.get(s2 or s1 or "", 1) if hi_raw else lo
    if m.group(0).rstrip().endswith("%") and not s1 and not s2:
        lo, hi = lo / 100, hi / 100
    return Num(lo, hi)


def _clean(text: str) -> str:
    text = INLINE_LINK.sub(r"\1", text)
    text = re.sub(r"\([^()]*\)", " ", text)  # parentheticals like "(3 types)" aren't operands
    return text.replace("**", "").replace("$", "").replace("~", "")


def _gap_op(gap: str) -> str | None:
    g = gap.strip()
    if not g:
        return None
    if len(g) == 1 and g in _OP:
        return _OP[g]
    # Unit words may sit before a multiplication ("1.4M events × $20"), never after it; + and −
    # only count without words around them, since prose like "fee + 15% avoided visits" isn't arithmetic.
    m = re.fullmatch(r"([A-Za-z ]{0,25})?\s*([×*÷])", g)
    if m:
        return _OP[m.group(2)]
    if g in ("x", "X"):
        return "*"
    return None


def human(x: float) -> str:
    """Compact number for messages: 2.8M, 0.44bn, 1,250, 0.24."""
    a = abs(x)
    for div, suffix in ((1e9, "bn"), (1e6, "M"), (1e3, "k")):
        if a >= div:
            return f"{x / div:.3g}{suffix}"
    return f"{x:.3g}"


def _evaluate(nums: list[Num], ops: list[str], which: str) -> float:
    expr = []
    for i, n in enumerate(nums):
        expr.append(repr(n.lo if which == "lo" else n.hi))
        if i < len(ops):
            expr.append(ops[i])
    return float(eval(" ".join(expr), {"__builtins__": {}}, {}))  # numbers and + - * / only


def _trailing_expression(segment: str) -> tuple[list[Num], list[str]]:
    """The longest chain of numbers joined by operators at the end of ``segment``."""
    matches = list(_NUM.finditer(segment))
    nums: list[Num] = []
    ops: list[str] = []
    for i in range(len(matches) - 1, -1, -1):
        m = matches[i]
        if not nums:
            if segment[m.end() :].strip(" *_,.:;"):
                return [], []  # words after the last number: not "... = result"
            nums.insert(0, _num(m))
            continue
        op = _gap_op(segment[m.end() : matches[i + 1].start()])
        if op is None:
            break
        nums.insert(0, _num(m))
        ops.insert(0, op)
    return nums, ops


def _half_unit(m: re.Match) -> float:
    """Half a unit in the last displayed digit of a result, e.g. 0.05M for "0.3M"."""
    raw = m.group("hi") or m.group("lo")
    decimals = len(raw.split(".")[1]) if "." in raw else 0
    unit = m.group("s2") or m.group("s1") or ""
    scale = _SCALE.get(unit, 1)
    if unit == "" and m.group(0).rstrip().endswith("%"):
        scale = 0.01
    return 0.5 * 10**-decimals * scale


@dataclass
class MathCheck:
    line: str
    expected: str
    computed: str
    ok: bool


def check_arithmetic(text: str, tolerance: float = 0.05) -> list[MathCheck]:
    """Recompute ``a × b = c`` style arithmetic. Ranges are checked low-to-low and high-to-high.

    A result passes within ``tolerance`` (2.5x that for "≈") or within the rounding of its displayed
    digits. When the computed value is off by more than 5x, the line is skipped as unparseable rather
    than flagged: that is almost always prose the parser misread, not a real error.
    """
    out: list[MathCheck] = []
    for raw in text.splitlines():
        if "=" not in raw and "≈" not in raw:
            continue
        cells = [c for cell in raw.split("|") for c in re.split(r"(?<=[a-z\]\)])\.\s+(?=[A-Z])", cell)]
        for cell in cells:
            line = _clean(cell)
            parts = re.split(r"(=|≈)", line)
            for i in range(0, len(parts) - 2, 2):
                left, sign, right = parts[i], parts[i + 1], parts[i + 2]
                nums, ops = _trailing_expression(left)
                if len(nums) < 2 or not any(o in "*/" for o in ops):
                    continue
                m = _NUM.match(right.strip())
                if not m:
                    continue
                result = _num(m)
                tol = tolerance * (2.5 if sign == "≈" else 1)
                try:
                    lo, hi = _evaluate(nums, ops, "lo"), _evaluate(nums, ops, "hi")
                except ZeroDivisionError:
                    continue

                slack = _half_unit(m)

                def close(a: float, b: float, tol: float = tol, slack: float = slack) -> bool:
                    return abs(a - b) <= max(tol * max(abs(a), abs(b), 1e-9), slack * 1.0001)

                mid = (lo + hi) / 2
                ratio = mid / ((result.lo + result.hi) / 2) if result.hi else 0
                if not 0.2 <= ratio <= 5:
                    continue

                ok = close(lo, result.lo) and close(hi, result.hi)
                if not ok and not result.is_range:  # single result from ranged inputs: midpoint
                    ok = close((lo + hi) / 2, result.lo) or close(lo, result.lo) or close(hi, result.lo)
                out.append(
                    MathCheck(
                        line=cell.strip()[:200],
                        expected=m.group(0).strip(),
                        computed=human(lo) if lo == hi else f"{human(lo)}–{human(hi)}",
                        ok=ok,
                    )
                )
    return out


# ---------------------------------------------------------------- tables and citations


def first_table(text: str) -> list[list[str]]:
    """Rows of the first Markdown table with a header and at least three columns."""
    rows: list[list[str]] = []
    for line in text.splitlines():
        if line.strip().startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                continue
            rows.append(cells)
        elif rows:
            if len(rows[0]) >= 3:
                break
            rows = []
    return rows if rows and len(rows[0]) >= 3 else []


RESEARCH_STAGES = ("market", "competitors", "customers", "economics", "risks")
_ESTIMATE = re.compile(r"estimat|assum|\(est|\best\.|our model|illustrative|\[unverified\]", re.I)
_FIGURE = re.compile(r"(\$\s?\d|\d\s?%|\d[\d,.]*\s?(?:k|K|M|bn|billion|million)\b)")


def _units(text: str) -> list[str]:
    """Sentences and table rows: the units a citation can attach to."""
    units: list[str] = []
    for line in text.splitlines():
        if line.strip().startswith("|"):
            if not re.fullmatch(r"[\s|:-]+", line):
                units.append(line)
        else:
            units.extend(s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z*])", line) if s.strip())
    return units


@dataclass
class StageChecks:
    stage: str
    coverage_missing: list[str]
    words: int
    citations: int
    figures: int
    cited_figures: int
    labeled_figures: int  # not cited, but marked as an estimate, assumption or unverified
    estimate_labels: int
    unverified_tags: int


@dataclass
class ReportChecks:
    folder: str
    verdict: str | None
    score: int | None
    score_recomputed: int | None
    coverage: float
    coverage_missing: dict[str, list[str]]
    citations_per_1k_words: float
    cited_figure_share: float  # research stages: figures with a citation in the same sentence or row
    traceable_figure_share: float  # research stages: cited, or labeled as an estimate
    unique_sources: int
    unique_domains: int
    named_competitors: int
    competitors_with_pricing: int
    kill_criteria: int
    kill_criteria_measurable: float
    assumptions: int
    assumptions_measurable: float
    math_checked: int
    math_errors: list[dict]
    cost_usd: float | None
    minutes: float | None
    stages: list[dict] = field(default_factory=list)

    @property
    def math_ok_share(self) -> float:
        return 1 - len(self.math_errors) / self.math_checked if self.math_checked else 1.0

    def to_dict(self) -> dict:
        d = asdict(self)
        d["math_ok_share"] = round(self.math_ok_share, 3)
        return d


def check_report(folder: Path) -> ReportChecks:
    card, results = load_run(folder)
    stage_checks: list[StageChecks] = []
    required_total = required_found = 0
    missing: dict[str, list[str]] = {}
    urls: set[str] = set()
    math: list[MathCheck] = []

    for key, patterns in REQUIRED.items():
        r = results.get(key)
        text = r.text if r else ""
        miss = [name for name, pat in patterns.items() if not re.search(pat, text, re.I | re.S)]
        required_total += len(patterns)
        required_found += len(patterns) - len(miss)
        if miss:
            missing[key] = miss
        if not r:
            continue
        links = INLINE_LINK.findall(text)
        urls.update(u for _, u in links)
        urls.update(s["url"] for s in r.sources)
        figure_units = [u for u in _units(text) if _FIGURE.search(INLINE_LINK.sub("", u))]
        cited = [u for u in figure_units if INLINE_LINK.search(u)]
        labeled = [u for u in figure_units if not INLINE_LINK.search(u) and _ESTIMATE.search(u)]
        math.extend(check_arithmetic(text))
        stage_checks.append(
            StageChecks(
                stage=key,
                coverage_missing=miss,
                words=len(text.split()),
                citations=len(links),
                figures=len(figure_units),
                cited_figures=len(cited),
                labeled_figures=len(labeled),
                estimate_labels=len(re.findall(r"\bestimate", text, re.I)),
                unverified_tags=len(re.findall(r"\[unverified\]", text, re.I)),
            )
        )

    verdict = card.get("verdict") or (results["verdict"].data if "verdict" in results else None)
    if verdict:
        verdict_keys = ("verdict", "scores", "kill_criteria", "assumptions_to_validate", "profitability")
        miss = [k for k in verdict_keys if not verdict.get(k)]
        required_total += len(verdict_keys)
        required_found += len(verdict_keys) - len(miss)
        if miss:
            missing["verdict"] = miss
    else:
        required_total += 5
        missing["verdict"] = ["verdict stage missing"]

    comp = results.get("competitors")
    rows = first_table(comp.text)[1:] if comp else []
    price_col = None
    if comp and first_table(comp.text):
        header = [h.lower() for h in first_table(comp.text)[0]]
        price_col = next((i for i, h in enumerate(header) if "pric" in h), None)
    priced = [
        r
        for r in rows
        if price_col is not None and price_col < len(r) and re.search(r"\$\s?\d|free|£\s?\d|€\s?\d", r[price_col], re.I)
    ]

    kills = (verdict or {}).get("kill_criteria") or []
    assumptions = (verdict or {}).get("assumptions_to_validate") or []

    def measurable(s: str) -> bool:
        return bool(re.search(r"\d", s))

    words = sum(s.words for s in stage_checks)
    cites = sum(s.citations for s in stage_checks)
    research = [s for s in stage_checks if s.stage in RESEARCH_STAGES]
    figures = sum(s.figures for s in research)
    cited_figures = sum(s.cited_figures for s in research)
    traceable = cited_figures + sum(s.labeled_figures for s in research)
    usage = card.get("usage") or {}
    wall = card.get("wall_seconds")
    return ReportChecks(
        folder=str(folder),
        verdict=(verdict or {}).get("verdict"),
        score=card.get("overall_score"),
        score_recomputed=weighted_score(verdict["scores"]) if verdict else None,
        coverage=required_found / required_total if required_total else 0.0,
        coverage_missing=missing,
        citations_per_1k_words=round(cites / words * 1000, 1) if words else 0.0,
        cited_figure_share=round(cited_figures / figures, 3) if figures else 0.0,
        traceable_figure_share=round(traceable / figures, 3) if figures else 0.0,
        unique_sources=len(urls),
        unique_domains=len({urlparse(u).netloc.removeprefix("www.") for u in urls}),
        named_competitors=len(rows),
        competitors_with_pricing=len(priced),
        kill_criteria=len(kills),
        kill_criteria_measurable=round(sum(map(measurable, kills)) / len(kills), 3) if kills else 0.0,
        assumptions=len(assumptions),
        assumptions_measurable=(
            round(sum(measurable(a.get("success_threshold", "")) for a in assumptions) / len(assumptions), 3)
            if assumptions
            else 0.0
        ),
        math_checked=len(math),
        math_errors=[asdict(m) for m in math if not m.ok],
        cost_usd=usage.get("estimated_cost_usd"),
        minutes=round(wall / 60, 1) if wall else None,
        stages=[asdict(s) for s in stage_checks],
    )

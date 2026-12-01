"""Agreement between analysts.

- pairwise agreement: of all pairs of analysts, which share agree?
- Fleiss' kappa (optional): agreement corrected for chance (Fleiss, 1971).
"""
from __future__ import annotations

from collections import Counter, defaultdict
from itertools import combinations

CATEGORIES = ["OK", "NOT_OK", "UNSURE"]


def by_snippet(rows: list[dict]) -> dict[str, dict[str, str]]:
    """{snippet_id: {analyst: verdict}} - one verdict per analyst per snippet."""
    table: dict[str, dict[str, str]] = defaultdict(dict)
    for r in rows:
        table[r["snippet_id"]][r["analyst"]] = r["verdict"]
    return dict(sorted(table.items()))


def pairwise_agreement(verdicts: list[str]) -> float | None:
    """Share of analyst pairs that gave the same verdict (None if < 2 analysts)."""
    pairs = list(combinations(verdicts, 2))
    if not pairs:
        return None
    return sum(a == b for a, b in pairs) / len(pairs)


def snippet_report(rows: list[dict]) -> list[dict]:
    """One line per snippet: verdict counts and pairwise agreement, lowest first."""
    report = []
    for sid, per_analyst in by_snippet(rows).items():
        verdicts = list(per_analyst.values())
        counts = Counter(verdicts)
        report.append({
            "snippet_id": sid,
            "n": len(verdicts),
            **{c: counts.get(c, 0) for c in CATEGORIES},
            "agreement": pairwise_agreement(verdicts),
        })
    return sorted(report, key=lambda x: (x["agreement"] is None, x["agreement"] or 0))


def overall_agreement(rows: list[dict]) -> float | None:
    """Mean pairwise agreement over all snippets with >= 2 analysts."""
    values = [x["agreement"] for x in snippet_report(rows) if x["agreement"] is not None]
    return sum(values) / len(values) if values else None


def fleiss_parts(rows: list[dict]) -> dict | None:
    """Fleiss' kappa step by step: observed agreement, chance agreement, kappa.

    Uses only snippets rated by the same (maximum) number of analysts.
    Returns {"n_analysts", "n_snippets", "observed", "chance", "kappa", "shares"}.
    """
    table = by_snippet(rows)
    if not table:
        return None
    n = max(len(v) for v in table.values())
    items = [list(v.values()) for v in table.values() if len(v) == n]
    if n < 2 or not items:
        return None
    counts = [Counter(item) for item in items]
    N = len(items)
    shares = {c: sum(cnt[c] for cnt in counts) / (N * n) for c in CATEGORIES}
    P_i = [(sum(v * v for v in cnt.values()) - n) / (n * (n - 1)) for cnt in counts]
    observed = sum(P_i) / N               # = mean pairwise agreement
    chance = sum(p * p for p in shares.values())
    kappa = 1.0 if chance == 1 else (observed - chance) / (1 - chance)
    return {"n_analysts": n, "n_snippets": N, "observed": observed,
            "chance": chance, "kappa": kappa, "shares": shares}


def fleiss_kappa(rows: list[dict]) -> float | None:
    """Fleiss' kappa (Fleiss, 1971); see fleiss_parts for the steps."""
    parts = fleiss_parts(rows)
    return None if parts is None else parts["kappa"]


def format_table(report: list[dict]) -> str:
    """Plain-text table for printing in a terminal or notebook."""
    head = f"{'snippet':<8}{'n':>3}{'OK':>5}{'NOT_OK':>8}{'UNSURE':>8}{'agreement':>11}"
    lines = [head, "-" * len(head)]
    for x in report:
        a = "-" if x["agreement"] is None else f"{x['agreement']:.0%}"
        lines.append(f"{x['snippet_id']:<8}{x['n']:>3}{x['OK']:>5}{x['NOT_OK']:>8}"
                     f"{x['UNSURE']:>8}{a:>11}")
    return "\n".join(lines)

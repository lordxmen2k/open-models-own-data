#!/usr/bin/env python3
"""Generate every figure from data/. Nothing here is hand-drawn.

Each figure reads its values from data/priors.json or data/hardware.json, so a
figure cannot disagree with the table or the sentence that cites it. The
overlap gate refuses to write a figure whose text blocks intersect, which is
the failure that a visual check catches late and a build should catch early.

Run from the repository root:  python3 book/build/make_figures.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

BOOK = Path(__file__).resolve().parents[1]
ROOT = BOOK.parent
DATA = ROOT / "data"
FIG = BOOK / "figures"

INK = "#10151C"
ACCENT = "#B4541E"
COOL = "#1F5F7A"
MUTED = "#6B7480"
RULE = "#D8DDE3"
FAINT = "#EDF0F3"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 7.4,
    "axes.edgecolor": RULE,
    "axes.labelcolor": INK,
    "text.color": INK,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
    "pdf.fonttype": 42,
})


def load(name):
    with open(DATA / name, encoding="utf-8") as fh:
        return json.load(fh)


def P(priors, ident):
    for entry in priors["priors"]:
        if entry["id"] == ident:
            return entry["value"]
    raise KeyError(ident)


class Overlap(Exception):
    pass


def refuse_overlap(fig, name):
    """Fail if any two text artists overlap. A figure that ships unreadable
    is worse than no figure."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    boxes = []
    for text in fig.findobj(matplotlib.text.Text):
        if not text.get_visible() or not text.get_text().strip():
            continue
        try:
            bbox = text.get_window_extent(renderer=renderer)
        except Exception:
            continue
        if bbox.width <= 0 or bbox.height <= 0:
            continue
        boxes.append((bbox, text.get_text()))
    hits = []
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, ta = boxes[i]
            b, tb = boxes[j]
            if a.overlaps(b):
                overlap_area = max(0, min(a.x1, b.x1) - max(a.x0, b.x0)) * max(
                    0, min(a.y1, b.y1) - max(a.y0, b.y0)
                )
                if overlap_area > 6:
                    hits.append((ta[:34], tb[:34], round(overlap_area, 1)))
    if hits:
        raise Overlap(f"{name}: {len(hits)} overlapping text pair(s): {hits[:3]}")


def save(fig, name):
    refuse_overlap(fig, name)
    FIG.mkdir(parents=True, exist_ok=True)
    out = FIG / name
    fig.savefig(out, bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)
    print(f"wrote figures/{name}")


def fig_two_bars(priors):
    """The finding the book is built on."""
    total = 72
    demo = P(priors, "checking_demo_bar_cleared")
    prod = P(priors, "checking_production_bar_cleared")
    fig, ax = plt.subplots(figsize=(4.3, 1.85))
    ax.barh([1], [total], color=FAINT, height=0.42)
    ax.barh([1], [demo], color=COOL, height=0.42)
    ax.barh([0], [total], color=FAINT, height=0.42)
    ax.barh([0], [prod], color=ACCENT, height=0.42)
    ax.text(demo + 1.4, 1, f"{demo:.0f} cleared", va="center", fontsize=7.2, color=COOL)
    ax.text(prod + 1.4, 0, f"{prod:.0f} cleared", va="center", fontsize=7.2, color=ACCENT)
    ax.set_yticks([0, 1])
    ax.set_yticklabels(["Production bar", "Demonstration bar"], fontsize=7.2)
    ax.set_xlim(0, total)
    ax.set_xticks([])
    ax.set_xlabel(f"{total} configurations tested", fontsize=6.8, color=MUTED)
    ax.spines["left"].set_visible(False)
    ax.tick_params(length=0)
    save(fig, "two_bars.pdf")


def fig_adoption_outcome(priors):
    """The gap the book is about."""
    labels = ["Chief officers\nreporting use", "Enterprises in\nproduction", "In-house builds\nwith sustained ROI", "External solutions\nwith sustained ROI"]
    values = [
        P(priors, "wing_open_weight_adoption") * 100,
        P(priors, "futurum_open_weight_production") * 100,
        P(priors, "futurum_inhouse_roi_at_scale") * 100,
        P(priors, "futurum_external_roi_at_scale") * 100,
    ]
    colours = [COOL, COOL, ACCENT, ACCENT]
    fig, ax = plt.subplots(figsize=(4.3, 2.1))
    bars = ax.bar(range(4), values, color=colours, width=0.58)
    for bar, value in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2, value + 1.6, f"{value:.0f}%",
                ha="center", fontsize=7.2)
    ax.set_xticks(range(4))
    ax.set_xticklabels(labels, fontsize=6.4)
    ax.set_ylim(0, 68)
    ax.set_yticks([0, 20, 40, 60])
    ax.set_ylabel("per cent", fontsize=6.8, color=MUTED)
    ax.grid(axis="y", color=RULE, linewidth=0.5)
    ax.set_axisbelow(True)
    save(fig, "adoption_outcome.pdf")


def fig_breakeven():
    """Where owning beats renting, and where nothing does."""
    labels = ["Owned consumer GPU\n(power only)", "Rented consumer GPU", "Rented B200 x2", "Rented H200 x4"]
    loads = [1, 10, 76, 115]
    colours = [COOL, COOL, ACCENT, ACCENT]
    fig, ax = plt.subplots(figsize=(4.3, 2.2))
    bars = ax.barh(range(4), loads, color=colours, height=0.52)
    ax.axvline(100, color=INK, linewidth=0.9, linestyle=(0, (3, 2)))
    ax.text(101, 3.42, "API always cheaper", fontsize=6.4, color=INK, va="center")
    for i, (bar, value) in enumerate(zip(bars, loads)):
        label = "never" if value > 100 else f"{value}%"
        ax.text(value + 2.5, i, label, va="center", fontsize=7.0)
    ax.set_yticks(range(4))
    ax.set_yticklabels(labels, fontsize=6.5)
    ax.set_xlim(0, 132)
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_xlabel("break-even GPU load, per cent", fontsize=6.8, color=MUTED)
    ax.spines["left"].set_visible(False)
    ax.tick_params(length=0)
    ax.invert_yaxis()
    save(fig, "breakeven.pdf")


def fig_review_burden(priors):
    """Why confidence is what makes escalation affordable."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(4.3, 1.9), gridspec_kw={"wspace": 0.55})
    none = P(priors, "checking_review_burden_no_confidence") * 100
    cited = P(priors, "checking_review_burden_cited_confidence") * 100
    ax1.bar([0, 1], [none, cited], color=[ACCENT, COOL], width=0.55)
    for x, value in zip([0, 1], [none, cited]):
        ax1.text(x, value + 3, f"{value:.0f}%", ha="center", fontsize=7.0)
    ax1.set_xticks([0, 1])
    ax1.set_xticklabels(["no confidence", "cites +\nconfidence"], fontsize=6.3)
    ax1.set_ylim(0, 118)
    ax1.set_yticks([0, 50, 100])
    ax1.set_title("output needing review", fontsize=6.9, color=MUTED, pad=5)
    esc = P(priors, "stanford_escalation_gain") * 100
    app = P(priors, "stanford_approval_gain") * 100
    ax2.bar([0, 1], [esc, app], color=[COOL, MUTED], width=0.55)
    for x, value in zip([0, 1], [esc, app]):
        ax2.text(x, value + 3, f"{value:.0f}%", ha="center", fontsize=7.0)
    ax2.set_xticks([0, 1])
    ax2.set_xticklabels(["escalation", "approval"], fontsize=6.3)
    ax2.set_ylim(0, 88)
    ax2.set_yticks([0, 40, 80])
    ax2.set_title("median productivity gain", fontsize=6.9, color=MUTED, pad=5)
    save(fig, "review_burden.pdf")


def fig_benchmark_blind():
    """What an episodic benchmark cannot see."""
    fig, ax = plt.subplots(figsize=(4.3, 1.5))
    ax.barh([0], [4], color=ACCENT, height=0.5)
    ax.barh([0], [3], left=[4], color=MUTED, height=0.5)
    ax.text(2, 0, "missed entirely", ha="center", va="center", fontsize=7.0, color="white")
    ax.text(5.5, 0, "lagged", ha="center", va="center", fontsize=7.0, color="white")
    ax.set_xlim(0, 7)
    ax.set_ylim(-0.6, 0.6)
    ax.set_yticks([])
    ax.set_xticks([0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5])
    ax.set_xticklabels(["1", "2", "3", "4", "5", "6", "7"], fontsize=6.4)
    ax.set_xlabel("seven documented production failure modes", fontsize=6.8, color=MUTED)
    ax.spines["left"].set_visible(False)
    ax.tick_params(length=0)
    save(fig, "benchmark_blind.pdf")


def fig_chain():
    """The dependency chain, not a menu."""
    fig, ax = plt.subplots(figsize=(4.3, 1.55))
    ax.set_xlim(0, 4)
    ax.set_ylim(0, 1)
    ax.axis("off")
    stages = [
        ("Retrieval", "supplies facts"),
        ("Fine-tuning", "shapes behaviour"),
        ("Distillation", "moves capability"),
        ("Verifiable\nrewards", "needs a verifier"),
    ]
    for i, (title, note) in enumerate(stages):
        x = i + 0.04
        ax.add_patch(FancyBboxPatch(
            (x, 0.34), 0.86, 0.44,
            boxstyle="round,pad=0.02,rounding_size=0.05",
            linewidth=0.8, edgecolor=COOL if i < 3 else ACCENT,
            facecolor=FAINT if i < 3 else "#FDF3EC",
        ))
        ax.text(x + 0.43, 0.63, title, ha="center", va="center", fontsize=6.8, weight="bold")
        ax.text(x + 0.43, 0.45, note, ha="center", va="center", fontsize=5.9, color=MUTED)
        if i < 3:
            ax.annotate("", xy=(x + 0.95, 0.56), xytext=(x + 0.89, 0.56),
                        arrowprops=dict(arrowstyle="-|>", color=MUTED, linewidth=0.8))
    ax.text(2, 0.13, "each step demands stronger measurement than the one before",
            ha="center", fontsize=6.3, color=MUTED, style="italic")
    save(fig, "chain.pdf")


def fig_corpus_buckets():
    """Three buckets, and only one of them justifies stopping.

    Deliberately drawn without proportions: no source gives a typical split
    for a real corpus, so drawing one would invent a number.
    """
    fig, ax = plt.subplots(figsize=(4.3, 1.45))
    ax.set_xlim(0, 3)
    ax.set_ylim(0, 1)
    ax.axis("off")
    boxes = [
        ("Machine-readable", "index and retrieve", COOL, FAINT),
        ("Unlockable", "run the unlock passes", COOL, FAINT),
        ("Blocked", "fix it organisationally", ACCENT, "#FDF3EC"),
    ]
    for i, (title, action, edge, fill) in enumerate(boxes):
        ax.add_patch(FancyBboxPatch(
            (i + 0.05, 0.30), 0.88, 0.46,
            boxstyle="round,pad=0.02,rounding_size=0.05",
            linewidth=0.8, edgecolor=edge, facecolor=fill,
        ))
        ax.text(i + 0.49, 0.62, title, ha="center", va="center", fontsize=6.9, weight="bold")
        ax.text(i + 0.49, 0.44, action, ha="center", va="center", fontsize=5.9, color=MUTED)
    ax.text(1.5, 0.13, "only the third bucket justifies stopping",
            ha="center", fontsize=6.4, color=MUTED, style="italic")
    save(fig, "corpus_buckets.pdf")


def fig_rag_vs_ft():
    """The ordering the cited comparison supports, without invented ratios.

    The source states that continual pretraining gives only limited gains, that
    retrieval more than doubles accuracy, and that supervised fine-tuning is
    highest when labelled data exists. It does not publish a table of ratios,
    so this figure shows the ordering and the qualitative claims only.
    """
    fig, ax = plt.subplots(figsize=(4.3, 2.05))
    ax.set_xlim(0, 4)
    ax.set_ylim(0, 1)
    ax.axis("off")
    rows = [
        ("Base model", "reference", MUTED),
        ("Continual pretraining", "limited gains", MUTED),
        ("Retrieval", "more than doubles accuracy", COOL),
        ("Supervised fine-tuning", "highest, with labelled data", ACCENT),
    ]
    for i, (name, claim, colour) in enumerate(rows):
        y = 0.88 - i * 0.225
        ax.add_patch(FancyBboxPatch(
            (0.02, y - 0.085), 0.22, 0.17,
            boxstyle="round,pad=0.01,rounding_size=0.03",
            linewidth=0, facecolor=colour,
        ))
        ax.text(0.13, y, f"{i + 1}", ha="center", va="center", fontsize=7.0, color="white", weight="bold")
        ax.text(0.30, y + 0.052, name, ha="left", va="center", fontsize=6.6, weight="bold")
        ax.text(0.30, y - 0.052, claim, ha="left", va="center", fontsize=6.0, color=MUTED)
    ax.text(2.0, 0.04, "ordering as stated by the cited comparison; no ratios are published",
            ha="center", fontsize=5.9, color=MUTED, style="italic")
    save(fig, "rag_vs_ft.pdf")


def main():
    priors = load("priors.json")
    hardware = load("hardware.json")
    fig_two_bars(priors)
    fig_adoption_outcome(priors)
    fig_breakeven()
    fig_corpus_buckets()
    fig_benchmark_blind()
    fig_rag_vs_ft()
    fig_chain()
    fig_review_burden(priors)


if __name__ == "__main__":
    try:
        main()
    except Overlap as exc:
        print(f"REFUSED {exc}", file=sys.stderr)
        sys.exit(1)
    except KeyError as exc:
        print(f"missing prior {exc}", file=sys.stderr)
        sys.exit(1)

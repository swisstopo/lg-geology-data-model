"""Translation coverage of the geolcodes and of the datamodel descriptions."""

from typing import Any, Iterable

import pandas as pd

LANGUAGES = ("DE", "FR", "IT", "EN")


def geolcode_coverage(
    translation_df: pd.DataFrame, codes: Iterable[str]
) -> dict[str, int]:
    """Count the codes having a translation, per language.

    Rows coming from the coded domains only hold the German label (also copied
    into FR), so they only count for DE.
    """
    used = translation_df.reindex(list(codes)).fillna("")
    counts = {}
    for lang in LANGUAGES:
        translated = ~used[lang].isin(["", "-"])
        if lang != "DE":
            translated &= used["source"] != "coded_domains"
        counts[lang] = int(translated.sum())
    return counts


def description_coverage(model: Any) -> tuple[int, dict[str, int]]:
    """Return the number of `description` entries and how many exist per language."""
    descriptions = []

    def walk(node):
        if isinstance(node, dict):
            for key, value in node.items():
                if key == "description":
                    descriptions.append(value)
                else:
                    walk(value)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    walk(model)
    counts = {
        lang: sum(
            isinstance(d, dict) and bool(str(d.get(lang.lower()) or "").strip())
            for d in descriptions
        )
        for lang in LANGUAGES
    }
    return len(descriptions), counts


def format_summary(translation_df: pd.DataFrame, codes: set[str], model: Any) -> str:
    """Render both coverages as a Markdown table."""

    def cell(count, total):
        if not total:
            return "-"
        # Round down, so that 100% really means nothing is missing
        return f"{count} ({1000 * count // total / 10:.1f}%)"

    geolcodes = geolcode_coverage(translation_df, codes)
    total_descriptions, descriptions = description_coverage(model)

    rows = [
        "## Translation coverage",
        "",
        f"| Language | Geolcodes (of {len(codes)}) "
        f"| datamodel.yaml descriptions (of {total_descriptions}) |",
        "|---|---|---|",
    ]
    rows += [
        f"| {lang} | {cell(geolcodes[lang], len(codes))} "
        f"| {cell(descriptions[lang], total_descriptions)} |"
        for lang in LANGUAGES
    ]
    return "\n".join(rows) + "\n"

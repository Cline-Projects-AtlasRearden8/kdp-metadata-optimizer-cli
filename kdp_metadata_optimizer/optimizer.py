"""Optimization logic for KDP book metadata with territory-aware scenario comparisons."""

from typing import Dict, List, Any
from .validator import validate_keywords, validate_categories, KDP_KEYWORD_MAX_CHARS, KDP_DESC_MAX_WORDS


# Territory mapping for KDP - each territory has different keyword/category performance
# These are simplified performance indicators based on KDP market data
TERRITORY_PERFORMANCE = {
    "US": {"keyword_weight": 1.0, "category_weight": 1.0, "description_factor": 1.0},
    "UK": {"keyword_weight": 0.95, "category_weight": 1.0, "description_factor": 1.0},
    "DE": {"keyword_weight": 0.9, "category_weight": 1.0, "description_factor": 1.0},
    "JP": {"keyword_weight": 0.85, "category_weight": 0.95, "description_factor": 0.95},
    "CA": {"keyword_weight": 1.0, "category_weight": 1.0, "description_factor": 1.0},
    "FR": {"keyword_weight": 0.9, "category_weight": 1.0, "description_factor": 1.0},
    "IT": {"keyword_weight": 0.88, "category_weight": 1.0, "description_factor": 1.0},
    "ES": {"keyword_weight": 0.88, "category_weight": 1.0, "description_factor": 1.0},
    "IN": {"keyword_weight": 0.8, "category_weight": 1.0, "description_factor": 1.0},
    "AU": {"keyword_weight": 0.95, "category_weight": 1.0, "description_factor": 1.0},
}


def compare_scenarios(
    current_keywords: str,
    proposed_keywords: str,
    current_categories: str,
    proposed_categories: str,
    current_description_words: int,
    proposed_description_words: int,
    territories: List[str] = None,
) -> dict:
    """Compare current vs proposed KDP metadata scenarios across territories.

    Returns a dict with comparison results including territory-aware scores.
    """
    curr_kw_valid, curr_kw, _ = validate_keywords(current_keywords)
    prop_kw_valid, prop_kw, _ = validate_keywords(proposed_keywords)

    curr_cat_valid, cat_error = validate_categories(current_categories)
    prop_cat_valid, _ = validate_categories(proposed_categories)

    # Calculate scores per territory
    territories = territories or ["US"]
    results = {}

    for terr in territories:
        terr_data = TERRITORY_PERFORMANCE.get(
            terr, TERRITORY_PERFORMANCE["US"]
        )

        # Current scenario score
        curr_kw_score = 0
        if curr_kw_valid and curr_kw:
            curr_kw_score = sum(len(k) for k in curr_kw) / KDP_KEYWORD_MAX_CHARS * terr_data["keyword_weight"]

        curr_cat_score = 1.0 if curr_cat_valid else 0.0

        curr_desc_score = (
            min(current_description_words, KDP_DESC_MAX_WORDS) / KDP_DESC_MAX_WORDS * terr_data["description_factor"]
        )

        curr_total = (curr_kw_score + curr_cat_score + curr_desc_score) / 3.0

        # Proposed scenario score
        prop_kw_score = 0
        if prop_kw_valid and prop_kw:
            prop_kw_score = sum(len(k) for k in prop_kw) / KDP_KEYWORD_MAX_CHARS * terr_data["keyword_weight"]

        prop_cat_score = 1.0 if prop_cat_valid else 0.0

        prop_desc_score = (
            min(proposed_description_words, KDP_DESC_MAX_WORDS) / KDP_DESC_MAX_WORDS * terr_data["description_factor"]
        )

        prop_total = (prop_kw_score + prop_cat_score + prop_desc_score) / 3.0

        # Improvement delta
        improvement = prop_total - curr_total

        results[terr] = {
            "current": {
                "keywords": curr_kw,
                "categories_valid": curr_cat_valid,
                "description_words": current_description_words,
                "score": round(curr_total, 3),
            },
            "proposed": {
                "keywords": prop_kw if prop_kw_valid else [],
                "categories_valid": prop_cat_valid,
                "description_words": proposed_description_words,
                "score": round(prop_total, 3),
            },
            "improvement": round(improvement, 3),
            "improvement_pct": round((improvement / max(curr_total, 0.001)) * 100, 1),
        }

    return {"scenarios": results, "overall_improvement": sum(r["improvement"] for r in results.values()) / len(results) if results else 0}


def generate_report(validation_result: dict, comparison_result: dict = None) -> dict:
    """Generate an exportable report from validation and comparison results.

    Returns a dict structured for CSV/JSON export.
    """
    report = {
        "overall_valid": validation_result.get("overall_valid", False),
        "keywords": "; ".join(validation_result.get("keywords", [])),
        "keywords_error": validation_result.get("keywords_error", ""),
        "categories_error": validation_result.get("categories_error", ""),
        "description_error": validation_result.get("description_error", ""),
    }

    if comparison_result:
        scenarios = comparison_result.get("scenarios", {})
        for terr, data in scenarios.items():
            report[f"{terr}_current_score"] = data["current"]["score"]
            report[f"{terr}_proposed_score"] = data["proposed"]["score"]
            report[f"{terr}_improvement"] = data["improvement"]
            report[f"{terr}_improvement_pct"] = data["improvement_pct"]

        report["overall_improvement"] = comparison_result.get("overall_improvement", 0)

    return report
"""Validation logic for KDP book metadata."""

import re
from typing import List, Tuple


# KDP has a 50-character limit for backend keywords
KDP_KEYWORD_MAX_CHARS = 50
# KDP allows up to 7 keywords in the backend
KDP_KEYWORD_MAX_COUNT = 7
# KDP description can be up to 4000 words, but we validate formatting
KDP_DESC_MIN_WORDS = 10
KDP_DESC_MAX_WORDS = 4000
# KDP category paths are limited to 2 levels deep typically
KDP_CATEGORY_MAX_DEPTH = 2


def validate_keywords(keywords: str) -> Tuple[bool, List[str], str]:
    """Validate KDP backend keywords.

    Returns (is_valid, parsed_keywords, error_message).
    """
    if not keywords or not keywords.strip():
        return False, [], "Keywords are required"

    parsed = [k.strip() for k in keywords.split(",") if k.strip()]

    if len(parsed) > KDP_KEYWORD_MAX_COUNT:
        return False, parsed, f"Too many keywords: maximum {KDP_KEYWORD_MAX_COUNT} allowed"

    total_chars = sum(len(k) for k in parsed)
    if total_chars > KDP_KEYWORD_MAX_CHARS:
        return False, parsed, f"Too many characters: maximum {KDP_KEYWORD_MAX_CHARS} allowed"

    # Check for invalid characters (keep alphanumeric, spaces, hyphens, apostrophes)
    for k in parsed:
        if not re.match(r"^[a-zA-Z0-9\s'-]+$", k):
            return False, parsed, f"Invalid keyword format: '{k}' - only letters, numbers, spaces, hyphens, and apostrophes allowed"

    return True, parsed, ""


def validate_categories(categories: str, max_depth: int = KDP_CATEGORY_MAX_DEPTH) -> Tuple[bool, str]:
    """Validate KDP category paths.

    Returns (is_valid, error_message).
    """
    if not categories or not categories.strip():
        return False, "Categories are required"

    parts = [p.strip() for p in categories.split(">")]

    if len(parts) > max_depth:
        return False, f"Too many category levels: maximum {max_depth} levels allowed (e.g., 'Books > Science Fiction')"

    for part in parts:
        if not part:
            return False, "Empty category level found"
        if len(part) > 100:
            return False, f"Category level too long: maximum 100 characters"

    return True, ""


def validate_description(description: str) -> Tuple[bool, str]:
    """Validate KDP book description.

    Returns (is_valid, error_message).
    """
    if not description or not description.strip():
        return False, "Description is required"

    words = description.strip().split()

    if len(words) < KDP_DESC_MIN_WORDS:
        return False, f"Description too short: minimum {KDP_DESC_MIN_WORDS} words required"

    if len(words) > KDP_DESC_MAX_WORDS:
        return False, f"Description too long: maximum {KDP_DESC_MAX_WORDS} words allowed"

    # Check for common formatting issues
    if "\r\n" in description or "\r" in description:
        return False, "Description contains Windows line breaks (\\r\\n or \\r) - use Unix line breaks only"

    # Check for excessive bold/italic markers that might render poorly
    bold_count = description.count("**")
    if bold_count > 0 and bold_count % 2 != 0:
        return False, "Description has unbalanced bold markers"

    italic_count = description.count("*")
    if italic_count > 0 and italic_count % 2 != 0:
        return False, "Description has unbalanced italic markers"

    return True, ""


def validate_all(title: str, keywords: str, categories: str, description: str) -> dict:
    """Validate all KDP metadata and return a comprehensive report.

    Returns a dict with validation results for each field.
    """
    k_valid, k_parsed, k_error = validate_keywords(keywords)
    c_valid, c_error = validate_categories(categories)
    d_valid, d_error = validate_description(description)

    return {
        "title_valid": bool(title and title.strip()),
        "keywords_valid": k_valid,
        "keywords": k_parsed if k_valid else [],
        "keywords_error": k_error,
        "categories_valid": c_valid,
        "categories_error": c_error,
        "description_valid": d_valid,
        "description_error": d_error,
        "overall_valid": k_valid and c_valid and d_valid,
    }
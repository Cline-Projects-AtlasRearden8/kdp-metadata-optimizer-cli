"""Pytest tests for KDP Metadata Optimizer validator."""

from kdp_metadata_optimizer.validator import validate_all, validate_keywords, validate_categories, validate_description


def test_validate_all_valid_metadata():
    result = validate_all(
        title="The Massive AI Manual",
        keywords="AI, artificial intelligence, machine learning",
        categories="Computers & Technology, Science Fiction",
        description="This is a comprehensive guide to AI tools and agents for beginners looking to understand artificial intelligence step by step.",
    )
    assert result["overall_valid"] is True
    assert result["keywords_valid"] is True
    assert result["categories_valid"] is True
    assert result["description_valid"] is True


def test_validate_all_empty_keywords():
    result = validate_all(
        title="Test Book",
        keywords="",
        categories="Books > Nonfiction",
        description="A short description.",
    )
    assert result["overall_valid"] is False
    assert result["keywords_valid"] is False


def test_validate_all_too_many_keywords():
    result = validate_all(
        title="Test Book",
        keywords="keyword1,keyword2,keyword3,keyword4,keyword5,keyword6,keyword7,keyword8",
        categories="Books > Nonfiction",
        description="A short description.",
    )
    assert result["overall_valid"] is False
    assert result["keywords_valid"] is False


def test_validate_all_too_many_characters():
    result = validate_all(
        title="Test Book",
        keywords="aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
        categories="Books > Nonfiction",
        description="A short description.",
    )
    assert result["overall_valid"] is False
    assert result["keywords_valid"] is False


def test_validate_all_invalid_keyword_chars():
    result = validate_all(
        title="Test Book",
        keywords="AI, artificial intelligence, machine learning!@#",
        categories="Books > Nonfiction",
        description="A short description.",
    )
    assert result["overall_valid"] is False
    assert result["keywords_valid"] is False


def test_validate_all_empty_categories():
    result = validate_all(
        title="Test Book",
        keywords="AI",
        categories="",
        description="A short description.",
    )
    assert result["overall_valid"] is False


def test_validate_all_too_many_category_levels():
    result = validate_all(
        title="Test Book",
        keywords="AI",
        categories="Books > Science Fiction > Space Opera",
        description="A short description.",
    )
    assert result["overall_valid"] is False


def test_validate_all_valid_categories():
    result = validate_all(
        title="Test Book",
        keywords="AI",
        categories="Books > Science Fiction",
        description="A short description.",
    )
    assert result["categories_valid"] is True


def test_validate_all_too_short_description():
    result = validate_all(
        title="Test Book",
        keywords="AI",
        categories="Books > Nonfiction",
        description="Too short",
    )
    assert result["overall_valid"] is False


def test_validate_all_balanced_formatting():
    result = validate_all(
        title="Test Book",
        keywords="AI",
        categories="Books > Nonfiction",
        description="This is a well formatted description with **bold** and *italic* text for readability.",
    )
    assert result["description_valid"] is True


def test_validate_all_unbalanced_bold():
    result = validate_all(
        title="Test Book",
        keywords="AI",
        categories="Books > Nonfiction",
        description="This has **unbalanced bold",
    )
    assert result["description_valid"] is False


def test_validate_all_unbalanced_italic():
    result = validate_all(
        title="Test Book",
        keywords="AI",
        categories="Books > Nonfiction",
        description="This has *unbalanced italic",
    )
    assert result["description_valid"] is False


def test_validate_keywords_basic():
    is_valid, parsed, error = validate_keywords("AI, artificial intelligence")
    assert is_valid is True
    assert parsed == ["AI", "artificial intelligence"]


def test_validate_keywords_max_count():
    is_valid, parsed, error = validate_keywords("a,b,c,d,e,f,g,h")
    assert is_valid is False
    assert len(parsed) == 8


def test_validate_keywords_max_chars():
    is_valid, parsed, error = validate_keywords("aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa")
    assert is_valid is False


def test_validate_categories_basic():
    is_valid, error = validate_categories("Books > Science Fiction")
    assert is_valid is True


def test_validate_categories_too_deep():
    is_valid, error = validate_categories("Books > Science Fiction > Space Opera")
    assert is_valid is False


def test_description_min_max_words():
    is_valid, _ = validate_description("one two three four five six seven eight nine ten")
    assert is_valid is True

    is_valid, _ = validate_description("one two three")
    assert is_valid is False


def test_description_balanced_formatting():
    is_valid, _ = validate_description("Check out **this book** and *that one* too for more information")
    assert is_valid is True

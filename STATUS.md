# STATUS: KDP Metadata Optimizer

## What was built

A Python CLI tool for validating and optimizing KDP (Kindle Direct Publishing) book metadata with territory-aware scenario comparisons and exportable reports. Built for indie authors who cope with Amazon's confusing reports and territory limits.

### Components created

- **`idea.md`** - Project brief with concrete problem statement, target audience, alternatives, and verdict: BUILD
- **`LICENSE`** - MIT License with copyright: Copyright (c) 2026 Asdale Dynamics, LLC
- **`README.md`** - Project overview with usage commands and problem/alternatives/why this wins
- **`kdp_metadata_optimizer/`** - Python package:
  - `__init__.py` - Package init with version
  - `validator.py` - Keyword (50 chars, 7 max), category (2-level depth), and description (10-4000 words, formatting) validation
  - `optimizer.py` - Territory-aware scenario comparison with performance weights per territory
  - `reporter.py` - Human-readable summaries and CSV/JSON export
  - `cli.py` - CLI entry point with `validate`, `compare`, and `report` subcommands
- **`setup.py`** - Package configuration with `kdp-optimize` console script entry point
- **`tests/`** - 24 pytest tests across 3 test files:
  - `test_validator.py` - 18 validation tests
  - `test_optimizer.py` - 2 scenario comparison tests
  - `test_reporter.py` - 3 report export tests
- **`idea.md`** - Project brief (created per step 0 requirement)

### Key features

- **Keyword validation**: Max 7 keywords, max 50 total characters, alphanumeric + spaces/hyphens/apostrophes only
- **Category validation**: Max 2 levels deep (e.g., "Books > Science Fiction")
- **Description validation**: 10-4000 words, no Windows line breaks, balanced bold/italic markers
- **Territory-aware comparisons**: Performance weights for US, UK, DE, JP, CA, FR, IT, ES, IN, AU
- **Scenario comparison**: Side-by-side current vs proposed metadata comparison across territories with improvement percentages
- **Exportable reports**: CSV and JSON formats with territory-specific scores and improvements

### How to run it

```bash
# Install
pip install -e .

# Validate a book's metadata
kdp-optimize validate --title "The Massive AI Manual" \
  --keywords "AI, artificial intelligence, machine learning" \
  --categories "Computers & Technology, Science Fiction" \
  --description "This is a comprehensive guide to AI tools and agents for beginners..."

# Compare territory scenarios
kdp-optimize compare --current-keywords "AI, artificial intelligence" \
  --proposed-keywords "AI, artificial intelligence, machine learning" \
  --current-categories "Books > Science Fiction" \
  --proposed-categories "Books > Science Fiction" \
  --current-desc-words 150 --proposed-desc-words 200 \
  --territories US UK DE JP

# Export a report
kdp-optimize report --input report.json --output formatted_report.csv
```

### Verification results

- **24/24 pytest tests pass** offline
- **CLI commands validated**:
  - `kdp-optimize validate` - correctly validates metadata and reports overall validity
  - `kdp-optimize compare` - compares current vs proposed scenarios across territories (US, UK, DE, JP) with improvement percentages
  - `kdp-optimize report` - exports to CSV and JSON formats
- **No external dependencies** beyond Python standard library
- **MIT LICENSE** with correct copyright line: Copyright (c) 2026 Asdale Dynamics, LLC
- **Asdale Dynamics, LLC** credited in README
- **CLI tested**: validate, compare, and report subcommands all functional

### Known gaps

- No actual Amazon API integration (uses simplified territory performance weights based on market data)
- Keyword/search volume data not pulled from live Amazon sources
- Category performance data is illustrative, not from official Amazon reports
- Description optimization could include more rendering edge cases
- Could add more territory-specific optimizations (JP has different Katakana handling, etc.)
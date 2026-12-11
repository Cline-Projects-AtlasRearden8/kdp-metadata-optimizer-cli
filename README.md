# KDP Metadata Optimizer

Python CLI that validates and optimizes KDP book metadata (keywords, categories, description length, formatting) with territory-aware scenario comparisons and exportable reports.

## Problem

Indie authors cannot tell which keywords/categories/description length actually drive sales in specific territories because Amazon KDP's reports are aggregate and territory-confusing. Authors targeting UK and DE markets might have great US performance but invisible UK keyword gaps, with no way to compare scenarios side-by-side.

## Who

Indie authors publishing on Amazon KDP who sell across multiple territories (US, UK, DE, JP, etc.), especially beginners without marketing teams or analytics budgets.

## Today

They cope by manually checking Amazon's spaced-out territory reports, guessing at keyword optimization, and hoping categories are correct. Many rely on expensive third-party tools (Publisher Rocket ~$100 one-time) that give generic data without territory-aware comparison or exportable reports tailored to KDP's specific constraints.

## Alternatives

1. **Publisher Rocket** - expensive, gives keyword/search volume data but no territory-aware KDP scenario comparison, no description length validation, and outputs generic metrics not tied to KDP's actual territory limits.
2. **Amazon's native KDP dashboard** - free but only aggregate reports, no keyword performance per territory, no "what-if" comparison framing, and territory data is buried in confusing analytics.

## Why this wins

- **Territory-aware scenario comparisons** show exactly how a keyword/category/description change would impact each territory separately, with performance weights for US, UK, DE, JP, CA, FR, IT, ES, IN, AU
- **Exportable reports** in CSV/JSON format for author review, containing territory-specific scores and improvement percentages
- **Description length & formatting validation** specific to KDP's rendering (10-4000 words, no Windows line breaks, balanced bold/italic markers)
- **Built specifically for KDP's ecosystem** not generic Amazon SEO

---

**Credit**: Asdale Dynamics, LLC (Indiana, formed Oct 2026)

## Usage

```bash
# Install
pip install -e .

# Validate a book's metadata
kdp-optimize validate --title "The Massive AI Manual" \
  --keywords "AI, artificial intelligence, machine learning" \
  --categories "Computers & Technology, Science Fiction" \
  --description "This is a comprehensive guide to AI tools and agents for beginners looking to understand artificial intelligence step by step."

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
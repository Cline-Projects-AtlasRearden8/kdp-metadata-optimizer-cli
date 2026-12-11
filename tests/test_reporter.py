"""Pytest tests for KDP Metadata Optimizer reporter."""

from kdp_metadata_optimizer.reporter import export_to_csv, export_to_json, format_summary
import tempfile
import os


def test_format_summary():
    result = {
        'overall_valid': True,
        'keywords_valid': True,
        'keywords': ['AI', 'artificial intelligence'],
        'categories_valid': True,
        'categories_error': '',
        'description_valid': True,
        'description_error': '',
    }
    summary = format_summary(result)
    assert 'KDP METADATA OPTIMIZER' in summary
    assert 'VALIDATION' in summary


def test_export_to_csv():
    report = {
        'overall_valid': True,
        'keywords': 'AI; artificial intelligence',
        'keywords_error': '',
        'categories_error': '',
        'description_error': '',
        'US_current_score': 0.85,
        'US_proposed_score': 0.92,
        'US_improvement': 0.07,
        'US_improvement_pct': 8.5,
    }
    with tempfile.NamedTemporaryFile(suffix='.csv', delete=False) as f:
        filepath = f.name
    try:
        export_to_csv(report, filepath)
        with open(filepath, 'r') as f:
            content = f.read()
        assert 'overall_valid' in content
        assert 'US_current_score' in content
    finally:
        os.unlink(filepath)


def test_export_to_json():
    report = {
        'overall_valid': True,
        'keywords': 'AI; artificial intelligence',
    }
    with tempfile.NamedTemporaryFile(suffix='.json', delete=False) as f:
        filepath = f.name
    try:
        export_to_json(report, filepath)
        with open(filepath, 'r') as f:
            content = f.read()
        import json
        parsed = json.loads(content)
        assert parsed['overall_valid'] is True
    finally:
        os.unlink(filepath)

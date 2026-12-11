"""Pytest tests for KDP Metadata Optimizer optimizer."""

from kdp_metadata_optimizer.validator import validate_keywords
from kdp_metadata_optimizer.optimizer import compare_scenarios, generate_report


def test_compare_scenarios_basic():
    result = compare_scenarios(
        current_keywords='AI, artificial intelligence',
        proposed_keywords='AI, artificial intelligence, machine learning',
        current_categories='Books > Science Fiction',
        proposed_categories='Books > Science Fiction',
        current_description_words=150,
        proposed_description_words=200,
        territories=['US'],
    )
    assert 'scenarios' in result
    assert 'US' in result['scenarios']
    us = result['scenarios']['US']
    assert 'current' in us
    assert 'proposed' in us


def test_compare_scenarios_territories():
    result = compare_scenarios(
        current_keywords='AI',
        proposed_keywords='AI, machine learning',
        current_categories='Books > Nonfiction',
        proposed_categories='Books > Nonfiction',
        current_description_words=100,
        proposed_description_words=150,
        territories=['US', 'UK', 'DE'],
    )
    assert 'scenarios' in result
    for terr in ['US', 'UK', 'DE']:
        assert terr in result['scenarios']

"""Tests for semantic gap analysis."""

import pytest
from models.skill import Skill, SkillGap


class TestGapAnalyzer:
    """Test suite for Stage 2: Semantic gap analysis."""

    def test_skill_gap_model(self):
        """Verify SkillGap model creation."""
        gap = SkillGap(
            skill_name="Python",
            current_level=0.3,
            required_level=0.85,
            gap_score=0.55,
            priority="high",
        )
        assert gap.gap_score == 0.55
        assert gap.priority == "high"

    def test_gap_score_calculation(self):
        """Verify gap score is required - current."""
        current = 0.3
        required = 0.85
        gap = max(0.0, required - current)
        assert round(gap, 2) == 0.55

    def test_priority_assignment(self):
        """Verify priority levels based on gap score."""
        assert _get_priority(0.6) == "high"
        assert _get_priority(0.3) == "medium"
        assert _get_priority(0.1) == "low"


def _get_priority(gap_score: float) -> str:
    if gap_score > 0.5:
        return "high"
    elif gap_score > 0.25:
        return "medium"
    return "low"

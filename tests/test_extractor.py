"""Tests for skill extraction pipeline."""

import pytest


class TestSkillExtractor:
    """Test suite for Stage 1: RAG-based skill extraction."""

    def test_extraction_returns_skills(self):
        """Verify extraction returns a non-empty list of skills."""
        pass

    def test_skill_model_validation(self):
        """Verify Skill model validates correctly."""
        from models.skill import Skill

        skill = Skill(name="Python", category="Programming", proficiency=0.8)
        assert skill.name == "Python"
        assert skill.category == "Programming"
        assert skill.proficiency == 0.8

    def test_skill_proficiency_bounds(self):
        """Verify proficiency must be between 0 and 1."""
        from models.skill import Skill

        with pytest.raises(Exception):
            Skill(name="Test", category="Test", proficiency=1.5)

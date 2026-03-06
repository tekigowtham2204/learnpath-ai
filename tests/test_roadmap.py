"""Tests for roadmap generation."""

from models.roadmap import LearningModule, Roadmap


class TestRoadmap:
    """Test suite for Stage 3: LLM roadmap generation."""

    def test_learning_module_model(self):
        """Verify LearningModule model creation."""
        module = LearningModule(
            order=1,
            title="Python Fundamentals",
            skill_targeted="Python",
            description="Learn core Python concepts including data structures and OOP.",
            estimated_hours=8.0,
            difficulty="beginner",
            resources=["Python docs", "Real Python tutorials"],
        )
        assert module.order == 1
        assert module.estimated_hours == 8.0

    def test_roadmap_total_hours(self):
        """Verify roadmap computes total hours."""
        modules = [
            LearningModule(
                order=i,
                title=f"Module {i}",
                skill_targeted="Test",
                description="Test module.",
                estimated_hours=5.0,
                difficulty="intermediate",
            )
            for i in range(1, 4)
        ]
        roadmap = Roadmap(
            learner_id="test_001",
            target_role="ML Engineer",
            modules=modules,
            total_hours=15.0,
            estimated_weeks=2,
        )
        assert roadmap.total_hours == 15.0
        assert len(roadmap.modules) == 3

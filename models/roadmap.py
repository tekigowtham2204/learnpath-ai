"""Roadmap and learning module data models."""

from pydantic import BaseModel, Field


class LearningModule(BaseModel):
    """A single micro-learning module in the roadmap."""

    order: int = Field(description="Sequence position in the roadmap")
    title: str
    skill_targeted: str
    description: str
    estimated_hours: float = Field(ge=0.5, description="Estimated completion time in hours")
    difficulty: str = Field(description="'beginner' | 'intermediate' | 'advanced'")
    resources: list[str] = Field(default_factory=list, description="Suggested learning resources")


class Roadmap(BaseModel):
    """A personalised micro-learning roadmap."""

    learner_id: str
    target_role: str
    modules: list[LearningModule]
    total_hours: float
    estimated_weeks: int
    confidence_target: float = Field(0.8, description="Target confidence score")


class RoadmapRequest(BaseModel):
    """Request to generate a roadmap."""

    learner_id: str
    max_hours_per_week: float = Field(10.0, description="Learner's available hours per week")
    difficulty_preference: str = Field("adaptive", description="'beginner' | 'intermediate' | 'advanced' | 'adaptive'")

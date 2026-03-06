"""Skill and gap data models."""

from pydantic import BaseModel, Field


class Skill(BaseModel):
    """A single skill with proficiency metadata."""

    name: str
    category: str = Field("", description="Skill category (e.g. 'Programming', 'Data Science')")
    proficiency: float = Field(0.0, ge=0.0, le=1.0, description="Estimated proficiency 0-1")


class SkillGap(BaseModel):
    """A gap between current skill level and target requirement."""

    skill_name: str
    current_level: float = Field(ge=0.0, le=1.0)
    required_level: float = Field(ge=0.0, le=1.0)
    gap_score: float = Field(ge=0.0, le=1.0, description="Normalised gap magnitude")
    priority: str = Field(description="'high' | 'medium' | 'low'")


class GapAnalysisResult(BaseModel):
    """Result of semantic gap analysis."""

    learner_id: str
    target_role: str
    gaps: list[SkillGap]
    total_gaps: int
    avg_gap_score: float

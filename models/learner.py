"""Learner profile data models."""

from pydantic import BaseModel, Field


class LearnerProfile(BaseModel):
    """Represents a learner's profile for skill-gap analysis."""

    name: str = Field(..., description="Learner's full name")
    email: str | None = Field(None, description="Contact email")
    resume_text: str | None = Field(None, description="Raw resume text for skill extraction")
    self_assessment: list[str] = Field(default_factory=list, description="Self-reported skills")
    target_role: str = Field(..., description="Target role for gap analysis (e.g. 'ML Engineer')")


class LearnerProfileResponse(BaseModel):
    """Response model after profile creation."""

    id: str
    name: str
    target_role: str
    extracted_skills: list[str]
    skill_count: int

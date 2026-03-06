"""API route definitions for LearnPath AI."""

from fastapi import APIRouter, HTTPException

from models.learner import LearnerProfile, LearnerProfileResponse
from models.roadmap import Roadmap, RoadmapRequest
from models.skill import GapAnalysisResult
from pipeline.skill_extractor import extract_skills
from pipeline.gap_analyzer import analyse_gaps
from pipeline.roadmap_generator import generate_roadmap

router = APIRouter()

_profiles: dict[str, dict] = {}
_counter = 0


def _next_id() -> str:
    global _counter
    _counter += 1
    return f"learner_{_counter:04d}"


@router.post("/profile", response_model=LearnerProfileResponse)
async def create_profile(profile: LearnerProfile):
    """Create a learner profile and extract skills."""
    profile_text = ""
    if profile.resume_text:
        profile_text += profile.resume_text
    if profile.self_assessment:
        profile_text += "\nSelf-reported skills: " + ", ".join(profile.self_assessment)

    if not profile_text.strip():
        raise HTTPException(status_code=400, detail="Provide resume_text or self_assessment")

    skills = await extract_skills(profile_text)
    learner_id = _next_id()

    _profiles[learner_id] = {
        "profile": profile,
        "skills": skills,
        "target_role": profile.target_role,
    }

    return LearnerProfileResponse(
        id=learner_id,
        name=profile.name,
        target_role=profile.target_role,
        extracted_skills=[s.name for s in skills],
        skill_count=len(skills),
    )


@router.get("/profile/{learner_id}/gaps", response_model=GapAnalysisResult)
async def get_skill_gaps(learner_id: str):
    """Analyse skill gaps for a learner profile."""
    if learner_id not in _profiles:
        raise HTTPException(status_code=404, detail="Learner not found")

    data = _profiles[learner_id]
    result = await analyse_gaps(
        learner_id=learner_id,
        extracted_skills=data["skills"],
        target_role=data["target_role"],
    )

    _profiles[learner_id]["gaps"] = result
    return result


@router.post("/roadmap", response_model=Roadmap)
async def create_roadmap(request: RoadmapRequest):
    """Generate a personalised learning roadmap."""
    if request.learner_id not in _profiles:
        raise HTTPException(status_code=404, detail="Learner not found")

    data = _profiles[request.learner_id]
    if "gaps" not in data:
        raise HTTPException(status_code=400, detail="Run gap analysis first: GET /profile/{id}/gaps")

    roadmap = await generate_roadmap(
        gap_result=data["gaps"],
        max_hours_per_week=request.max_hours_per_week,
        difficulty_preference=request.difficulty_preference,
    )

    return roadmap


@router.get("/health")
async def api_health():
    return {"status": "ok"}

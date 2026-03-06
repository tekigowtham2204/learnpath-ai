"""Stage 2: Semantic Gap Analysis.

Compares extracted learner skills against target role requirements
using embedding similarity to identify precise skill gaps.
"""

import json
from pathlib import Path

from models.skill import Skill, SkillGap, GapAnalysisResult
from pipeline.embeddings import get_embedding, cosine_similarity


def load_role_skills(role: str) -> list[dict]:
    """Load target role skill requirements from data file."""
    data_path = Path("data/role_skills.json")
    if not data_path.exists():
        raise FileNotFoundError(f"Role skills data not found at {data_path}")

    with open(data_path) as f:
        all_roles = json.load(f)

    role_key = role.lower().replace(" ", "_")
    if role_key not in all_roles:
        raise ValueError(f"Role '{role}' not found. Available: {list(all_roles.keys())}")

    return all_roles[role_key]


async def analyse_gaps(
    learner_id: str,
    extracted_skills: list[Skill],
    target_role: str,
) -> GapAnalysisResult:
    """Analyse skill gaps between learner's current skills and target role."""
    role_skills = load_role_skills(target_role)
    learner_skill_names = [s.name.lower() for s in extracted_skills]
    learner_skill_map = {s.name.lower(): s for s in extracted_skills}

    gaps: list[SkillGap] = []

    for req in role_skills:
        req_name = req["name"].lower()
        required_level = req.get("required_level", 0.8)

        # Check for exact or semantic match
        current_level = 0.0
        if req_name in learner_skill_map:
            current_level = learner_skill_map[req_name].proficiency
        else:
            # Semantic matching via embeddings
            req_embedding = get_embedding(req["name"])
            best_sim = 0.0
            for skill in extracted_skills:
                skill_embedding = get_embedding(skill.name)
                sim = cosine_similarity(req_embedding, skill_embedding)
                if sim > best_sim:
                    best_sim = sim
                    if sim > 0.85:
                        current_level = skill.proficiency

        gap_score = max(0.0, required_level - current_level)

        if gap_score > 0.05:
            priority = "high" if gap_score > 0.5 else "medium" if gap_score > 0.25 else "low"
            gaps.append(
                SkillGap(
                    skill_name=req["name"],
                    current_level=current_level,
                    required_level=required_level,
                    gap_score=round(gap_score, 3),
                    priority=priority,
                )
            )

    gaps.sort(key=lambda g: g.gap_score, reverse=True)
    avg_gap = round(sum(g.gap_score for g in gaps) / len(gaps), 3) if gaps else 0.0

    return GapAnalysisResult(
        learner_id=learner_id,
        target_role=target_role,
        gaps=gaps,
        total_gaps=len(gaps),
        avg_gap_score=avg_gap,
    )

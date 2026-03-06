"""Stage 3: LLM Micro-Roadmap Generator.

Generates personalised, sequenced micro-learning roadmaps
based on identified skill gaps.
"""

import json

from openai import OpenAI

from config import settings
from models.roadmap import LearningModule, Roadmap
from models.skill import GapAnalysisResult

client = OpenAI(api_key=settings.OPENAI_API_KEY)

ROADMAP_PROMPT = """You are an expert learning path designer. Based on the following skill gaps,
generate a personalised micro-learning roadmap.

Learner ID: {learner_id}
Target Role: {target_role}
Max Hours Per Week: {max_hours}
Difficulty Preference: {difficulty}

Skill Gaps (sorted by priority):
{gaps_text}

For each learning module, provide:
- order: sequence number
- title: concise module title
- skill_targeted: which skill gap this addresses
- description: 2-3 sentence description of what the learner will learn
- estimated_hours: realistic completion time (0.5 minimum)
- difficulty: beginner | intermediate | advanced
- resources: 2-3 suggested learning resources (courses, docs, tutorials)

Return a JSON object with:
- modules: array of module objects
- total_hours: sum of all estimated_hours
- estimated_weeks: total_hours / max_hours_per_week (rounded up)

Sequence modules so foundational skills come first. Group related skills where possible.
"""


async def generate_roadmap(
    gap_result: GapAnalysisResult,
    max_hours_per_week: float = 10.0,
    difficulty_preference: str = "adaptive",
) -> Roadmap:
    """Generate a personalised micro-learning roadmap from gap analysis."""
    gaps_text = "\n".join(
        f"- {g.skill_name}: gap={g.gap_score}, priority={g.priority}, "
        f"current={g.current_level}, required={g.required_level}"
        for g in gap_result.gaps
    )

    response = client.chat.completions.create(
        model=settings.MODEL_NAME,
        messages=[
            {"role": "system", "content": "You are a learning path designer. Return valid JSON only."},
            {
                "role": "user",
                "content": ROADMAP_PROMPT.format(
                    learner_id=gap_result.learner_id,
                    target_role=gap_result.target_role,
                    max_hours=max_hours_per_week,
                    difficulty=difficulty_preference,
                    gaps_text=gaps_text,
                ),
            },
        ],
        response_format={"type": "json_object"},
        temperature=0.4,
    )

    result = json.loads(response.choices[0].message.content)

    modules = [LearningModule(**m) for m in result["modules"]]
    total_hours = sum(m.estimated_hours for m in modules)
    estimated_weeks = max(1, int(-(-total_hours // max_hours_per_week)))

    return Roadmap(
        learner_id=gap_result.learner_id,
        target_role=gap_result.target_role,
        modules=modules,
        total_hours=round(total_hours, 1),
        estimated_weeks=estimated_weeks,
    )

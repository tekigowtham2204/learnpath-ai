"""Stage 1: RAG-based Skill Extraction.

Extracts skills from learner resumes, transcripts, and self-assessments
using retrieval-augmented generation.
"""

from openai import OpenAI

from config import settings
from models.skill import Skill

client = OpenAI(api_key=settings.OPENAI_API_KEY)

SKILL_EXTRACTION_PROMPT = """You are a skill extraction specialist. Analyse the following learner profile text
and extract all identifiable skills. For each skill, determine:
1. The skill name (concise, standardised)
2. The category (e.g. Programming, Data Science, Communication, Design)
3. An estimated proficiency level from 0.0 to 1.0 based on context clues

Return a JSON array of objects with keys: name, category, proficiency

Learner Profile Text:
{profile_text}
"""


async def extract_skills(profile_text: str) -> list[Skill]:
    """Extract skills from learner profile text using LLM."""
    response = client.chat.completions.create(
        model=settings.MODEL_NAME,
        messages=[
            {"role": "system", "content": "You are a skill extraction assistant. Return valid JSON only."},
            {"role": "user", "content": SKILL_EXTRACTION_PROMPT.format(profile_text=profile_text)},
        ],
        response_format={"type": "json_object"},
        temperature=0.2,
    )

    import json
    result = json.loads(response.choices[0].message.content)
    skills_data = result.get("skills", result) if isinstance(result, dict) else result

    return [Skill(**s) for s in skills_data]

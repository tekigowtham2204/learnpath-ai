# LearnPath AI — Adaptive Skill-Gap Engine

> **EdTech / Learning** · Aug – Dec 2024

## Overview

LearnPath AI is a GenAI-powered adaptive learning platform that identifies individual skill gaps and generates personalised micro-learning roadmaps. A 3-week discovery sprint with **18 learner interviews** revealed that generic course recommendations leave learners overwhelmed and under-prepared.

The system implements a **3-stage GenAI loop**: RAG-based skill extraction → semantic gap analysis → LLM-generated micro-learning roadmap — resulting in **78% higher learner confidence** scores compared to static curricula.

## Problem Statement

| Metric | Before | After (Prototype) |
|--------|--------|-------------------|
| Learner confidence score | Baseline | +78% |
| Roadmap personalisation | Generic | Skill-gap-aware |
| Discovery interviews | — | 18 learners |
| Discovery sprint | — | 3 weeks |

## Architecture

```
Learner Profile / Resume
        │
        ▼
┌──────────────────────┐
│  Stage 1: RAG-based  │  (Extract skills from resumes,
│  Skill Extraction    │   course history, self-assessments)
└──────────────────────┘
        │  extracted_skills
        ▼
┌──────────────────────┐
│  Stage 2: Semantic   │  (Compare extracted skills against
│  Gap Analysis        │   target role skill embeddings)
└──────────────────────┘
        │  skill_gaps[]
        ▼
┌──────────────────────┐
│  Stage 3: LLM        │  (Generate personalised micro-learning
│  Roadmap Generator   │   roadmap with sequenced modules)
└──────────────────────┘
        │  roadmap
        ▼
┌──────────────────────┐
│  Adaptive Dashboard  │  (Progress tracking, re-assessment
│                      │   triggers, difficulty adjustment)
└──────────────────────┘
```

## Key Features

- **RAG Skill Extraction** — Parses resumes, transcripts, and self-assessments using retrieval-augmented generation to build a comprehensive skill profile
- **Semantic Gap Analysis** — Uses embedding similarity to compare current skills against target role requirements, identifying precise gaps
- **LLM Micro-Roadmap** — Generates sequenced, bite-sized learning modules tailored to each learner's gap profile
- **Adaptive Difficulty** — Re-assesses progress periodically and adjusts roadmap difficulty in real-time
- **Confidence Tracking** — Measures learner confidence before and after each module to validate learning outcomes

## Setup

```bash
git clone https://github.com/tekigowtham2204/LearnPath-AI.git
cd LearnPath-AI
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env      # Add your OPENAI_API_KEY
uvicorn main:app --reload
```

API docs available at `http://localhost:8000/docs`

## Project Structure

```
learnpath-ai/
├── main.py                       # FastAPI application entrypoint
├── config.py                     # Environment & model configuration
├── requirements.txt
├── .env.example
├── pipeline/
│   ├── skill_extractor.py        # RAG-based skill extraction (Stage 1)
│   ├── gap_analyzer.py           # Semantic gap analysis (Stage 2)
│   ├── roadmap_generator.py      # LLM micro-roadmap generator (Stage 3)
│   └── embeddings.py             # Embedding utilities for similarity
├── models/
│   ├── learner.py                # Learner profile data models
│   ├── skill.py                  # Skill & gap data models
│   └── roadmap.py                # Roadmap & module data models
├── data/
│   └── role_skills.json          # Target role skill definitions
├── api/
│   └── routes.py                 # API route definitions
└── tests/
    ├── test_extractor.py         # Skill extraction tests
    ├── test_gap_analyzer.py      # Gap analysis tests
    └── test_roadmap.py           # Roadmap generation tests
```

## Tech Stack

| Layer | Technology |
|-------|------------|
| LLM | GPT-4 / Gemini Pro |
| Embeddings | OpenAI text-embedding-3-small |
| Vector store | ChromaDB |
| Backend | FastAPI (Python) |
| Orchestration | LangChain |
| Data models | Pydantic |
| Testing | pytest |

## Impact

- **78% higher confidence** scores vs. static curricula
- Personalised roadmaps generated in < 5 seconds
- Pitched to **LPU Innovation Cell** for university-wide adoption
- 18 learner interviews shaped product-market fit

## Author

**Gowtham Bhaskar Teki** — GenAI Product Manager  
- LinkedIn: [linkedin.com/in/gowthambhaskar](https://linkedin.com/in/gowthambhaskar)  
- GitHub: [github.com/tekigowtham2204](https://github.com/tekigowtham2204)

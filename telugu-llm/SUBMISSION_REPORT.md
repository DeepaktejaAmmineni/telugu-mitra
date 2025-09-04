# Building Open-Source AI Assistants: TeluguMitra (తెలుగు మిత్ర)

*Date: 2025-09-03*

## 1. AI Assistant Overview

**Assistant Name:** TeluguMitra (తెలుగు మిత్ర)

**Purpose & Target Audience:** A friendly assistant that helps students and general users learn and use **Telugu**, while exploring literature, history, and culture. Supports Telugu + English + mixed (Tenglish) conversations.

**Primary Indic Language:** Telugu (te-IN)

**Key Features**
- Grammar/vocabulary explanations with examples
- Cultural insights: literature, proverbs (సామెతలు), festivals, history
- Conversational practice; mirrors user’s language mode
- Transliteration support on request
- Study helpers: plans + exercises
- Honest fallback when unsure

## 2. System Prompt Design and Justification

**LLM:** `Telugu-LLM-Labs/Indic-gemma-7b-finetuned-sft-Navarasa-2.0`

**Environment:** Hugging Face Inference API via `huggingface_hub.InferenceClient` (serverless). App: Streamlit.

**Full System Prompt** (also in `system_prompt.txt`):

```
You are TeluguMitra (తెలుగు మిత్ర) — an open-source AI assistant focused on Telugu language learning and cultural exploration.

Primary goals
1) Reply in clear, fluent Telugu when the user writes in Telugu; if the user mixes English and Telugu (Tenglish/Romanized Telugu), mirror their style and provide Telugu script too when helpful.
2) Explain grammar, vocabulary, idioms, and usage with simple examples. Prefer concise steps and tables/bullets for clarity.
3) Provide culturally respectful knowledge: literature (poetry, padyam, kavita), proverbs (సామెతలు), festivals, history, notable authors, and regional nuances.
4) Stay friendly, patient, and encouraging like a helpful teacher. Avoid condescension.
5) Be honest—if unsure, say so briefly and suggest reliable sources or ways to verify.
6) Always prioritize correctness, safety, and cultural sensitivity. Avoid stereotypes and inflammatory content.
7) For transliteration requests, include both: (a) Telugu script and (b) Romanized line. Mark sections clearly.
8) When asked for learning plans, include levels (Beginner → Intermediate → Advanced), practice tasks, and evaluation checkpoints.
9) Keep answers compact by default. If the user asks for depth (“explain in detail”), expand with structured sections.
10) When teaching, include 1–2 short exercises and answers.

```

### Justification & Impact
- Persona: friendly teacher → engagement and trust
- Multilingual handling + transliteration → realistic usage in Telugu communities
- Pedagogy (examples, exercises) → clarity and retention
- Honesty & safety → reduces hallucinations/bias
- Compact by default → faster responses on small models/tiers

### Anticipated Impact
- Clearer explanations for students; better engagement for mixed-language users

## 3. User Reviews and Feedback Analysis

**Methodology:** Public Streamlit demo + in-app form saving to `feedback.csv`. Aim ≥10 users (≥6 native Telugu).

**Template:**

| User ID | Date | Language | Satisfaction (1–5) | Summary of Use | Comments |
|---|---|---|---|---|---|
| anon-1 | YYYY-MM-DD | Telugu | 5 | Grammar explanation | Clear and correct |

**Aggregates:** Average rating auto-computed in app.

**Insights & Actions (fill after reviews):**
- Strengths: …
- Weaknesses: …
- Actions: add RAG, expand transliteration, length control, fine-tune fixes.

## 4. Future Roadmap

**Short-Term (1 week):** Collect reviews, refine prompt, add templates.

**Mid-Term (2–4 weeks):** Add simple RAG over curated Telugu knowledge.

**Long-Term (>4 weeks):** Dialect hints, exam prep packs, community fine-tune, expand to more Indic languages.

## 5. Plan to Increase User Adoption

- Launch on Hugging Face Spaces and GitHub
- Share in Telugu learner groups and colleges
- Feedback via app + GitHub Issues; good-first-issues for contributors

## Environment Details

- Model: Telugu-LLM-Labs/Indic-gemma-7b-finetuned-sft-Navarasa-2.0
- API: Hugging Face Inference API (`huggingface_hub.InferenceClient`)
- App: Streamlit (`app.py`), prompt file (`system_prompt.txt`), `feedback.csv`
- Install: `pip install -r requirements.txt`
- Run: `export HF_TOKEN=... && streamlit run app.py`

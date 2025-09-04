# TeluguMitra (తెలుగు మిత్ర)

Open-source AI assistant focused on Telugu language learning and culture.

## Quickstart

```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate # macOS/Linux
pip install -r requirements.txt
set HF_TOKEN=hf_xxx       # Windows (cmd)
export HF_TOKEN=hf_xxx    # macOS/Linux
streamlit run app.py
```

## Model

- Hugging Face: `Telugu-LLM-Labs/Indic-gemma-7b-finetuned-sft-Navarasa-2.0`
- Open-source, finetuned on Indic languages (incl. Telugu).

## Prompting

System prompt stored in `system_prompt.txt`. The app wraps your message into an Instruction/Input/Response template.

## Feedback

Saved to `feedback.csv`, average rating auto-shown in the UI.


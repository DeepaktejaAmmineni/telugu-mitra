import os
import streamlit as st
import pandas as pd
from transformers import pipeline

MODEL_ID = "Telugu-LLM-Labs/Indic-gemma-7b-finetuned-sft-Navarasa-2.0"
SYSTEM_PROMPT_PATH = "system_prompt.txt"


st.set_page_config(page_title="TeluguMitra (తెలుగు మిత్ర)", page_icon="🪔", layout="centered")
st.title("🪔 TeluguMitra (తెలుగు మిత్ర)")
st.caption("Open-source AI assistant for Telugu learning + culture.")

with st.expander("ℹ️ Setup help", expanded=False):
    st.markdown(
        f"""
**Requires** a Hugging Face token with access to public models.  
Model: `{MODEL_ID}`
"""
    )

# 🔹 Load system prompt
with open(SYSTEM_PROMPT_PATH, "r", encoding="utf-8") as f:
    SYSTEM_PROMPT = f.read().strip()


# 🔹 Load model safely with cache
@st.cache_resource
def load_model():
    try:
        return pipeline(
            "text-generation",
            model=MODEL_ID,
            token=HF_TOKEN,
            device=-1  # force CPU (avoids accelerate requirement)
        )
    except Exception as e:
        st.error(f"❌ Could not load model: {e}")
        return None


generator = load_model()

if "history" not in st.session_state:
    st.session_state.history = []


def format_prompt(system_prompt, turns, user_input):
    history_text = ""
    for t in turns[-4:]:
        role = "User" if t["role"] == "user" else "Assistant"
        history_text += f"{role}: {t['content']}\n"
    instruction = f"{system_prompt}\n\nGiven the prior conversation, respond appropriately in Telugu where applicable.\n\n{history_text}User: {user_input}"
    template = f"""### Instruction:\n{instruction}\n\n### Input:\n(none)\n\n## Response:"""
    return template


with st.form("chat_form", clear_on_submit=True):
    user_text = st.text_area("Write your message (Telugu / English / Mix):", height=140)
    col1, col2 = st.columns(2)
    with col1:
        submit = st.form_submit_button("Send")
    with col2:
        reset = st.form_submit_button("Reset Conversation")
        if reset:
            st.session_state.history = []
            st.success("Conversation cleared.")

if submit and user_text.strip():
    st.session_state.history.append({"role": "user", "content": user_text.strip()})
    prompt = format_prompt(SYSTEM_PROMPT, st.session_state.history, user_text.strip())
    with st.spinner("Thinking..."):
        try:
            if generator is not None:
                outputs = generator(
                    prompt,
                    max_new_tokens=256,
                    temperature=0.6,
                    top_p=0.9,
                    repetition_penalty=1.1,
                )
                text = outputs[0]["generated_text"]
            else:
                text = "⚠️ Model not loaded."
        except Exception as e:
            import traceback
            err = traceback.format_exc()
            text = f"❌ Error from model:\n{str(e)}\n\nDetails:\n{err}"
            print("❌ Model Error:", str(e))
            print(err)

    st.session_state.history.append({"role": "assistant", "content": text})

for turn in st.session_state.history:
    if turn["role"] == "user":
        st.chat_message("user").write(turn["content"])
    else:
        st.chat_message("assistant").write(turn["content"])

st.divider()
st.subheader("Give Feedback")
uid = st.text_input("Your name or ID (optional)", value="")
rating = st.slider("Overall satisfaction", 1, 5, 5)
comments = st.text_area("Comments (accuracy, clarity, usefulness, tone, speed, errors, etc.)", height=120)
lang_used = st.selectbox("Language used", ["Telugu", "English", "Mixed"])

if st.button("Submit Feedback"):
    import pandas as _pd
    import datetime as _dt

    row = {
        "user_id": uid or "anon",
        "date": _dt.datetime.now().strftime("%Y-%m-%d"),
        "language": lang_used,
        "rating": rating,
        "comments": comments.strip(),
    }
    fb_path = "feedback.csv"
    if os.path.exists(fb_path):
        df = _pd.read_csv(fb_path)
        df = _pd.concat([df, _pd.DataFrame([row])], ignore_index=True)
    else:
        df = _pd.DataFrame([row])
    df.to_csv(fb_path, index=False, encoding="utf-8")
    st.success("Thanks! Feedback saved to feedback.csv")

if os.path.exists("feedback.csv"):
    df2 = pd.read_csv("feedback.csv")
    if len(df2):
        st.metric("Average rating", f"{df2['rating'].mean():.2f}/5")
    st.dataframe(df2.tail(10))

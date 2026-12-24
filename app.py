import negutil  
import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Multilingual Sentiment Analysis")


@st.cache_resource
def load_model():
    return joblib.load("multilingual_sentiment_model.joblib")


m = load_model()

st.title("Multilingual Sentiment Analysis")
st.caption("English / Roman Urdu / Sindhi")

text = st.text_area("ENTER TEXT", height=120)

if st.button("Analyse") and text.strip():
    probs = m.predict_proba([text])[0]
    result = pd.Series(probs, index=m.classes_)
    st.subheader(f"Prediction: {result.idxmax()} ({result.max():.1%})")
    st.bar_chart(result)

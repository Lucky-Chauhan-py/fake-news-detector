import sys
import os

# Make backend folder visible
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from backend.predictor import predict_news
from backend.summarizer import generate_summary

# Page config
st.set_page_config(page_title="Fake News Detector", page_icon="📰")

# Title
st.title("📰 Fake News Detector for Students")
st.write("Paste a news article below to check if it is real or fake.")

# Text input
news_text = st.text_area(
    "Enter news text:",
    height=250,
    placeholder="Paste the news article text here..."
)

# Analyze button
if st.button("Analyze News"):
    if not news_text.strip():
        st.warning("Please enter some news text first.")
    else:
        # Prediction
        label, confidence = predict_news(news_text)

        if label == "FAKE":
            st.error(f"Prediction: {label} ({confidence:.2f}% confidence)")
        else:
            st.success(f"Prediction: {label} ({confidence:.2f}% confidence)")

        # Summary
        st.subheader("Summary")
        summary = generate_summary(news_text)
        st.write(summary)

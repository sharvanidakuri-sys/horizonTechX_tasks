import streamlit as st
import pandas as pd
from textblob import TextBlob
import plotly.express as px

# Page Config
st.set_page_config(
    page_title="AI Sentiment Analysis",
    page_icon="😊",
    layout="wide"
)

# Session State
if "history" not in st.session_state:
    st.session_state.history = []

if "sample_text" not in st.session_state:
    st.session_state.sample_text = ""

# Title
st.title("😊 AI-Powered Sentiment Analysis System")

st.write(
    "Analyze text and determine whether the sentiment is Positive, Negative, or Neutral."
)

st.markdown("---")

# Sample Reviews
st.subheader("📝 Sample Reviews")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("😊 Positive Example"):
        st.session_state.sample_text = (
            "I love this product. It is amazing and very useful."
        )

with col2:
    if st.button("😐 Neutral Example"):
        st.session_state.sample_text = (
            "The product arrived yesterday and works as expected."
        )

with col3:
    if st.button("😞 Negative Example"):
        st.session_state.sample_text = (
            "This is the worst service I have ever used."
        )

st.markdown("---")

# Input Text
text = st.text_area(
    "Enter Text",
    value=st.session_state.sample_text,
    height=150,
    placeholder="Type a review, comment, feedback, or sentence..."
)

# Word & Character Count
col1, col2 = st.columns(2)

with col1:
    st.info(f"Words: {len(text.split())}")

with col2:
    st.info(f"Characters: {len(text)}")

# Analyze Button
if st.button("🔍 Analyze Sentiment"):

    if text.strip() == "":
        st.warning("Please enter some text.")

    else:

        blob = TextBlob(text)
        polarity = blob.sentiment.polarity

        if polarity > 0.2:
            sentiment = "Positive 😊"
            color = "green"
            progress = int(abs(polarity) * 100)

        elif polarity < -0.2:
            sentiment = "Negative 😞"
            color = "red"
            progress = int(abs(polarity) * 100)

        else:
            sentiment = "Mixed/Neutral 😐"
            color = "orange"
            progress = 50

        st.success("Analysis Complete!")

        st.markdown("## Result")

        st.markdown(
            f"<h2 style='color:{color};'>{sentiment}</h2>",
            unsafe_allow_html=True
        )

        st.metric(
            label="Sentiment Score",
            value=round(polarity, 2)
        )

        st.subheader("📈 Confidence Level")
        st.progress(min(progress, 100))
        st.write(f"{progress}% Confidence")

        # Save History
        st.session_state.history.append({
            "Text": text,
            "Sentiment": sentiment,
            "Score": round(polarity, 2)
        })

        # Download Result
        st.download_button(
            "📥 Download Result",
            data=f"Text:\n{text}\n\nSentiment: {sentiment}\nScore: {round(polarity,2)}",
            file_name="sentiment_result.txt"
        )

st.markdown("---")

# Statistics
st.subheader("📊 Sentiment Statistics")

positive = sum(
    1 for item in st.session_state.history
    if "Positive" in item["Sentiment"]
)

negative = sum(
    1 for item in st.session_state.history
    if "Negative" in item["Sentiment"]
)

neutral = sum(
    1 for item in st.session_state.history
    if "Neutral" in item["Sentiment"]
)

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Positive", positive)

with col2:
    st.metric("Negative", negative)

with col3:
    st.metric("Neutral", neutral)

# Pie Chart
if len(st.session_state.history) > 0:

    st.subheader("🥧 Sentiment Distribution")

    chart_data = pd.DataFrame({
        "Sentiment": ["Positive", "Negative", "Neutral"],
        "Count": [positive, negative, neutral]
    })

    fig = px.pie(
        chart_data,
        names="Sentiment",
        values="Count",
        title="Sentiment Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

# Analysis History
st.subheader("📜 Analysis History")

if len(st.session_state.history) > 0:

    df = pd.DataFrame(st.session_state.history)

    st.dataframe(
        df,
        use_container_width=True
    )

    # Download History
    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "📥 Download History",
        csv,
        "sentiment_history.csv",
        "text/csv"
    )

    if st.button("🗑 Clear History"):
        st.session_state.history = []
        st.rerun()

else:
    st.info("No history available.")

st.markdown("---")

# Features
st.subheader("✅ Features")

st.markdown("""
- Positive / Negative / Neutral Classification
- Sentiment Score
- Word Count
- Character Count
- Confidence Progress Bar
- Sample Review Generator
- Pie Chart Visualization
- Analysis History
- Download Result
- Download History
- Clear History
""")

st.markdown("---")

st.caption("Built using Python • Streamlit • TextBlob • Plotly")
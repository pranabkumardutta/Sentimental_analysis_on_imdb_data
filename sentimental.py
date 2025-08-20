import streamlit as st
import random

# ------------------------------
# Streamlit App
# ------------------------------
st.set_page_config(page_title="Sentimental Analysis on IMDB", layout="wide")

# Title
st.title("🎬 Sentimental Analysis on IMDB")
st.markdown(
    """
    Welcome to the **IMDB Sentiment Analyzer** 🎉  
    Type your movie review below and check whether it's **Positive 😀** or **Negative 😞**.
    """
)

# User input
user_input = st.text_area("✍️ Enter your movie review here:", height=150)

# Dummy prediction logic (you can replace this with ML model later)
def simple_sentiment(text):
    positive_words = ["good", "great", "excellent", "amazing", "wonderful", "best", "fantastic", "loved"]
    negative_words = ["bad", "worst", "awful", "boring", "poor", "hate", "terrible", "waste"]
    
    text = text.lower()
    pos_count = sum(word in text for word in positive_words)
    neg_count = sum(word in text for word in negative_words)

    if pos_count > neg_count:
        return "Positive 😀", random.uniform(0.7, 1.0)
    elif neg_count > pos_count:
        return "Negative 😞", random.uniform(0.7, 1.0)
    else:
        return "Neutral 😐", random.uniform(0.4, 0.6)

# Predict button
if st.button("🔮 Analyze Sentiment"):
    if user_input.strip() == "":
        st.error("⚠️ Please enter a review before analysis!")
    else:
        sentiment, score = simple_sentiment(user_input)
        st.success(f"**Prediction:** {sentiment}")
        st.metric(label="Confidence Score", value=f"{score:.2f}")

# Sidebar - About
st.sidebar.title("ℹ️ About")
st.sidebar.info(
    """
    This is a **demo IMDB Sentiment Analysis App** built with **Streamlit**.  
    - Input: Movie review text  
    - Output: Sentiment classification (Positive / Negative / Neutral)  
    - Current version uses **simple rule-based logic** for demo purposes.  
    - You can easily integrate a trained ML/DL model later.
    """
)

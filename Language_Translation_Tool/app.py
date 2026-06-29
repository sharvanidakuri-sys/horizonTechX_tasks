import streamlit as st
from deep_translator import GoogleTranslator
import pandas as pd

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="AI Language Translation Tool",
    page_icon="🌍",
    layout="wide"
)

# ----------------------------
# LANGUAGES
# ----------------------------
languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "Kannada": "kn",
    "Malayalam": "ml",
    "Bengali": "bn",
    "Marathi": "mr",
    "Gujarati": "gu",
    "Punjabi": "pa",
    "Urdu": "ur",
    "French": "fr",
    "Spanish": "es",
    "German": "de",
    "Italian": "it",
    "Portuguese": "pt",
    "Russian": "ru",
    "Chinese": "zh-CN",
    "Japanese": "ja",
    "Korean": "ko",
    "Arabic": "ar",
    "Turkish": "tr",
    "Dutch": "nl"
}

# ----------------------------
# SESSION STATE
# ----------------------------
if "history" not in st.session_state:
    st.session_state.history = []

# ----------------------------
# HEADER
# ----------------------------
st.title("🌍 AI-Powered Multilingual Language Translation System")

st.markdown(
    "Translate text instantly between multiple languages using AI-powered translation."
)

# ----------------------------
# FEATURES
# ----------------------------
st.subheader("Features")

st.markdown("""
✅ 20+ Languages  
✅ Fast Translation  
✅ Word Count  
✅ Character Count  
✅ Language Swap  
✅ Translation History  
✅ Download Translation  
✅ Clear History  
✅ Translation Statistics  
""")

st.markdown("---")

# ----------------------------
# INPUT TEXT
# ----------------------------
text = st.text_area(
    "Enter Text",
    height=150
)

# ----------------------------
# WORD / CHARACTER COUNT
# ----------------------------
col1, col2 = st.columns(2)

with col1:
    st.info(f"Words: {len(text.split())}")

with col2:
    st.info(f"Characters: {len(text)}")

# ----------------------------
# LANGUAGE SELECTION
# ----------------------------
col1, col2 = st.columns(2)

with col1:
    source_lang = st.selectbox(
        "Source Language",
        list(languages.keys()),
        index=0
    )

with col2:
    target_lang = st.selectbox(
        "Target Language",
        list(languages.keys()),
        index=2
    )

# ----------------------------
# SWAP BUTTON
# ----------------------------
if st.button("🔄 Swap Languages"):
    source_lang, target_lang = target_lang, source_lang

# ----------------------------
# TRANSLATE BUTTON
# ----------------------------
translated_text = ""

if st.button("🚀 Translate"):

    if text.strip() == "":
        st.warning("Please enter text.")
    else:
        try:
            translated_text = GoogleTranslator(
                source=languages[source_lang],
                target=languages[target_lang]
            ).translate(text)

            st.success("Translation Successful")

            st.subheader("✅ Translated Text")

            st.markdown(
                f"""
                <div style="
                background-color:#E8F8F5;
                padding:15px;
                border-radius:10px;
                font-size:22px;">
                {translated_text}
                </div>
                """,
                unsafe_allow_html=True
            )

            # Save history
            st.session_state.history.append({
                "Input": text,
                "From": source_lang,
                "To": target_lang,
                "Output": translated_text
            })

            # Download Button
            st.download_button(
                label="📥 Download Translation",
                data=translated_text,
                file_name="translation.txt",
                mime="text/plain"
            )

        except Exception as e:
            st.error(f"Error: {e}")

# ----------------------------
# STATISTICS
# ----------------------------
if len(st.session_state.history) > 0:

    st.markdown("---")
    st.subheader("📊 Translation Statistics")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Total Translations",
            len(st.session_state.history)
        )

    with col2:
        st.metric(
            "Languages Supported",
            len(languages)
        )

# ----------------------------
# HISTORY
# ----------------------------
if len(st.session_state.history) > 0:

    st.markdown("---")
    st.subheader("📜 Translation History")

    history_df = pd.DataFrame(
        st.session_state.history
    )

    st.dataframe(
        history_df,
        use_container_width=True
    )

    if st.button("🗑 Clear History"):
        st.session_state.history = []
        st.rerun()

# ----------------------------
# FOOTER
# ----------------------------
st.markdown("---")

st.caption(
    "Built using Python • Streamlit • Deep Translator"
)
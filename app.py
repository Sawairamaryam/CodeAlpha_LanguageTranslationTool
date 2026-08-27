import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import io

# 1. Page Configuration
st.set_page_config(
    page_title="AI Language Translation Tool",
    page_icon="🌐",
    layout="centered"
)

st.title("🌐 Language Translation Tool")
st.markdown("Translate text between multiple languages and listen to the audio preview.")

# 2. Supported Languages Dictionary
LANGUAGES = {
    'English': 'en',
    'Spanish': 'es',
    'French': 'fr',
    'German': 'de',
    'Chinese (Simplified)': 'zh-CN',
    'Arabic': 'ar',
    'Urdu': 'ur',
    'Hindi': 'hi',
    'Japanese': 'ja',
    'Russian': 'ru'
}

# 3. User Interface Layout
col1, col2 = st.columns(2)

with col1:
    src_lang = st.selectbox("Source Language", ["Auto Detect"] + list(LANGUAGES.keys()))

with col2:
    target_lang = st.selectbox("Target Language", list(LANGUAGES.keys()), index=0)

input_text = st.text_area("Enter text to translate:", height=140, placeholder="Type your text here...")

# 4. Translation and Audio Processing
if st.button("Translate Text", type="primary"):
    if not input_text.strip():
        st.warning("Please enter some text to translate.")
    else:
        try:
            target_code = LANGUAGES[target_lang]
            src_code = 'auto' if src_lang == "Auto Detect" else LANGUAGES[src_lang]

            # Perform translation
            translated = GoogleTranslator(source=src_code, target=target_code).translate(input_text)

            st.subheader("Translated Output")
            st.success(translated)

            # Copy feature
            st.caption("Click to copy translation:")
            st.code(translated, language=None)

            # Audio Text-to-Speech Preview
            try:
                tts = gTTS(text=translated, lang=target_code, slow=False)
                fp = io.BytesIO()
                tts.write_to_fp(fp)
                fp.seek(0)
                st.audio(fp, format='audio/mp3')
            except Exception:
                st.info("Audio output is not available for this target language.")

        except Exception as e:
            st.error(f"Translation Error: {str(e)}")
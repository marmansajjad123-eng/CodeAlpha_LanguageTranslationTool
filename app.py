
import streamlit as st
from translator import translate_text
from gtts import gTTS
import io

st.set_page_config(
    page_title="Language Translation Tool",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 Language Translation Tool")
st.write("Translate text from one language to another.")

languages = {
    "English": "en",
    "Urdu": "ur",
    "Arabic": "ar",
    "French": "fr",
    "Hindi": "hi"
}

col1, col2 = st.columns(2)

with col1:
    source_language = st.selectbox(
        "Source Language",
        list(languages.keys())
    )

with col2:
    target_language = st.selectbox(
        "Target Language",
        list(languages.keys()),
        index=1
    )

input_text = st.text_area(
    "Enter Your Text",
    placeholder="Write something to translate..."
)

if st.button("Translate", use_container_width=True):

    if not input_text.strip():
        st.warning("Please enter some text first.")

    elif source_language == target_language:
        st.warning("Please select two different languages.")

    else:
        try:
            with st.spinner("Translating..."):

                result = translate_text(
                    input_text,
                    languages[source_language],
                    languages[target_language]
                )

            st.subheader("Translated Text")
            st.code(result)
                        # Text to Speech
            language_codes = {
                "English": "en",
                "Urdu": "ur",
                "Arabic": "ar",
                "French": "fr",
                "Hindi": "hi"
            }

            try:
                tts = gTTS(
                    text=result,
                    lang=language_codes[target_language]
                )

                audio_file = io.BytesIO()
                tts.write_to_fp(audio_file)

                st.audio(audio_file.getvalue(), format="audio/mp3")

            except Exception as e:
                st.warning(f"Audio unavailable: {e}")

        except Exception as e:
            st.error(f"Translation failed: {e}")

import asyncio
import streamlit as st

from services.runner import SimplifiAIRunner


st.set_page_config(
    page_title="SimplifiAI",
    page_icon="🧠",
    layout="wide",
)

st.title("🧠 SimplifiAI")
st.subheader("Adaptive Research Concierge for Accessible Learning")


runner = SimplifiAIRunner()


query = st.text_input("🔍 Enter your research topic")

col1, col2, col3 = st.columns(3)

with col1:
    reading_level = st.selectbox(
        "📖 Reading Profile",
        ["dyslexic", "student", "child", "professional"],
    )

with col2:
    language = st.selectbox(
        "🌍 Language",
        ["English"],
    )

with col3:
    audio_enabled = st.checkbox("🔊 Generate Audio", value=True)


if st.button("🚀 Generate Summary"):

    if not query:
        st.warning("Please enter a topic.")
        st.stop()

    # Save preferences into memory
    from tools.memory import memory

    memory.save_preferences(
        reading_level=reading_level,
        language=language,
        audio_enabled=audio_enabled,
    )

    # Run pipeline
    with st.spinner("Running AI agents..."):

        result = asyncio.run(runner.run(query))

    st.markdown("## 📖 Summary")
    st.write(result.summary)

    st.markdown("## 🔍 Search Findings")
    st.write(result.search)

    st.markdown("## 🧪 Verification")
    st.write(result.verification)

    st.markdown("## 🧠 Analysis")
    st.write(result.analysis)


    if result.audio_path and audio_enabled:

        st.markdown("## 🔊 Audio")

        audio_file = open(result.audio_path, "rb")

        st.audio(audio_file.read(), format="audio/wav")
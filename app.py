import os
import streamlit as st
from google import genai
from google.genai import types

# ==========================================================
# SAKURA SUSHI - Japanese restaurant ordering website + Gemini chatbot
# ==========================================================

st.set_page_config(
    page_title="Sakura Sushi",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="collapsed"
)

GEMINI_MODEL = "gemini-3.5-flash-lite"

# -------------------- GEMINI CONFIGURATION --------------------

def get_gemini_api_key():
    """Read the API key from Streamlit secrets or environment variables."""
    try:
        key = st.secrets.get("GEMINI_API_KEY", "")
        if key:
            return key
        # Also supports [gemini] api_key = "..."
        key = st.secrets.get("gemini", {}).get("api_key", "")
        if key:
            return key
    except Exception:
        pass

    return os.getenv("GEMINI_API_KEY", "")


def get_gemini_client():
    api_key = get_gemini_api_key()
    if not api_key:
        return None
    return genai.Client(api_key=api_key)


# -------------------- DESIGN --------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

:root {
    --background: #FAF9F6;
    --dark: #292725;
    --muted: #817A75;
    --red: #A52A35;
    --red-dark: #81212A;
    --border: #EEE8E3;
}

.stApp {
    background: var(--background);
    color: var(--dark);
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1400px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: var(--dark) !important;
}

.brand {
    font-family: 'Playfair Display', serif;
    font-size: 35px;
    font-weight: 700;
    letter-spacing: 2px;
}

.brand span { color: var(--red); }

.subtitle {
    color: var(--muted);
    font-size: 12px;
    letter-spacing: 2px;
    margin-top: -12px;
}

.hero {
    background:
        linear-gradient(90deg, rgba(255,255,255,.95), rgba(255,255,255,.55)),
        url("https://images.unsplash.com/photo-1490750967868-88aa4486c946?w=1600")
        center/cover;

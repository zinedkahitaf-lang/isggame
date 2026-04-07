import streamlit as st
import os

st.set_page_config(
    page_title="İSG Kahramanı — İş Güvenliği Oyunu",
    page_icon="👷‍♀️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Hide Streamlit default elements for full-screen game experience
st.markdown("""
<style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .block-container {
        padding: 0 !important;
        max-width: 100% !important;
    }
    .stApp {
        background: #0a0a0a;
    }
    iframe {
        border: none !important;
    }
</style>
""", unsafe_allow_html=True)

# Load the game HTML
game_path = os.path.join(os.path.dirname(__file__), "game.html")
with open(game_path, "r", encoding="utf-8") as f:
    game_html = f.read()

# Embed the game
st.components.v1.html(game_html, height=750, scrolling=False)

"""Present the standalone keynote from this repository on Streamlit Cloud."""

from pathlib import Path

import streamlit as st

TITLE = "The Long Journey from Subgraphs to Autonomous Agents"
DECK = Path(__file__).resolve().with_name("index.html")

st.set_page_config(page_title=TITLE, layout="wide", initial_sidebar_state="collapsed")

# Reserve the viewport for the deck. Its own viewer handles resizing and zoom.
st.html("""
<style>
    [data-testid="stHeader"] { display: none; }
    [data-testid="stMainBlockContainer"] {
        padding: 0;
        max-width: none;
    }
    [data-testid="stMain"] [data-testid="stElementContainer"]:has(iframe[data-testid="stIFrame"]),
    [data-testid="stMain"] iframe[data-testid="stIFrame"] {
        display: block;
        width: 100%;
        height: 100vh;
        height: 100dvh;
        border: 0;
    }
</style>
""")


def keynote():
    st.iframe(DECK, height=720, tab_index=0, alt=TITLE)


page = st.navigation(
    [
        st.Page(keynote, title=TITLE, default=True),
        st.Page("subtitle.py", title="한국어 자막", url_path="subtitle"),
    ],
    position="hidden",
)
page.run()

"""Play the public slides with timed Korean captions at /subtitle."""
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent
TITLE = "서브그래프에서 자율 에이전트까지 · 한국어 자막"
st.set_page_config(page_title=TITLE)

# Keep a single copy of the artwork. Use one clock instead of running the
# manual navigation and the timed player on the same keyboard events.
deck = (ROOT / "index.html").read_text(encoding="utf-8")
slides, sep, viewer = deck.rpartition("<script>")
if not sep or "window.SEQUENCE=" not in viewer or not slides.rstrip().endswith("</main>"):
    raise ValueError("Expected the public deck followed by its navigation script.")
captions = (ROOT / "captions.ko.json").read_text(encoding="utf-8").replace("<", r"\u003c")
player = (ROOT / "subtitle.html").read_text(encoding="utf-8")
html = slides + player.replace("{{CAPTIONS}}", captions)
st.iframe(html, height=720, tab_index=0, alt=TITLE)

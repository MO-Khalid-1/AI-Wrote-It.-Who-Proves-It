from pathlib import Path

import streamlit as st

st.set_page_config(page_title="AI Wrote It. Who Proves It?", page_icon="✅", layout="wide")
# Remove Streamlit's own header and margins so the demo fills the window, as on desktop.
st.html("""<style>
header, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] {display:none !important}
.block-container, [data-testid="stMainBlockContainer"] {padding:0 !important; max-width:100% !important}
[data-testid="stVerticalBlock"] {gap:0 !important}
iframe {width:100% !important; height:100vh !important; height:100dvh !important; border:0; display:block}
</style>""")
st.iframe(Path(__file__).with_name("demo.html"), height=900)

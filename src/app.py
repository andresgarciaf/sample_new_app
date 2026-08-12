"""Sample governed app - a minimal Streamlit app that only reaches production
after the governance gate approves its project. It just shows the governance
metadata it was deployed with, to prove the gated deploy worked."""
import os

import streamlit as st

st.set_page_config(page_title="Sample New App", page_icon="OK")

st.title("Sample New App")
st.caption("Deployed through the governance gate.")

st.write(
    "This app only ships to production after its project passed the governance "
    "gate (registered, approved, production stage, matching tags)."
)

st.subheader("Governance metadata")
st.json(
    {
        "project_id": os.getenv("PROJECT_ID", "(not set)"),
        "data_classification": os.getenv("DATA_CLASSIFICATION", "(not set)"),
        "cost_center": os.getenv("COST_CENTER", "(not set)"),
    }
)

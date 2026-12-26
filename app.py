"""Breakup risk demo. Run the notebook first, then: python -m streamlit run app.py"""
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Breakup risk demo", page_icon="💗")
st.title("Relationship breakup risk")
st.warning("For learning only. Don't make relationship decisions with this.")

model_file = Path(__file__).with_name("model.joblib")
if not model_file.exists():
    st.error("model.joblib not found. Run Relationship_Prediction.ipynb first.")
    st.stop()


@st.cache_resource
def load_model(modified):
    return joblib.load(model_file)


saved = load_model(model_file.stat().st_mtime)
features = saved["features"]
yes_no = {"No": 0, "Yes": 1}

inputs = {
    "Relationship quality": lambda: st.slider("Relationship quality (5 = best)", 1, 5, 4),
    "Years together": lambda: st.slider("Years together", 0.0, 40.0, 2.0, 0.5),
    "Living together": lambda: yes_no[st.radio("Living together?", yes_no, horizontal=True)],
    "Age difference": lambda: st.slider("Age difference (years)", 0, 40, 3),
    "Met online": lambda: yes_no[st.radio("Met online?", yes_no, horizontal=True)],
    "Met through friends": lambda: yes_no[st.radio("Met through friends?", yes_no, horizontal=True)],
}
couple = pd.DataFrame([{name: inputs[name]() for name in features}])

risk = saved["model"].predict_proba(couple)[0, 1]
average = saved["average_risk"]
st.metric("Estimated risk by the next yearly follow-up", f"{risk:.0%}",
          f"{(risk - average) * 100:+.0f} points vs. average couple", delta_color="inverse")
st.progress(float(risk))

# effect of each answer compared with the average couple in the data
steps = saved["model"][:-1].transform(couple)[0]
effect = pd.Series(steps * saved["model"][-1].coef_[0], index=features)
st.subheader("What moved the estimate")
for name, value in effect.sort_values(key=abs, ascending=False).items():
    st.write(f"- **{name}**: {'raises' if value > 0 else 'lowers'} the risk")

with st.expander("About this model"):
    st.write(
        "Logistic regression on unmarried US couples surveyed in 2009–2010. "
        "It shows patterns, not causes, and may not fit today's couples. "
        "This app does not save your answers."
    )
    st.write(
        "Data: Rosenfeld, Thomas and Falcon (2018), How Couples Meet and Stay Together, "
        "Stanford Libraries. https://data.stanford.edu/hcmst"
    )

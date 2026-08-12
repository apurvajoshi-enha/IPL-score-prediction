import streamlit as st
import numpy as np
import pickle

# ------------------------------------------------------------
# Page Config
# ------------------------------------------------------------
st.set_page_config(page_title="IPL Score Predictor", page_icon="🏏", layout="wide")

# ------------------------------------------------------------
# Load model
# ------------------------------------------------------------
model = pickle.load(open("forest_model.pkl", "rb"))

TEAMS = [
    'Chennai Super Kings', 'Delhi Daredevils', 'Kings XI Punjab',
    'Kolkata Knight Riders', 'Mumbai Indians', 'Rajasthan Royals',
    'Royal Challengers Bangalore', 'Sunrisers Hyderabad'
]

TEAM_ENCODING = {
    'Chennai Super Kings':          [1, 0, 0, 0, 0, 0, 0, 0],
    'Delhi Daredevils':             [0, 1, 0, 0, 0, 0, 0, 0],
    'Kings XI Punjab':              [0, 0, 1, 0, 0, 0, 0, 0],
    'Kolkata Knight Riders':        [0, 0, 0, 1, 0, 0, 0, 0],
    'Mumbai Indians':               [0, 0, 0, 0, 1, 0, 0, 0],
    'Rajasthan Royals':             [0, 0, 0, 0, 0, 1, 0, 0],
    'Royal Challengers Bangalore':  [0, 0, 0, 0, 0, 0, 1, 0],
    'Sunrisers Hyderabad':          [0, 0, 0, 0, 0, 0, 0, 1],
}

# ------------------------------------------------------------
# Sidebar
# ------------------------------------------------------------
with st.sidebar:
    st.title("🏏 About")
    st.markdown("**IPL Score Predictor**")
    st.write("This app uses a **Random Forest Regressor** to predict the final first-innings score based on:")
    st.markdown("- Batting & Bowling Team")
    st.markdown("- Current Runs, Wickets, Overs")
    st.markdown("- Runs/Wickets in Last 5 Overs")

    st.markdown("---")
    st.markdown("**Model Accuracy (R²):** ~0.84")
    st.markdown("**Teams Covered:** 8 (2008–2017 consistent squads)")

    st.markdown("---")
    st.markdown("**How to Use**")
    st.markdown(
        "1. Select batting & bowling teams\n"
        "2. Enter current match situation (over 5+)\n"
        "3. Click Predict Score"
    )

# ------------------------------------------------------------
# Header
# ------------------------------------------------------------
st.title("🏏 IPL 1st Innings Score Predictor")
st.markdown("Predict the final score based on the current match situation (after over 5)")

# ------------------------------------------------------------
# Tabs
# ------------------------------------------------------------
tab1, tab2 = st.tabs(["📝 Predict Score", "ℹ️ Model Info"])

with tab1:
    col1, col2 = st.columns(2)
    with col1:
        batting_team = st.selectbox("Batting Team", TEAMS)
    with col2:
        bowling_options = [t for t in TEAMS if t != batting_team]
        bowling_team = st.selectbox("Bowling Team", bowling_options)

    overs = st.slider("Current Over (must be 5.0 or above)", min_value=5.0, max_value=19.5, value=10.0, step=0.1)

    col3, col4 = st.columns(2)
    with col3:
        runs = st.number_input("Current Runs", min_value=0, value=50)
        runs_last_5 = st.number_input("Runs in Last 5 Overs", min_value=0, value=30)
    with col4:
        wickets = st.number_input("Wickets Fallen", min_value=0, max_value=10, value=2)
        wickets_last_5 = st.number_input("Wickets in Last 5 Overs", min_value=0, max_value=10, value=1)

    st.markdown("---")
    predict_clicked = st.button("🔍 Predict Score", type="primary", use_container_width=True)

    if predict_clicked:
        if batting_team == bowling_team:
            st.error("⚠️ Batting and bowling teams must be different.")
        else:
            prediction_array = TEAM_ENCODING[batting_team] + TEAM_ENCODING[bowling_team]
            prediction_array += [runs, wickets, overs, runs_last_5, wickets_last_5]
            prediction_array = np.array([prediction_array])

            predicted_score = int(round(model.predict(prediction_array)[0]))
            lower = predicted_score - 5
            upper = predicted_score + 5

            st.success(f"🏆 Predicted Final Score: **{lower} to {upper}**")

with tab2:
    st.subheader("Model Information")
    st.markdown("""
    - **Model Type:** Random Forest Regressor
    - **Features Used:** Batting team, bowling team, current runs/wickets/overs, last-5-overs stats
    - **Dataset:** Historical IPL ball-by-ball data (matches from 8 consistent teams only)
    - **Preprocessing:** First 5 overs excluded to reduce early-innings noise
    - **Test R² Score:** ~0.84
    """)
    st.info("Predictions are estimates based on historical patterns and don't account for weather, pitch conditions, or player form.")
# ============================================================
# DISCLAIMER
# ============================================================

st.divider()

st.warning(
    "⚠️ This application is an educational Machine Learning "
    "project. Its predictions should not be considered a "
    "guarantee that an price prediction is correct or not."
)


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="footer">
    IPL score predictor System
    <br>
    Developed By Apurva Joshi 
    </div>
    """,
    unsafe_allow_html=True
)

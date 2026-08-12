import streamlit as st
import numpy as np
import pandas as pd
import pickle

# ------------------------------------------------------------
# Load model
# ------------------------------------------------------------
model = pickle.load(open("forest_model.pkl", "rb"))

st.set_page_config(page_title="IPL Score Predictor", page_icon="🏏")
st.title("🏏 IPL 1st Innings Score Predictor")
st.write("Predict the final score of an IPL first innings based on the current match situation (after over 5).")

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

col1, col2 = st.columns(2)
with col1:
    batting_team = st.selectbox("Batting Team", TEAMS)
with col2:
    bowling_options = [t for t in TEAMS if t != batting_team]
    bowling_team = st.selectbox("Bowling Team", bowling_options)

overs = st.slider("Current Over (must be 5.0 or above)", min_value=5.0, max_value=19.5, value=10.0, step=0.1)
runs = st.number_input("Current Runs", min_value=0, value=50)
wickets = st.number_input("Wickets Fallen", min_value=0, max_value=10, value=2)
runs_last_5 = st.number_input("Runs in Last 5 Overs", min_value=0, value=30)
wickets_last_5 = st.number_input("Wickets in Last 5 Overs", min_value=0, max_value=10, value=1)

if st.button("Predict Score"):
    if batting_team == bowling_team:
        st.error("Batting and bowling teams must be different.")
    else:
        prediction_array = TEAM_ENCODING[batting_team] + TEAM_ENCODING[bowling_team]
        prediction_array += [runs, wickets, overs, runs_last_5, wickets_last_5]
        prediction_array = np.array([prediction_array])

        predicted_score = int(round(model.predict(prediction_array)[0]))
        lower = predicted_score - 5
        upper = predicted_score + 5

        st.success(f"Predicted Final Score: {lower} to {upper}")

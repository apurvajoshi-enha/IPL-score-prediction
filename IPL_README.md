# IPL Score Predictor 🏏

A machine learning web app that predicts the final first-innings score of an IPL match based on the current match situation (after the 5th over). Built with a Random Forest Regressor trained on historical IPL ball-by-ball data and deployed as an interactive Streamlit app.

**Live demo:** *(add your Streamlit Cloud link here once deployed)*

## Overview

Given the batting team, bowling team, current runs, wickets, overs completed, and the runs/wickets in the last 5 overs, the model predicts a range for the final score of the innings.

## Tech Stack

- Python
- scikit-learn (Random Forest Regressor)
- Streamlit

## Model Performance

Test R² Score: ~0.89

## Project Structure

```
├── app.py               # Streamlit web app
├── forest_model.pkl     # Trained Random Forest model
└── requirements.txt     # Python dependencies
```

## Dataset

Trained on historical IPL ball-by-ball data (matches from consistent teams only, first 5 overs excluded to reduce early-innings noise).

## Running Locally

1. Clone the repository
   ```
   git clone https://github.com/<your-username>/<your-repo>.git
   cd <your-repo>
   ```

2. Install dependencies
   ```
   pip install -r requirements.txt
   ```

3. Run the app
   ```
   streamlit run app.py
   ```

## Disclaimer

Predictions are estimates based on historical data and are for educational purposes only.

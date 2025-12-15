import streamlit as st
import pandas as pd
import os

DATA_FILE = "reviews.csv"

st.set_page_config(page_title="Admin Dashboard", layout="wide")
st.title("📊 Admin Dashboard")

def ai_summary(review):
    return "User shared feedback regarding their experience with the service."

def ai_recommendation(review):
    return "Review the feedback and take suitable action to improve user satisfaction."

if not os.path.exists(DATA_FILE):
    st.warning("No reviews available yet.")
else:
    df = pd.read_csv(DATA_FILE)

    # Generate summary and recommendation if missing
    for i in range(len(df)):
        if pd.isna(df.loc[i, "summary"]) or df.loc[i, "summary"] == "":
            df.loc[i, "summary"] = ai_summary(df.loc[i, "review"])
            df.loc[i, "recommended_action"] = ai_recommendation(df.loc[i, "review"])

    df.to_csv(DATA_FILE, index=False)

    st.subheader("All User Submissions")
    st.dataframe(df, use_container_width=True)

    st.subheader("📈 Analytics")
    st.metric("Average Rating", round(df["rating"].mean(), 2))
    st.bar_chart(df["rating"].value_counts().sort_index())

import streamlit as st
import pandas as pd
from datetime import datetime
import os

DATA_FILE = "reviews.csv"

st.set_page_config(page_title="User Feedback", layout="centered")
st.title("📝 User Feedback Portal")

rating = st.selectbox("Select your rating", [1, 2, 3, 4, 5])
review = st.text_area("Write your review", height=150)

def ai_user_response(review, rating):
    return "Thank you for your feedback! We value your opinion and will use it to improve our services."

if st.button("Submit Review"):
    if review.strip() == "":
        st.warning("Please enter a review before submitting.")
    else:
        response = ai_user_response(review, rating)

        new_entry = pd.DataFrame([{
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "rating": rating,
            "review": review,
            "ai_response": response,
            "summary": "",
            "recommended_action": ""
        }])

        if os.path.exists(DATA_FILE):
            df = pd.read_csv(DATA_FILE)
            df = pd.concat([df, new_entry], ignore_index=True)
        else:
            df = new_entry

        df.to_csv(DATA_FILE, index=False)

        st.success("Review submitted successfully!")
        st.subheader("🤖 AI Response")
        st.write(response)

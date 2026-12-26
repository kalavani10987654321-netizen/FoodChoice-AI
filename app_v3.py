import streamlit as st
import pandas as pd
import os
from datetime import datetime

st.set_page_config(page_title="FoodChoice AI", page_icon="🍽️")

st.title("🍽️ FoodChoice AI")
st.subheader("Luxury Hotel vs Roadside Food Stall")
st.write("Live Customer Food Preference & Sales Potential Prediction")

# Initialize survey data
if "responses" not in st.session_state:
    st.session_state.responses = []

if "show_result" not in st.session_state:
    st.session_state.show_result = False

# Food selection
st.header("🍛 Choose Your Food")

food = st.selectbox(
    "Select a food item:",
    ["Biryani", "Dosa", "Fried Rice", "Parotta"]
)

# Price comparison
st.header("💰 Compare Food Prices")

hotel_price = st.number_input(
    "Luxury Hotel Price (₹)",
    min_value=0,
    value=200
)

street_price = st.number_input(

    "Roadside Stall Price (₹)",
    min_value=0,
    value=80
)

st.write("Selected Food:", food)
st.write("Luxury Hotel Price: ₹", hotel_price)
st.write("Roadside Stall Price: ₹", street_price)

# Live survey
st.header("📝 Live customers preference survey")

total_students = 10
completed = len(st.session_state.responses)

st.progress(completed / total_students)
st.write(f"Students Completed: {completed}/{total_students}")

if completed < total_students:

    st.subheader(f"Student {completed + 1} Survey")

    with st.form("student_survey"):

        budget = st.number_input(
            "Student Food Budget (₹)",
            min_value=0,
            value=100
        )

        taste = st.slider(
            "Taste Importance",
            1, 5, 3
        )

        hygiene = st.slider(
            "Hygiene Importance",
            1, 5, 3
        )

        ambience = st.slider(
            "Ambience Importance",
            1, 5, 3
        )

        preference = st.radio(
            "Preferred Food Location",
            ["Luxury Hotel", "Roadside Food Stall"]
        )

        submitted = st.form_submit_button("Submit Student Response")

    if submitted:

        response = {
            "Food": food,
            "Luxury Price": hotel_price,
            "Roadside Price": street_price,
            "Budget": budget,
            "Taste": taste,
            "Hygiene": hygiene,
            "Ambience": ambience,
            "Preference": preference
        }

        st.session_state.responses.append(response)
        st.rerun()

else:
    st.success("All 10 student responses collected!")

    if st.button("Show Final Result"):
        st.session_state.show_result = True

# Final result
if st.session_state.show_result and completed == total_students:

    data = pd.DataFrame(st.session_state.responses)

    hotel_count = (
        data["Preference"] == "Luxury Hotel"
    ).sum()

    street_count = (
        data["Preference"] == "Roadside Food Stall"
    ).sum()

    hotel_percentage = (hotel_count / total_students) * 100
    street_percentage = (street_count / total_students) * 100

    st.header("📊 Final Survey Results")

    st.write(f"Luxury Hotel: {hotel_percentage:.1f}%")
    st.write(f"Roadside Food Stall: {street_percentage:.1f}%")

    comparison = pd.DataFrame({
        "Food Location": ["Luxury Hotel", "Roadside Food Stall"],
        "Percentage": [hotel_percentage, street_percentage]
    })

    st.bar_chart(comparison.set_index("Food Location"))

    if hotel_percentage > street_percentage:
        st.success(
            "🏆 Luxury Hotel is predicted to have higher sales!"
        )

    elif street_percentage > hotel_percentage:
        st.success(
            "🏆 Roadside Food Stall is predicted to have higher sales!"
        )

    else:
        st.info(
            "Both food locations have equal predicted sales potential!"
        )

    st.caption(
        "Prediction is based on student preferences, "
        "not actual sales records."
    )

    st.subheader("Average Student Budget")
    st.write("₹", round(data["Budget"].mean(), 2))

    st.subheader("Importance of Food Factors")
    factors = data[["Taste", "Hygiene", "Ambience"]].mean()
    st.bar_chart(factors)

# Start a new demonstration
st.divider()

if st.button("🔄 Start New Survey"):

    if len(st.session_state.responses) > 0:

        os.makedirs("survey_history", exist_ok=True)

        history = pd.DataFrame(st.session_state.responses)

        file_name = datetime.now().strftime(
            "survey_history/survey_%Y%m%d_%H%M%S_%f.csv"
        )

        history.to_csv(file_name, index=False)

    st.session_state.responses = []
    st.session_state.show_result = False

    st.rerun()

# View Previous Survey History

st.divider()
st.header("📁 Previous Survey History")

history_folder = "survey_history"

if os.path.exists(history_folder):

    history_files = [
        f for f in os.listdir(history_folder)
        if f.endswith(".csv")
    ]

    if history_files:

        selected_file = st.selectbox(
            "Select Previous Survey:",
            sorted(history_files, reverse=True)
        )

        history_path = os.path.join(
            history_folder, selected_file
        )

        old_data = pd.read_csv(history_path)

        st.subheader("Previous Survey Responses")
        st.dataframe(old_data)

        st.subheader("Previous Survey Preferences")

        old_preferences = old_data["Preference"].value_counts()

        st.bar_chart(old_preferences)

        st.subheader("Previous Average Budget")

        st.write(
            "₹", round(old_data["Budget"].mean(), 2)
        )

    else:
        st.info("No previous surveys found.")

else:
    st.info("Survey history folder not found.")
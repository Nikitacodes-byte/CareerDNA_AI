import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

from career_functions import *

st.set_page_config(
    page_title="CareerDNA AI",
    page_icon="🧬",
    layout="wide"
)

st.markdown("""
<style>

h1 {
    color: #4B8BBE;
}

.stButton button {
    border-radius:10px;
    height:50px;
}

</style>
""", unsafe_allow_html=True)

# Create CSV

if not os.path.exists("career_data.csv"):

    columns = [
        "Name",
        "Age",
        "Gender",
        "Interest",
        "Dream Career",
        "Strength",
        "Weakness",
        "Skill",
        "Work Mode",
        "Thinking Style",
        "Work Style",
        "Hobby",
        "Score"
    ]

    pd.DataFrame(columns=columns).to_csv(
        "career_data.csv",
        index=False
    )

# Sidebar

st.sidebar.title("🧬 CareerDNA AI")

page = st.sidebar.radio(
    "Navigation",
    [
        "Career Analysis",
        "User Data",
        "About"
    ]
)

# ABOUT PAGE

if page == "About":

    st.title("CareerDNA AI")

    st.write("""
    AI Powered Career Discovery Platform.

    Features:
    - Career Recommendation
    - Hidden Talent Detection
    - Career Score
    - Learning Roadmap
    - Data Visualization
    - User Reports
    """)

# USER DATA PAGE

elif page == "User Data":

    st.title("User Database")

    data = pd.read_csv("career_data.csv")

    st.dataframe(data)

    if len(data) > 0:

        interest_counts = data["Interest"].value_counts()

        st.subheader("Career Interests")

        fig, ax = plt.subplots()

        ax.bar(
            interest_counts.index,
            interest_counts.values
        )

        plt.xticks(rotation=45)

        st.pyplot(fig)

        fig2, ax2 = plt.subplots()

        ax2.pie(
            interest_counts.values,
            labels=interest_counts.index,
            autopct="%1.1f%%"
        )

        st.pyplot(fig2)

# MAIN PAGE

else:

    st.title("🧬 CareerDNA AI")
    st.subheader("AI-Powered Career Guidance Platform")

    user_type = st.selectbox(
        "Who are you?",
        ["Fresher", "Experienced"]
    )

    # FRESHER

    if user_type == "Fresher":

        name = st.text_input("Name")

        age = st.number_input(
            "Age",
            min_value=15,
            max_value=60
        )

        gender = st.selectbox(
            "Gender",
            ["Male", "Female", "Other"]
        )

        interest = st.selectbox(
            "Choose Your Interest",
            [
                "Technology",
                "Creativity",
                "Business",
                "Healthcare",
                "Food and Hospitality",
                "Teaching and Education",
                "Gaming",
                "Sports and Fitness",
                "Fashion and Beauty",
                "Agriculture and Environment",
                "Social Media and Content Creation",
                "Music and Entertainment",
                "Helping People"
            ]
        )

        dream = st.text_input(
            "Dream Career"
        )

        strength = st.text_input(
            "Your Strength"
        )

        weakness = st.text_input(
            "Your Weakness"
        )

        skill = st.selectbox(
            "Skill Level",
            [
                "Beginner",
                "Intermediate",
                "Advanced"
            ]
        )

        work = st.selectbox(
            "Work Preference",
            [
                "Remote",
                "Office",
                "Hybrid"
            ]
        )

        thinking = st.selectbox(
            "Thinking Style",
            [
                "Creative",
                "Logical"
            ]
        )

        team = st.selectbox(
            "Work Style",
            [
                "Teamwork",
                "Solo"
            ]
        )

        hobby = st.text_input(
            "Your Hobby"
        )

        if st.button("Analyze Career"):

            score = career_score()

            if interest == "Technology":
                careers = technology()

            elif interest == "Creativity":
                careers = creativity()

            elif interest == "Business":
                careers = business()

            elif interest == "Healthcare":
                careers = healthcare()

            elif interest == "Food and Hospitality":
                careers = food_and_hospitality()

            elif interest == "Teaching and Education":
                careers = teaching_and_education()

            elif interest == "Gaming":
                careers = gaming()

            elif interest == "Sports and Fitness":
                careers = sports_and_fitness()

            elif interest == "Fashion and Beauty":
                careers = fashion_and_beauty()

            elif interest == "Agriculture and Environment":
                careers = agriculture_and_environment()

            elif interest == "Social Media and Content Creation":
                careers = social_media_and_content_creation()

            elif interest == "Music and Entertainment":
                careers = music_and_entertainment()

            else:
                careers = helping_people()

            st.success(
                f"Career Match Score: {score}%"
            )

            fig, ax = plt.subplots()

            ax.pie(
                [score, 100-score],
                labels=["Match", "Remaining"],
                autopct="%1.1f%%"
            )

            st.pyplot(fig)

            st.subheader("Recommended Careers")

            for career in careers:
                st.write("✅", career)

            st.subheader("Hidden Talent")

            st.info(hidden_talent(hobby))

            st.subheader("Learning Roadmap")

            for step in roadmap():
                st.write("📌", step)

            st.subheader("Career Report")

            st.write("Name:", name)
            st.write("Age:", age)
            st.write("Gender:", gender)
            st.write("Interest:", interest)
            st.write("Dream Career:", dream)
            st.write("Strength:", strength)
            st.write("Weakness:", weakness)

            data = {
                "Name":[name],
                "Age":[age],
                "Gender":[gender],
                "Interest":[interest],
                "Dream Career":[dream],
                "Strength":[strength],
                "Weakness":[weakness],
                "Skill":[skill],
                "Work Mode":[work],
                "Thinking Style":[thinking],
                "Work Style":[team],
                "Hobby":[hobby],
                "Score":[score]
            }

            df = pd.DataFrame(data)

            df.to_csv(
                "career_data.csv",
                mode="a",
                header=False,
                index=False
            )

            report = f"""
CAREERDNA AI REPORT

Name: {name}
Age: {age}
Gender: {gender}

Interest: {interest}

Dream Career: {dream}

Strength: {strength}

Weakness: {weakness}

Career Score: {score}%
"""

            st.download_button(
                "Download Report",
                report,
                file_name="career_report.txt"
            )

    # EXPERIENCED USER

    else:

        years = st.number_input(
            "Years of Experience",
            min_value=0,
            max_value=50
        )

        field = st.text_input(
            "Current Field"
        )

        skill = st.text_input(
            "Strongest Skill"
        )

        if st.button("Analyze Experience"):

            st.success(
                "Experience Analysis Completed"
            )

            st.write("Experience:", years)
            st.write("Field:", field)
            st.write("Skill:", skill)

            st.info(
                "Future AI Features Coming Soon"
            )
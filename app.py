
import streamlit as st

st.set_page_config(
    page_title="Student Grade Calculator",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Student Grade Calculator")
st.write("Enter student details and calculate the final result.")

name = st.text_input("Enter Student Name")

st.subheader("Enter Subject Marks")

subjects = ["English", "Maths", "Physics", "Chemistry", "Computer"]

marks = []

for subject in subjects:
    mark = st.number_input(
        f"{subject} Marks (out of 100)",
        min_value=0,
        max_value=100,
        step=1
    )
    marks.append(mark)

if st.button("Calculate Result"):

    if name.strip() == "":
        st.error("Please enter student name.")

    else:
        total = sum(marks)
        percentage = total / 500 * 100

        if percentage >= 90:
            grade = "A+"
        elif percentage >= 80:
            grade = "A"
        elif percentage >= 70:
            grade = "B"
        elif percentage >= 60:
            grade = "C"
        elif percentage >= 40:
            grade = "D"
        else:
            grade = "Fail"

        st.success("Result Generated Successfully!")

        st.subheader("Student Result")
        st.write("Student Name:", name)

        for subject, mark in zip(subjects, marks):
            st.write(f"{subject}: {mark}")

        st.metric("Total Marks", f"{total}/500")
        st.metric("Percentage", f"{percentage:.2f}%")
        st.metric("Final Grade", grade)


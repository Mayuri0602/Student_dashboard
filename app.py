import streamlit as st
import pandas as pd

# App Title
st.title("Student Marks Dashboard")

# User Inputs
student_name = st.text_input("Enter Student Name")
marks = st.number_input("Enter Marks", 0, 100)

# Store data
if "students" not in st.session_state:
    st.session_state.students = []

# Add Button
if st.button("Add Student"):
    st.session_state.students.append({
        "Name": student_name,
        "Marks": marks
    })

# Convert to DataFrame
df = pd.DataFrame(st.session_state.students)

# Show Table
if not df.empty:

    st.subheader("Student Data")
    st.dataframe(df)

    # Average Marks
    avg_marks = df["Marks"].mean()

    st.write(f"Average Marks: {avg_marks:.2f}")

    # Bar Chart
    st.subheader("Marks Chart")
    chart_data = df.set_index("Name")

    st.bar_chart(chart_data)
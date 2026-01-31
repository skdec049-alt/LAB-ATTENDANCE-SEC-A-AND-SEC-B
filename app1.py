import streamlit as st
import pandas as pd

# Load the consolidated data
@st.cache_data
def load_data():
    return pd.read_csv('Attendance_Consolidated.csv')

df = load_data()

st.title("🎓DEC CSE 1ST SEM ESPP1 LAB ATTENDANCE ")
st.write("Enter your details below to check your attendance percentage.")

# Sidebar/Input Section
section = st.selectbox("Select Section", options=["A", "B"])
name_input = st.text_input("Enter Student Name (Full Name)").strip().upper()

if st.button("Check Attendance"):
    if name_input:
        # Filter data
        result = df[(df['Section'] == section) & (df['Student Name'] == name_input)]
        
        if not result.empty:
            for index, row in result.iterrows():
                st.success(f"### {row['Student Name']}")
                col1, col2 = st.columns(2)
                col1.metric("Section", row['Section'])
                col2.metric("Attendance Percentage", f"{row['Percentage']}%")
                
                # Visual Progress Bar
                st.progress(row['Percentage'] / 100)
        else:
            st.error("No record found. Please check the spelling or Section.")
    else:

        st.warning("Please enter a name.")

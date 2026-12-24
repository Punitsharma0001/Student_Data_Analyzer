
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Student Data Analyzer",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Data Analyzer")
st.write("Student Performance Management Dashboard")

uploaded_file = st.file_uploader(
    "Upload Student CSV File",
    type=["csv"]
)

if uploaded_file:
    df = pd.read_csv(uploaded_file)
else:
    df = pd.read_csv("students.csv")

subjects = ["Math", "Science", "English", "Computer"]

if not all(col in df.columns for col in subjects):
    st.error("CSV file is missing required subject columns.")
    st.stop()

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / len(subjects)
df["Result"] = df["Percentage"].apply(
    lambda x: "Pass" if x >= 40 else "Fail"
)

# Dashboard metrics
c1, c2, c3 = st.columns(3)

c1.metric("Total Students", len(df))

avg_percentage = df["Percentage"].mean() if not df.empty else 0

c2.metric(
    "Average Percentage",
    f"{df['Percentage'].mean():.2f}%"
)

if not df.empty:topper =    df.loc[df["Total"].idxmax()]
    c3.metric    ("Topper",topper["Name']
else:c3.metric    ("Topper","N/A")

st.divider()

# Student records
st.subheader("📋 Student Records")

search = st.text_input("Search Student by Name")

if search:
    result = df[
        df["Name"].astype(str).str.contains(
            search, case=False, na=False
        )
    ]
else:
    result = df

st.dataframe(result, use_container_width=True)

# Performance chart
st.subheader("📊 Student Performance")

st.bar_chart(
    df.set_index("Name")["Percentage"]
)

# Subject average
st.subheader("📚 Subject Average Marks")

st.bar_chart(df[subjects].mean())

# Topper information
st.subheader("🏆 Topper Details")

st.write("Name:", topper["Name"])
st.write("Total Marks:", topper["Total"])
st.write("Percentage:", f"{topper['Percentage']:.2f}%")

# Download report
st.subheader("📥 Download Report")

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Student Report",
    data=csv,
    file_name="student_report.csv",
    mime="text/csv"
)

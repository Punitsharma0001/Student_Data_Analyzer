
import streamlit as st
import pandas as pd
from pathlib import Path

# Project file location
BASE_DIR = Path(__file__).resolve().parent
FILE = BASE_DIR / "students.csv"

COLUMNS = [
    "Name", "Roll_No", "Math",
    "Science", "English", "Computer"
]

st.set_page_config(
    page_title="Student Management",
    page_icon="🎓",
    layout="wide"
)

# Load student data
def load_data():
    if FILE.exists():
        df = pd.read_csv(FILE)
        for col in COLUMNS:
            if col not in df.columns:
                df[col] = 0 if col in COLUMNS[2:] else ""
        return df[COLUMNS]

    return pd.DataFrame(columns=COLUMNS)


# Save student data
def save_data(df):
    df.to_csv(FILE, index=False)


st.title("🎓 Student Management System")
st.write("Add, Search, View and Delete Student Records")

df = load_data()

# Navigation
menu = st.sidebar.selectbox(
    "Select Option",
    ["Dashboard", "Add Student",
     "View Students", "Search Student","Edit Student",
     "Delete Student"]
)

# Dashboard
if menu == "Dashboard":

    st.subheader("Student Overview")

    c1, c2 = st.columns(2)

    c1.metric("Total Students", len(df))

    if len(df) > 0:
        marks = df[["Math", "Science",
                    "English", "Computer"]].apply(
            pd.to_numeric, errors="coerce"
        )

        avg = marks.mean(axis=1).mean()

        c2.metric("Average Marks", f"{avg:.2f}")
    else:
        c2.metric("Average Marks", "0")

    st.dataframe(df, use_container_width=True)


# Add Student
elif menu == "Add Student":

    st.subheader("➕ Add New Student")

    with st.form("student_form"):

        name = st.text_input("Student Name")
        roll = st.text_input("Roll Number")

        col1, col2 = st.columns(2)

        with col1:
            math = st.number_input(
                "Math Marks", 0, 100, 0
            )
            science = st.number_input(
                "Science Marks", 0, 100, 0
            )

        with col2:
            english = st.number_input(
                "English Marks", 0, 100, 0
            )
            computer = st.number_input(
                "Computer Marks", 0, 100, 0
            )

        submit = st.form_submit_button(
            "Save Student"
        )

        if submit:

            if not name.strip() or not roll.strip():
                st.error("Please enter name and roll number.")

            elif df["Roll_No"].astype(str).str.strip().eq(
                roll.strip()
            ).any():
                st.error("This roll number already exists.")

            else:
                new_student = pd.DataFrame([{
                    "Name": name.strip(),
                    "Roll_No": roll.strip(),
                    "Math": math,
                    "Science": science,
                    "English": english,
                    "Computer": computer
                }])

                df = pd.concat(
                    [df, new_student],
                    ignore_index=True
                )

                save_data(df)

                st.success(
                    "Student added successfully!"
                )


# View Students
elif menu == "View Students":

    st.subheader("📋 All Student Records")

    st.dataframe(
        df,
        use_container_width=True
    )

    st.write("Total Records:", len(df))


# Search Student
elif menu == "Search Student":

    st.subheader("🔍 Search Student")

    search = st.text_input(
        "Enter Student Name or Roll Number"
    )

    if search:

        result = df[
            df["Name"].astype(str).str.contains(
                search, case=False, na=False
            ) |
            df["Roll_No"].astype(str).str.contains(
                search, case=False, na=False
            )
        ]

        if len(result) > 0:
            st.dataframe(
                result,
                use_container_width=True
            )
        else:
            st.warning("No student found.")

    else:
        st.info("Enter a name or roll number to search.")

# Edit Student
elif menu == "Edit Student":
    st.subheader("✏️ Edit Student Details")

    if not df.empty:
        roll_no = st.selectbox(
            "Select Roll Number",
            df["Roll_No"].tolist()
        )

        student = df[df["Roll_No"] == roll_no].iloc[0]

        with st.form("edit_student_form"):
            name = st.text_input("Name", value=student["Name"])
            math = st.number_input("Math", 0, 100, int(student["Math"]))
            science = st.number_input("Science", 0, 100, int(student["Science"]))
            english = st.number_input("English", 0, 100, int(student["English"]))
            computer = st.number_input("Computer", 0, 100, int(student["Computer"]))

            update = st.form_submit_button("Update Student")

            if update:
                df.loc[df["Roll_No"] == roll_no, COLUMNS[1:]] = [
                    roll_no, math, science, english, computer
                ]
                df.loc[df["Roll_No"] == roll_no, "Name"] = name
                save_data(df)
                st.success("Student details updated successfully!")
                st.rerun()
    else:
        st.warning("No student records found.")

# Delete Student
elif menu == "Delete Student":

    st.subheader("🗑️ Delete Student")

    if not df.empty:

        roll_list = df["Roll_No"].dropna().astype(str).tolist()

        if roll_list:

            selected_roll = st.selectbox(
                "Select Roll Number",
                roll_list
            )

            student_data = df[
                df["Roll_No"].astype(str) == selected_roll
            ]

            if not student_data.empty:

                selected_name = student_data.iloc[0]["Name"]

                st.write("Student Name:", selected_name)

                confirm = st.checkbox(
                    "I confirm that I want to delete this record."
                )

                if st.button("Delete Student", type="primary"):

                    if confirm:

                        df = df[
                            df["Roll_No"].astype(str) != selected_roll
                        ]

                        save_data(df)

                        st.success("Student deleted successfully!")

                        st.rerun()

                    else:
                        st.warning("Please confirm before deleting.")

        else:
            st.info("No valid Roll Numbers found.")

    else:
        st.info("No student records available.")
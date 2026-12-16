import streamlit as st


def get_grade(mark):
    """Return the letter grade for a mark from 0 to 100."""
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "F"


st.title("Student Grade Manager")

# Streamlit reruns this whole file on every interaction, so a plain
# `students = []` here would be emptied each time. session_state is kept
# between reruns, and the `if` makes sure we only create the list once.
if "students" not in st.session_state:
    st.session_state.students = []

with st.form("add", clear_on_submit=True):
    name = st.text_input("Name")
    # value=None starts the box empty, so a forgotten mark isn't saved as 0.
    mark = st.number_input("Mark", min_value=0, max_value=100, value=None, step=1)

    if st.form_submit_button("Add"):
        name = name.strip()
        if not name:
            st.error("Please enter a name.")
        elif mark is None:
            st.error("Please enter a mark from 0 to 100.")
        else:
            st.session_state.students.append({"name": name, "mark": mark})

students = st.session_state.students

if students:
    marks = [student["mark"] for student in students]

    average_col, highest_col, lowest_col = st.columns(3)
    average_col.metric("Average", f"{sum(marks) / len(marks):.1f}")
    highest_col.metric("Highest", max(marks))
    lowest_col.metric("Lowest", min(marks))

    st.table(
        [
            {"Name": s["name"], "Mark": s["mark"], "Grade": get_grade(s["mark"])}
            for s in students
        ]
    )
else:
    st.info("No students yet. Add one above.")

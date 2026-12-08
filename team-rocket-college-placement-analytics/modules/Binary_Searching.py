import pandas as pd
import streamlit as st


def insertion_sort_by_usn(students):
    """Return a copy of the student records sorted by USN."""
    sorted_students = students.copy()

    for i in range(1, len(sorted_students)):
        current_student = sorted_students[i]
        current_usn = str(current_student["usn"]).strip().upper()
        j = i - 1

        while (j >= 0 and str(sorted_students[j]["usn"]).strip().upper() > current_usn):
            sorted_students[j + 1] = sorted_students[j]
            j -= 1

        sorted_students[j + 1] = current_student

    return sorted_students


def binary_search_by_usn(sorted_students, target_usn):
    """Return the matching student record, or None if not found."""
    target_usn = target_usn.strip().upper()
    low = 0
    high = len(sorted_students) - 1

    while low <= high:
        middle = (low + high) // 2
        current_usn = str(sorted_students[middle]["usn"]).strip().upper()

        if current_usn == target_usn:
            return sorted_students[middle]
        elif current_usn < target_usn:
            low = middle + 1
        else:
            high = middle - 1

    return None


st.title("Search for a Student")

# Read the CSV file. Keep USNs as text so they are not treated as numbers.
try:
    df = pd.read_csv("students.csv", dtype={"usn": str})
except FileNotFoundError:
    st.error("Could not find students.csv. Put it in the same folder as this program.")
    st.stop()

# Check that the CSV has the columns needed for searching.
if("name" not in df.columns or "usn" not in df.columns):
    st.error("The CSV must contain columns named 'name' and 'usn'.")
    st.stop()

# Convert the CSV rows into dictionaries and sort them by USN.
students = df.to_dict("records")
students_sorted = insertion_sort_by_usn(students)

# Let the user enter the USN to search for.
chosen_usn = st.text_input("Enter the student's USN")

if st.button("Search"):
    if not chosen_usn.strip():
        st.warning("Please enter a USN.")
    else:
        found_student = binary_search_by_usn(students_sorted, chosen_usn)

        if found_student is not None:
            st.success("Student found")
            st.json(found_student)
        else:
            st.warning("No student found with that USN.")
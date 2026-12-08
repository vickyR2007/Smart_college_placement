def selection_sort_by_cgpa(students):
    """Return a copy of the student records ranked by CGPA, highest first."""
    ranked_students = students.copy()

    for i in range(len(ranked_students)):
        highest_index = i

        for j in range(i + 1, len(ranked_students)):
            if float(ranked_students[j]["cgpa"]) > float(ranked_students[highest_index]["cgpa"]):
                highest_index = j

        ranked_students[i], ranked_students[highest_index] = (
            ranked_students[highest_index],
            ranked_students[i],
        )

    return ranked_students

# Use the DataFrame already loaded from students.csv
students = df.to_dict("records")
ranked_students = selection_sort_by_cgpa(students)

st.subheader("Top 10 Students by CGPA")
st.dataframe(ranked_students[:10], use_container_width=True)
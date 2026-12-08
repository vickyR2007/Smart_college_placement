
def binary_search_student(df, usn):
    """Find a student by USN using binary search."""
    if df.empty:
        return None

    sorted_df = df.sort_values(
        by="usn", ascending=True
    ).reset_index(drop=True)

    target = str(usn).strip().upper()
    low = 0
    high = len(sorted_df) - 1

    while low <= high:
        mid = (low + high) // 2
        current_usn = str(sorted_df.loc[mid, "usn"]).upper()

        if current_usn == target:
            return sorted_df.iloc[mid].to_dict()
        elif current_usn < target:
            low = mid + 1
        else:
            high = mid - 1

    return None


def selection_sort_by_cgpa(df):
    """Sort students by CGPA from highest to lowest."""
    if df.empty:
        return df.copy()

    students = df.copy().reset_index(drop=True)

    for i in range(len(students)):
        max_index = i

        for j in range(i + 1, len(students)):
            if students.loc[j, "cgpa"] > students.loc[max_index, "cgpa"]:
                max_index = j

        if max_index != i:
            students.iloc[[i, max_index]] = (
                students.iloc[[max_index, i]].to_numpy()
            )

    return students

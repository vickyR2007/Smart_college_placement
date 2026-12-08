import pandas as pd
import numpy as np


def calculate_average_cgpa(df):
    if df.empty or df["cgpa"].dropna().empty:
        return 0.0
    return float(np.mean(df["cgpa"].dropna()))


def placement_percentage(df):
    if df.empty:
        return 0.0
    placed = (df["placement_status"] == "Placed").sum()
    return float((placed / len(df)) * 100)


def department_statistics(df):
    if df.empty:
        return pd.DataFrame(columns=["department", "total_students", "placed_students", "placement_percentage"])
    result = df.groupby("department").agg(
        total_students=("usn", "count"),
        placed_students=("placement_status", lambda values: (values == "Placed").sum()),
    ).reset_index()
    result["placement_percentage"] = result["placed_students"] / result["total_students"] * 100
    return result


def company_statistics(df):
    """Count known company names among placed students; ignore blank/unknown names."""
    placed = df[df["placement_status"] == "Placed"].copy()
    placed["company"] = placed["company"].fillna("").astype(str).str.strip()
    placed = placed[placed["company"] != ""]
    if placed.empty:
        return pd.DataFrame(columns=["company", "recruited_students"])
    return (
        placed.groupby("company").size().reset_index(name="recruited_students")
        .sort_values(by="recruited_students", ascending=False)
    )

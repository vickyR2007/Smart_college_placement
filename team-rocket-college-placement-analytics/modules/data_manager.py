import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CSV_FILE = BASE_DIR / "data" / "students.csv"

COLUMNS = [
    "name", "usn", "department", "cgpa", "skills",
    "placement_status", "company"
]
VALID_STATUSES = ["Placed", "Not Placed", "Waiting"]


def load_students():
    """Load student records using the project's standard CSV schema."""
    if not CSV_FILE.exists():
        CSV_FILE.parent.mkdir(parents=True, exist_ok=True)
        pd.DataFrame(columns=COLUMNS).to_csv(CSV_FILE, index=False)

    df = pd.read_csv(CSV_FILE, dtype={"usn": str})
    df.columns = df.columns.str.strip().str.lower()

    for column in COLUMNS:
        if column not in df.columns:
            df[column] = ""

    df = df[COLUMNS].copy()
    for column in ["name", "usn", "department", "skills", "placement_status", "company"]:
        df[column] = df[column].fillna("").astype(str).str.strip()

    df["usn"] = df["usn"].str.upper()
    df["placement_status"] = df["placement_status"].str.title()
    df["cgpa"] = pd.to_numeric(df["cgpa"], errors="coerce")
    return df


def validate_students(df):
    """Return validation messages. A blank company is allowed if unknown."""
    errors = []
    if df.empty:
        errors.append("Dataset contains no student records.")
        return errors

    for column, label in [("name", "names"), ("usn", "USNs"), ("department", "departments")]:
        if df[column].fillna("").astype(str).str.strip().eq("").any():
            errors.append(f"Some students have missing {label}.")

    if df["usn"].duplicated().any():
        errors.append("Duplicate USNs found.")

    if df["cgpa"].isna().any():
        errors.append("Some CGPA values are missing or invalid.")
    elif not df["cgpa"].between(0, 10).all():
        errors.append("CGPA must be between 0 and 10.")

    invalid_statuses = sorted(set(df["placement_status"].dropna()) - set(VALID_STATUSES))
    if invalid_statuses:
        errors.append("Invalid placement status found: " + ", ".join(invalid_statuses))

    # Company names are optional because the source dataset has some unknown values.
    return errors


def add_student(df, name, usn, department, cgpa, skills, placement_status, company=""):
    new_student = {
        "name": name.strip(),
        "usn": usn.strip().upper(),
        "department": department.strip(),
        "cgpa": float(cgpa),
        "skills": skills.strip(),
        "placement_status": placement_status.strip().title(),
        "company": (company or "").strip(),
    }
    return pd.concat([df, pd.DataFrame([new_student])], ignore_index=True)


def save_students(df):
    df = df[COLUMNS].copy()
    CSV_FILE.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(CSV_FILE, index=False)

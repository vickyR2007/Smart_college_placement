import matplotlib.pyplot as plt
import streamlit as st


def show_department_chart(df):
    if df.empty:
        st.info("No student data available for department statistics.")
        return
    stats = df.groupby("department").agg(
        total_students=("usn", "count"),
        placed_students=("placement_status", lambda values: (values == "Placed").sum()),
    )
    stats["placement_percentage"] = stats["placed_students"] / stats["total_students"] * 100
    fig, ax = plt.subplots()
    ax.bar(stats.index, stats["placement_percentage"])
    ax.set_title("Department-wise Placement Percentage")
    ax.set_ylabel("Placement Percentage (%)")
    ax.set_xlabel("Department")
    ax.set_ylim(0, 100)
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


def show_company_chart(df):
    placed = df[df["placement_status"] == "Placed"].copy()
    placed["company"] = placed["company"].fillna("").astype(str).str.strip()
    placed = placed[placed["company"] != ""]
    if placed.empty:
        st.info("No known company names are available for recruitment statistics.")
        return
    stats = placed.groupby("company").size().sort_values(ascending=False)
    fig, ax = plt.subplots()
    ax.bar(stats.index, stats.values)
    ax.set_title("Company-wise Recruitment Statistics")
    ax.set_ylabel("Number of Students")
    ax.set_xlabel("Company")
    plt.xticks(rotation=30, ha="right")
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


def show_placement_status_chart(df):
    if df.empty:
        st.info("No placement data available.")
        return
    counts = df["placement_status"].value_counts()
    fig, ax = plt.subplots()
    ax.pie(counts.values, labels=counts.index, autopct="%1.1f%%", startangle=90)
    ax.set_title("Placement Status Distribution")
    st.pyplot(fig)
    plt.close(fig)

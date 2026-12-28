import streamlit as st
import pandas as pd
from database import con, cur
from data import data


# Page Configuration
st.set_page_config(
    page_title="Student Management System",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# Custom CSS
st.markdown("""
<style>

/* Sidebar Width */
section[data-testid="stSidebar"] {
    width: 400px !important;
    min-width: 400px !important;
}

/* Sidebar Font Size */
[data-testid="stSidebar"] label {
    font-size: 18px;
}

/* Sidebar Navigation Spacing */
[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 8px;
}

</style>
""", unsafe_allow_html=True)


# Insert Sample Data
cur.executemany(
    "INSERT OR IGNORE INTO students VALUES (?, ?, ?, ?)",
    data
)
con.commit()


st.title("🎓 STUDENT MANAGEMENT SYSTEM")


# Dropdown Options
id_options = list(range(1, 101))
age_options = list(range(1, 101))


# Sidebar Navigation
st.sidebar.title("Navigation")

menu = st.sidebar.radio(
    "Select Operation",
    ["Addition", "Modification", "Deletion", "View"]
)


# ADDITION
if menu == "Addition":

    st.header("Student Addition")

    sid = st.selectbox(
        "Student ID",
        options=id_options,
        index=None,
        placeholder="Select Student ID"
    )

    name = st.text_input("Student Name")

    dept = st.text_input("Department")

    age = st.selectbox(
        "Age",
        options=age_options,
        index=None,
        placeholder="Select Age"
    )

    if st.button("Add Student"):

        if sid is None or age is None:
            st.error("Select Student ID and Age!")

        elif not name.strip() or not dept.strip():
            st.error("Enter All Details!")

        else:

            cur.execute(
                "SELECT * FROM students WHERE ID=?",
                (sid,)
            )

            if cur.fetchone():

                st.error("ID Already Exists!")

            else:

                cur.execute(
                    "INSERT INTO students VALUES (?, ?, ?, ?)",
                    (sid, name, dept, age)
                )

                con.commit()

                st.success("Student Added Successfully!")


# MODIFICATION
elif menu == "Modification":

    st.header("Student Modification")

    sid = st.selectbox(
        "Enter Student ID",
        options=id_options,
        index=None,
        placeholder="Select Student ID"
    )

    if st.button("Search Student"):

        if sid is None:
            st.error("Select Student ID!")

        else:

            cur.execute(
                "SELECT * FROM students WHERE ID=?",
                (sid,)
            )

            result = cur.fetchone()

            if result:
                st.session_state.student = result

            else:
                st.session_state.pop("student", None)
                st.error("Student Not Found!")

    if "student" in st.session_state:

        result = st.session_state.student

        name = st.text_input(
            "Name",
            value=result[1]
        )

        dept = st.text_input(
            "Department",
            value=result[2]
        )

        old_age = int(result[3])

        age = st.selectbox(
            "Age",
            options=age_options,
            index=age_options.index(old_age)
            if old_age in age_options else None
        )

        if st.button("Update Student"):

            if not name.strip() or not dept.strip():

                st.error("Enter All Details!")

            else:

                cur.execute("""
                    UPDATE students
                    SET Name=?, Department=?, Age=?
                    WHERE ID=?
                """, (name, dept, age, result[0]))

                con.commit()

                del st.session_state.student

                st.success("Student Modified Successfully!")


# DELETION
elif menu == "Deletion":

    st.header("Student Deletion")

    sid = st.selectbox(
        "Enter Student ID",
        options=id_options,
        index=None,
        placeholder="Select Student ID"
    )

    if st.button("Delete Student"):

        if sid is None:

            st.error("Select Student ID!")

        else:

            cur.execute(
                "DELETE FROM students WHERE ID=?",
                (sid,)
            )

            con.commit()

            if cur.rowcount > 0:

                st.success("Student Deleted Successfully!")

            else:

                st.error("Student Not Found!")


# VIEW
elif menu == "View":

    st.header("Student Details")

    choice = st.radio(
        "Select Option",
        ["View All", "View Single"],
        horizontal=True
    )

    if choice == "View All":

        cur.execute("SELECT * FROM students")

        rows = cur.fetchall()

        df = pd.DataFrame(
            rows,
            columns=["ID", "Name", "Department", "Age"]
        )

        st.dataframe(
            df,
            use_container_width=True
        )

    else:

        sid = st.selectbox(
            "Enter Student ID",
            options=id_options,
            index=None,
            placeholder="Select Student ID"
        )

        if st.button("Search Student"):

            if sid is None:

                st.error("Select Student ID!")

            else:

                cur.execute(
                    "SELECT * FROM students WHERE ID=?",
                    (sid,)
                )

                result = cur.fetchone()

                if result:

                    st.write("ID:", result[0])
                    st.write("Name:", result[1])
                    st.write("Department:", result[2])
                    st.write("Age:", result[3])

                else:

                    st.error("Student Not Found!")
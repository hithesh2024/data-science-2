import streamlit as st
import pandas as pd

st.title("Employee Management App")

# -------------------------------------
# 1️⃣ Upload CSV and Filter Salary
# -------------------------------------

st.header("Upload Employee CSV File")

uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.subheader("Original Data")
    st.dataframe(df)

    if "Salary" in df.columns:
        high_salary = df[df["Salary"] > 50000]

        st.subheader("Employees with Salary > 50,000")
        st.dataframe(high_salary)
    else:
        st.error("CSV must contain a 'Salary' column")

st.divider()

# -------------------------------------
# 2️⃣ Role Based Content Display
# -------------------------------------

st.header("Role Based Dashboard")

role = st.selectbox(
    "Select Your Role",
    ["Admin", "HR", "Employee"]
)

if role == "Admin":
    st.success("Welcome Admin! You can manage all employees.")
    st.write("You have full access to employee records.")

elif role == "HR":
    st.info("Welcome HR! You can view and update employee details.")
    st.write("You can filter and analyze employee salaries.")

elif role == "Employee":
    st.warning("Welcome Employee! Limited Access.")
    st.write("You can only view your personal information.")

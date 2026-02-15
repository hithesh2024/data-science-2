import streamlit as st
import pandas as pd

# -------------------------------
# 1. Display Name, Role & Skills
# -------------------------------
st.title("My Streamlit Application")

st.header("Profile Information")
st.write("Name: Hnm NM")
st.write("Role: Data Science Intern")
st.write("Skills: Python, Machine Learning, Streamlit, SQL")

st.divider()

# --------------------------------
# 2. Take user input & display
# --------------------------------
st.header("User Input Section")

user_name = st.text_input("Enter your name")
user_age = st.number_input("Enter your age", min_value=1, max_value=100)

if st.button("Submit Details"):
    st.success(f"Hello {user_name}, you are {user_age} years old!")

st.divider()

# --------------------------------
# 3. Checkbox Show/Hide Text
# --------------------------------
st.header("Checkbox Example")

if st.checkbox("Show Message"):
    st.write("This text is visible because checkbox is selected!")

st.divider()

# --------------------------------
# 4. Selectbox Example
# --------------------------------
st.header("Select Programming Language")

language = st.selectbox(
    "Choose a programming language:",
    ["Python", "Java", "C++", "JavaScript"]
)

st.write(f"You selected: {language}")

st.divider()

# --------------------------------
# 5. Simple Counter
# --------------------------------
st.header("Simple Counter")

if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Increase Counter"):
    st.session_state.count += 1

st.write("Counter Value:", st.session_state.count)

st.divider()

# --------------------------------
# 6. Display DataFrame
# --------------------------------
st.header("Display DataFrame")

data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Marks": [85, 90, 78]
}

df = pd.DataFrame(data)
st.dataframe(df)

st.divider()

# --------------------------------
# 7. Upload CSV File
# --------------------------------
st.header("Upload CSV File")

uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file is not None:
    csv_data = pd.read_csv(uploaded_file)
    st.write("CSV File Content:")
    st.dataframe(csv_data)

st.divider()

# --------------------------------
# 8. Display Image
# --------------------------------
st.header("Display Image")

st.image("https://streamlit.io/images/brand/streamlit-logo-primary-colormark-darktext.png", 
         caption="Streamlit Logo")

st.divider()

# --------------------------------
# 9. Sidebar Menu
# --------------------------------
st.sidebar.title("Courses Menu")

course = st.sidebar.selectbox(
    "Select Course",
    ["Data Science", "Full Stack Java", "Full Stack Python", ".NET"]
)

st.sidebar.write(f"You selected: {course}")

st.divider()

# --------------------------------
# 10. Success Message on Button
# --------------------------------
st.header("Success Button")

if st.button("Click Me"):
    st.success("Button Clicked Successfully! 🎉")

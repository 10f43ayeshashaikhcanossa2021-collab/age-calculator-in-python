
import streamlit as st
from datetime import date
import calendar

st.set_page_config(
    page_title="Age Calculator",
    page_icon="🎂",
    layout="centered"
)

st.title("🎂 Age Calculator")
st.write("Calculate your exact age in years, months and days.")

today = date.today()

dob = st.date_input(
    "Select your Date of Birth",
    value=date(2004, 5, 15),
    min_value=date(1900, 1, 1),
    max_value=today,
    format="DD/MM/YYYY"
)

if st.button("Calculate Age"):
    years = today.year - dob.year
    months = today.month - dob.month
    days = today.day - dob.day

    if days < 0:
        months -= 1

        previous_month = today.month - 1
        previous_year = today.year

        if previous_month == 0:
            previous_month = 12
            previous_year -= 1

        days += calendar.monthrange(
            previous_year, previous_month
        )[1]

    if months < 0:
        years -= 1
        months += 12

    st.success("Your age is calculated!")

    col1, col2, col3 = st.columns(3)

    col1.metric("Years", years)
    col2.metric("Months", months)
    col3.metric("Days", days)

    st.info(
        f"You are {years} years, {months} months "
        f"and {days} days old."
    )

st.caption("Made with Python and Streamlit ❤️")

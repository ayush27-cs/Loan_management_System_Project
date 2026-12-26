class Loan:
    def __init__(self, loan_id, borrower_name, principal, remaining_balance=None, interest_rate=0.0):
        self.loan_id = loan_id
        self.borrower_name = borrower_name
        self.principal = principal
        self.remaining_balance = principal if remaining_balance is None else remaining_balance
        self.interest_rate = interest_rate

    def make_payment(self, amount):
        if 0 < amount <= self.remaining_balance:
            self.remaining_balance -= amount
            return self.remaining_balance
        return None  # Invalid payment

    def show_status(self):
        return {
            "Loan ID": self.loan_id,
            "Borrower Name": self.borrower_name,
            "Principal": self.principal,
            "Remaining Balance": self.remaining_balance,
            "Interest Rate (%)": self.interest_rate,
        }

    def calculate_interest(self, years):
        return (self.remaining_balance * self.interest_rate * years) / 100

    def calculate_emi(self, years):
        months = years * 12
        if months <= 0:
            return 0
        if self.interest_rate == 0:
            return round(self.remaining_balance / months, 2)
        total_interest = self.calculate_interest(years)
        total_amount = self.remaining_balance + total_interest
        return round(total_amount / months, 2)


class HomeLoan(Loan):
    def __init__(self, loan_id, borrower_name, principal, home_value, remaining_balance=None, interest_rate=0.0):
        super().__init__(loan_id, borrower_name, principal, remaining_balance, interest_rate)
        self.home_value = home_value

    def show_status(self):
        data = super().show_status()
        data["Home Value"] = self.home_value
        return data


class EducationLoan(Loan):
    def __init__(self, loan_id, borrower_name, principal, course_name, remaining_balance=None, interest_rate=0.0):
        super().__init__(loan_id, borrower_name, principal, remaining_balance, interest_rate)
        self.course_name = course_name

    def show_status(self):
        data = super().show_status()
        data["Course Name"] = self.course_name
        return data

import streamlit as st
import pandas as pd
from database import create_table, get_all_loans
from user_input import show_loan_input_form

st.set_page_config(page_title="Loan Management System", layout="wide")
st.title("Loan Management System Dashboard")

try:
    create_table()
except Exception as e:
    st.error(f"MySQL se connect nahi ho paya: {e}")
    st.stop()

menu = st.sidebar.radio("Menu", ["Apply Loan", "Dashboard"])

if menu == "Apply Loan":
    show_loan_input_form(Loan, HomeLoan, EducationLoan)

elif menu == "Dashboard":
    st.subheader("All Loans Overview")
    rows = get_all_loans()

    if not rows:
        st.info("Abhi database mein koi loan nahi hai. Left menu se 'Apply Loan' par jaakar add karein!")
    else:
        df = pd.DataFrame(rows)

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Loans", len(df))
        col2.metric("Total Loan Amount", f"₹{df['principal'].sum():,.0f}")
        col3.metric("Remaining Balance", f"₹{df['remaining_balance'].sum():,.0f}")
        col4.metric("Total Monthly EMI", f"₹{df['emi'].sum():,.0f}")

        st.write(" Loan Type Breakdown")
        st.bar_chart(df.groupby("loan_type")["principal"].sum())

        st.write(" Database Records (MySQL)")
        st.dataframe(df, use_container_width=True)
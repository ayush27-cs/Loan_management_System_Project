import streamlit as st
from database import save_loan
def show_loan_input_form(Loan, HomeLoan, EducationLoan):
    st.subheader("Apply / Calculate Loan")
    loan_type = st.radio(
        "Choose Loan Type:",
        ["Personal Loan", "Home Loan", "Education Loan"],
        horizontal=True
    )
    loan_id = st.number_input("Enter Loan ID", min_value=1, step=1)
    borrower_name = st.text_input("Enter Borrower Name")
    principal = st.number_input("Enter Loan Amount (₹)", min_value=0.0, step=1000.0)
    interest_rate = st.number_input("Enter Interest Rate (%)", min_value=0.0, step=0.5)
    years = st.number_input("Enter Loan Duration (Years)", min_value=1, step=1)
    payment = st.number_input("Enter Initial Payment Amount (₹)", min_value=0.0, step=500.0)
    home_value = None
    course_name = None

    if loan_type == "Home Loan":
        home_value = st.number_input("Enter Home Value (₹)", min_value=0.0, step=10000.0)
    elif loan_type == "Education Loan":
        course_name = st.text_input("Enter Course Name")

    if st.button("Calculate & Save Loan"):
        if not borrower_name.strip():
            st.error("Borrower name daalna zaroori hai.")
            return
        if principal <= 0:
            st.error("Loan amount 0 se zyada hona chahiye.")
            return

        if loan_type == "Personal Loan":
            loan = Loan(loan_id, borrower_name, principal, interest_rate=interest_rate)
        elif loan_type == "Home Loan":
            loan = HomeLoan(loan_id, borrower_name, principal, home_value=home_value, interest_rate=interest_rate)
        else:
            loan = EducationLoan(loan_id, borrower_name, principal, course_name=course_name, interest_rate=interest_rate)

        if payment > 0:
            remaining = loan.make_payment(payment)
            if remaining is None:
                st.error("Invalid Payment! Amount remaining balance se zyada nahi ho sakta.")
                return
            st.success(f"Payment Successful! Remaining Balance: ₹{remaining:,.2f}")

        emi = loan.calculate_emi(years)

        st.write("Loan Details")
        st.json(loan.show_status())
        st.info(f"Monthly EMI ({years} years):** ₹{emi:,.2f}")

        try:
            save_loan(
                loan_id=loan.loan_id,
                loan_type=loan_type,
                borrower_name=loan.borrower_name,
                principal=loan.principal,
                remaining_balance=loan.remaining_balance,
                interest_rate=loan.interest_rate,
                years=years,
                emi=emi,
                home_value=home_value,
                course_name=course_name,
            )
            st.success("Data MySQL database mein save ho gaya!")
        except Exception as e:
            st.error(f"Database error: {e}")
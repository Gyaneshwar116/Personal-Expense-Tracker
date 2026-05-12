
import streamlit as st
st.sidebar.header("Personal Expense Tracker")
page = st.sidebar.radio("Choose One",["Home","Add Transaction","View Transactions","Summary"])

if page.lower() == "home":
    st.title("PERSONAL EXPENSE TRACKER")
    st.text("It helps users to record income and expenses, view transaction history, calculate total income, total expenses, and shows remaining balance.")
    st.header("Features")
    #st.subheader("Features")
    #st.text("Add income details")
    st.markdown("""
                * Add income details
                * Add expense details
                * View all transaction
                * Calculate total income
                * Calculate total expenses
                * Display remaining balance
                * Understand category-wise spending
                """)

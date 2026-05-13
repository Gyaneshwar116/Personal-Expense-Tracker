#from inc_exp import *
import streamlit as st
if "income" not in st.session_state:
    st.session_state.income = []
if "expense" not in st.session_state:
    st.session_state.expense = []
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
elif page.lower()=="add transaction":
    st.header("Add Transactions")
    transaction = st.selectbox("select transaction ", ['None','Income','Expense'])
    if transaction=="Income":
        source=st.selectbox("Income Source", ['','Salary','Business','Part-time sal','Stock Market','Others'])
        amount = int(st.number_input("Enter Amount:"))
        #st.write(amount)
        date=st.date_input("Enter the date(YYYY/MM/DD): ")
        format = date.strftime("%d-%m-%Y")
        st.write(format)
        dis=st.text_input("Discription")
        if st.button("Show Result"):
         if source == "" or amount <= 0 or dis == "":
             st.warning("Please enter above fields")
         else:
             
             st.session_state.income.append(
                {
                   "type": "Income",
                   "category": source,
                   "amount": amount,
                   "date": format,
                   "description": dis
                })
             st.success("Transaction Added Successfully")
    elif transaction=="Expense":
        cat=st.selectbox("Expense category", ['',"Food","Travel","Shopping","Bills","Education","Medical","Others"])
        amount=int(st.number_input("Enter the amount:"))
        date=st.date_input("Enter the date(YYYY/MM/DD)")
        format=date.strftime("%d-%m-%Y")
        st.write(format)
        dis=st.text_input("Discription")
        if st.button("Show Result"):
            if cat == "" or amount <= 0 or dis == "":
             st.warning("Please enter above fields")
            else:
               
               st.session_state.expense.append({
                  "type": "Expense",
                  "category": cat,
                  "amount": amount,
                  "date": format,
                  "description": dis
                  })
               st.success("Transaction Added Successfully")
    else:
       st.write("Please select ")  
elif page.lower() == "view transactions":
   st.header("View Transactions")
   transaction = st.selectbox("select transaction ", ['None','Income','Expense'])
   if transaction=="Income":
       if st.session_state.income == []:
          st.warning("No Transactions")

       else:

        st.table(st.session_state.income)
   elif transaction=="Expense":
      if st.session_state.expense == []:
          st.warning("No Transactions")

      else:
         st.table(st.session_state.expense)
   else:
      st.write("No transactions found")
elif page.lower() == "summary":

    st.header("Summary")

    total_income = 0
    total_expense = 0

    for i in st.session_state.income:

        total_income = total_income + i["amount"]

    for i in st.session_state.expense:

        total_expense = total_expense + i["amount"]

    balance = total_income - total_expense

    st.write("Total Income :", total_income)

    st.write("Total Expenses :", total_expense)

    st.write("Balance :", balance)

    


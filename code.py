from inc_exp import *
import streamlit as st

if "income" not in st.session_state: #for income and using if to avoid deleting old data repeatedly
    st.session_state.income = []   #session_state stores data temporarily while app is running
#for expense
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
                """) #Uses Markdown bullet points. (* or - we can use)
#add trans
elif page.lower()=="add transaction":
    st.header("Add Transactions")
    transaction = st.selectbox("select transaction ", ['None','Income','Expense']) # selectbox is dropdown menu
    #income
    if transaction=="Income":
        source=st.selectbox("Income Source", ['','Salary','Business','Part-time sal','Stock Market','Others'])
        amount = int(st.number_input("Enter Amount:")) #for numbers we use number_input and for text we use text input
        #st.write(amount)
        date=st.date_input("Enter the date(YYYY/MM/DD): ") #direct date i/p fun
        format = date.strftime("%d-%m-%Y") #strftime is for formatting
        st.write(format)
        dis=st.text_input("Description")
        if st.button("Show Result"): #ode runs only when button clicked because used if 
           if source == "" or amount <= 0 or dis == "":
              st.warning("Please enter above fields") #we can use warning or error or info function to display
           else:
            st.session_state.income.append({     #stores in list
               "type": "Income",
               "category": source,
               "amount": amount,
               "date": format,
               "description": dis
               })
              
            st.success("Transaction Added Successfully") #success fun
    #expense
    elif transaction=="Expense":
        cat=st.selectbox("Expense category", ['',"Food","Travel","Shopping","Bills","Education","Medical","Others"])

        amount=int(st.number_input("Enter the amount:"))
        date=st.date_input("Enter the date(YYYY/MM/DD)")
        format=date.strftime("%d-%m-%Y") 
        st.write(format)
        dis=st.text_input("Discription")

        if st.button("Show Result"):
            if cat == "" or amount <= 0 or dis == "":
             st.error("Please enter above fields")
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
           st.info("Please select")  
#view trans
elif page.lower() == "view transactions":
   st.header("View Transactions")
   transaction = st.selectbox("select transaction ", ['None','Income','Expense'])

   if transaction=="Income":
       if st.session_state.income == []:  #no need because already we checked in add bar but still we check again
          st.warning("No Transactions")

       else:
          #st.table(st.session_state.income)
          st.dataframe(st.session_state.income)
   elif transaction=="Expense":
      if st.session_state.expense == []:
          st.warning("No Transactions")

      else:
         #st.table(st.session_state.expense)
         st.dataframe(st.session_state.expense)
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

    bal = total_income - total_expense

    st.subheader(f"Total Income :{total_income}") #subheader does NOT work like print() or st.write() it accepts only ONE text value.
     # while using f string we can override it
    st.subheader(f"Total Expenses : {total_expense}")
 
    st.subheader(f"Balance : {bal}")
    st.header("Category-wise Expense Summary")
    result = category_summary()  # calling fun from inc file
    table_data = []
    for category, total in result.items():
       table_data.append({"Category": category,"Total Spent": total})
    #st.table(table_data) #gives indexes
    st.dataframe(table_data)
    
    


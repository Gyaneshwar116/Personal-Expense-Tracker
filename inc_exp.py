import streamlit as st
def category_summary():
    summary = {}
    for i in st.session_state.expense:
        cat = i["category"]
        if cat in summary:
            summary[cat] = summary[cat] + i["amount"]
        else:
            summary[cat] = i["amount"]
    return summary
    
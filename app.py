import streamlit as st
from user_db import create_user_table, register_user, login_user
from langchain_engine import get_chat_response
from export_chat import export_chat_history
from loan_utils import calculate_emi, check_loan_eligibility

# ================== INITIAL SETUP ==================
st.set_page_config(page_title="🏦 Banking Chatbot", layout="centered")
create_user_table()

# Initialize Session State
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""

st.title("🏦 Banking Chatbot - Ask Anything")

# ================== SIDEBAR ==================
if st.session_state.logged_in:
    st.sidebar.success(f"👋 Welcome {st.session_state.username}")
    if st.sidebar.button("🚪 Logout"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.session_state.chat_history.clear()
        st.experimental_rerun()
else:
    menu = ["Login", "Register"]
    choice = st.sidebar.selectbox("Menu", menu)

    if choice == "Register":
        st.subheader("Create New Account")
        new_user = st.text_input("Username")
        new_pass = st.text_input("Password", type='password')
        if st.button("Register"):
            if new_user and new_pass:
                register_user(new_user, new_pass)
                st.success("🎉 Account created successfully. Please login now.")
            else:
                st.warning("Please enter both username and password.")

    elif choice == "Login":
        st.subheader("Login to Chatbot")
        username = st.text_input("Username")
        password = st.text_input("Password", type='password')
        if st.button("Login"):
            if login_user(username, password):
                st.session_state.logged_in = True
                st.session_state.username = username
                st.success(f"✅ Welcome {username}!")
                st.experimental_rerun()
            else:
                st.error("❌ Invalid credentials")

# ================== CHAT UI ==================
if st.session_state.logged_in:
    st.markdown("### 💬 Ask your banking query:")
    user_input = st.text_input("Type your query here...")

    if user_input:
        try:
            # EMI Calculation
            if "emi" in user_input.lower():
                principal = st.number_input("Enter loan amount", min_value=1000)
                rate = st.number_input("Annual interest rate (%)", min_value=0.0)
                years = st.number_input("Loan term (years)", min_value=1)

                if st.button("Calculate EMI"):
                    emi = calculate_emi(principal, rate, years)
                    result = f"Your monthly EMI is ₹{emi:.2f}" if isinstance(emi, (int, float)) else emi
                    st.success(result)
                    st.session_state.chat_history.append(("You", user_input))
                    st.session_state.chat_history.append(("Bot", result))

            # Loan Eligibility
            elif "eligible" in user_input.lower() or "eligibility" in user_input.lower():
                income = st.number_input("Enter your monthly income", min_value=1000)
                credit_score = st.number_input("Enter your credit score", min_value=100, max_value=900)

                if st.button("Check Eligibility"):
                    eligible = check_loan_eligibility(income, credit_score)
                    result = "✅ Eligible for loan." if eligible else "❌ Not eligible."
                    st.success(result)
                    st.session_state.chat_history.append(("You", user_input))
                    st.session_state.chat_history.append(("Bot", result))

            # Normal Banking Questions (LangChain + Groq)
            else:
                answer = get_chat_response(user_input)
                st.session_state.chat_history.append(("You", user_input))
                st.session_state.chat_history.append(("Bot", answer))
                st.success(answer)

        except Exception as e:
            st.error(f"⚠️ Error: {str(e)}")
            st.session_state.chat_history.append(("Bot", f"⚠️ Error: {str(e)}"))

    # Export chat
    if st.button("📄 Export Chat to PDF"):
        export_chat_history(st.session_state.chat_history)

    # Show Chat History
    st.markdown("### 📜 Chat History")
    for role, msg in st.session_state.chat_history:
        st.write(f"**{role}:** {msg}")

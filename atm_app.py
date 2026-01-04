import streamlit as st
import datetime

# ---------- Functions ----------
def load_users():
    users = {}
    with open("users.txt", "r") as f:
        for line in f:
            acc, pin, bal = line.strip().split(",")
            users[acc] = {"pin": pin, "balance": float(bal)}
    return users

def save_users(users):
    with open("users.txt", "w") as f:
        for acc, data in users.items():
            f.write(f"{acc},{data['pin']},{data['balance']}\n")

def log_transaction(acc, msg):
    with open("transactions.txt", "a") as f:
        f.write(f"{datetime.datetime.now()} | {acc} | {msg}\n")

# ---------- Streamlit App ----------
st.set_page_config(page_title="ATM System", page_icon="🏧")
st.title("🏧 ATM Simulation System")

users = load_users()

if "login" not in st.session_state:
    st.session_state.login = False

if not st.session_state.login:
    st.subheader("Login")

    acc = st.text_input("Account Number")
    pin = st.text_input("PIN", type="password")

    if st.button("Login"):
        if acc in users and pin == users[acc]["pin"]:
            st.session_state.login = True
            st.session_state.acc = acc
            st.success("Login Successful")
        else:
            st.error("Invalid Account or PIN")

else:
    acc = st.session_state.acc
    st.success(f"Welcome Account {acc}")

    option = st.selectbox(
        "Select Operation",
        ["Check Balance", "Deposit", "Withdraw", "Change PIN", "Transaction History", "Logout"]
    )

    if option == "Check Balance":
        st.info(f"Current Balance: Rs {users[acc]['balance']}")

    elif option == "Deposit":
        amt = st.number_input("Enter Deposit Amount", min_value=1)
        if st.button("Deposit"):
            users[acc]["balance"] += amt
            save_users(users)
            log_transaction(acc, f"Deposited {amt}")
            st.success("Amount Deposited Successfully")

    elif option == "Withdraw":
        amt = st.number_input("Enter Withdraw Amount", min_value=1)
        if st.button("Withdraw"):
            if amt > users[acc]["balance"]:
                st.error("Insufficient Balance")
            else:
                users[acc]["balance"] -= amt
                save_users(users)
                log_transaction(acc, f"Withdrawn {amt}")
                st.success("Please Collect Your Cash")

    elif option == "Change PIN":
        new_pin = st.text_input("Enter New PIN", type="password")
        if st.button("Change PIN"):
            users[acc]["pin"] = new_pin
            save_users(users)
            st.success("PIN Changed Successfully")

    elif option == "Transaction History":
        st.subheader("Transaction History")
        try:
            with open("transactions.txt", "r") as f:
                for line in f:
                    if acc in line:
                        st.text(line)
        except:
            st.warning("No transactions found")

    elif option == "Logout":
        st.session_state.login = False
        st.success("Logged Out Successfully")

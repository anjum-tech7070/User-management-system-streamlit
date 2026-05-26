import streamlit as st
import mysql.connector

# -------- DB CONNECTION --------
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="1111",
        database="user_db"
    )

# -------- LOGIN FUNCTION --------
def login(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE username=%s AND password=%s"
    cursor.execute(query, (username, password))
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result is not None

# -------- SIGNUP --------
def signup(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    try:
        query = "INSERT INTO users (username, password) VALUES (%s, %s)"
        cursor.execute(query, (username, password))
        conn.commit()
        return "Signup successful"
    except Exception as e:
        return str(e)
    finally:
        cursor.close()
        conn.close()

# -------- UPDATE --------
def update_user(old_username, new_username, new_password):
    conn = get_connection()
    cursor = conn.cursor()
    query = "UPDATE users SET username=%s, password=%s WHERE username=%s"
    cursor.execute(query, (new_username, new_password, old_username))
    conn.commit()
    cursor.close()
    conn.close()

# -------- DELETE --------
def delete_user(username):
    conn = get_connection()
    cursor = conn.cursor()
    query = "DELETE FROM users WHERE username=%s"
    cursor.execute(query, (username,))
    conn.commit()
    cursor.close()
    conn.close()

# -------- SESSION STATE --------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.user = ""

# -------- APP TITLE --------
st.title("User Management System")

# =================================================
# LOGIN PAGE
# =================================================
if not st.session_state.logged_in:

    menu = ["Login", "Signup"]
    choice = st.sidebar.selectbox("Menu", menu)

    # -------- LOGIN --------
    if choice == "Login":
        st.subheader("Login Page")

        user = st.text_input("Username")
        pwd = st.text_input("Password", type="password")

        if st.button("Login"):
            if login(user, pwd):
                st.session_state.logged_in = True
                st.session_state.user = user
                st.success(f"Welcome {user}")
                st.rerun()
            else:
                st.error("Invalid Credentials")

    # -------- SIGNUP --------
    elif choice == "Signup":
        st.subheader("Create Account")

        user = st.text_input("Username")
        pwd = st.text_input("Password", type="password")

        if st.button("Signup"):
            st.success(signup(user, pwd))

# =================================================
# DASHBOARD (AFTER LOGIN)
# =================================================
else:
    st.sidebar.success(f"Logged in as {st.session_state.user}")

    menu = ["Dashboard", "Update User", "Delete User", "Logout"]
    choice = st.sidebar.selectbox("Menu", menu)

    # -------- DASHBOARD HOME --------
    if choice == "Dashboard":
        st.subheader(f"Welcome {st.session_state.user}")
        st.write("This is your dashboard")

    # -------- UPDATE USER --------
    elif choice == "Update User":
        st.subheader("Update Profile")

        old_user = st.text_input("Old Username")
        new_user = st.text_input("New Username")
        new_pwd = st.text_input("New Password", type="password")

        if st.button("Update"):
            update_user(old_user, new_user, new_pwd)
            st.success("User Updated")

    # -------- DELETE USER --------
    elif choice == "Delete User":
        st.subheader("Delete Account")

        user = st.text_input("Username")

        if st.button("Delete"):
            delete_user(user)
            st.success("User Deleted")

    # -------- LOGOUT --------
    elif choice == "Logout":
        st.session_state.logged_in = False
        st.session_state.user = ""
        st.success("Logged out successfully")
        st.rerun()
import streamlit as st
from streamlit_gsheets import GSheetsConnection
import pandas as pd
import datetime

# වෙබ් අඩවියේ මූලික සැකසුම්
st.set_page_config(page_title="Premium User Portal", page_icon="🚀", layout="wide")

# --- CUSTOM CSS (වෙබ් අඩවිය ලස්සන කිරීමට) ---
st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #007bff;
        color: white;
        font-weight: bold;
    }
    .stTextInput>div>div>input {
        border-radius: 5px;
    }
    .login-header {
        text-align: center;
        color: #1E1E1E;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    }
    </style>
    """, unsafe_allow_html=True)

# Google Sheet එකට සම්බන්ධ වීම
# SHEET_URL එක පසුව මෙතනට ලබා දෙන්න
SHEET_URL = "ඔයාගේ_GOOGLE_SHEET_LINK_එක_මෙතනට_දාන්න"

conn = st.connection("gsheets", type=GSheetsConnection)

# දත්ත කියවීම (Error Handling සමඟ)
try:
    df = conn.read(spreadsheet=SHEET_URL)
except:
    df = pd.DataFrame(columns=["Username", "Password", "Full_Name", "Email", "Phone", "Bio", "Registered_Date"])

# --- SIDEBAR NAVIGATION ---
with st.sidebar:
    st.image("https://www.w3schools.com/howto/img_avatar.png", width=100) # පසුව ඔයාගේ logo එක දාන්න
    st.title("Main Menu")
    choice = st.radio("Go to", ["Home", "Login", "Sign Up"])

# --- HOME PAGE ---
if choice == "Home":
    st.markdown("<h1 class='login-header'>Welcome to Premium Marketplace</h1>", unsafe_allow_html=True)
    st.image("https://images.unsplash.com/photo-1460925895917-afdab827c52f?w=800", use_container_width=True)
    st.write("Join our community to start selling and buying products worldwide.")

# --- SIGN UP PAGE ---
elif choice == "Sign Up":
    st.markdown("<h1 class='login-header'>Create Your Professional Account</h1>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with st.container():
        with col1:
            new_user = st.text_input("Username *")
            new_password = st.text_input("Password *", type='password')
            full_name = st.text_input("Full Name *")
        
        with col2:
            email = st.text_input("Email Address *")
            phone = st.text_input("Phone Number")
            bio = st.text_area("Business Description / Bio")
            
        if st.button("Register Account"):
            if new_user and new_password and full_name and email:
                # දත්ත පේළිය සෑදීම
                new_entry = pd.DataFrame([{
                    "Username": new_user,
                    "Password": new_password,
                    "Full_Name": full_name,
                    "Email": email,
                    "Phone": phone,
                    "Bio": bio,
                    "Registered_Date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }])
                
                # දත්ත එකතු කර Sheet එකට යැවීම
                updated_df = pd.concat([df, new_entry], ignore_index=True)
                conn.update(spreadsheet=SHEET_URL, data=updated_df)
                
                st.success(f"Congratulations {full_name}! Your account has been created successfully.")
                st.balloons() # ලස්සනට balloons යනවා celebrate කරන්න
            else:
                st.error("Please fill all the required (*) fields.")

# --- LOGIN PAGE ---
elif choice == "Login":
    st.markdown("<h1 class='login-header'>Member Login</h1>", unsafe_allow_html=True)
    
    left_co, cent_co, last_co = st.columns(3)
    with cent_co:
        user = st.text_input("Username")
        pwd = st.text_input("Password", type='password')
        if st.button("Login"):
            # දත්ත පරීක්ෂාව
            if not df.empty:
                check = df[(df['Username'] == user) & (df['Password'] == pwd)]
                if not check.empty:
                    st.success(f"Welcome back, {check.iloc[0]['Full_Name']}!")
                    st.info(f"Email: {check.iloc[0]['Email']}")
                else:
                    st.error("Invalid Username or Password")
            else:
                st.error("No users registered yet.")

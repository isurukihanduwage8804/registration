import streamlit as st
from streamlit_gsheets import GSheetsConnection
import pandas as pd
import datetime

# වෙබ් අඩවියේ මූලික සැකසුම් (Education Theme)
st.set_page_config(page_title="Smart Learning Academy", page_icon="🎓", layout="wide")

# --- CUSTOM CSS (අධ්‍යාපනික පෙනුමක් ලබා දීමට) ---
st.markdown("""
    <style>
    .main {
        background-color: #f0f4f8;
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        height: 3em;
        background-color: #2c3e50;
        color: white;
        font-weight: bold;
        border: none;
    }
    .stButton>button:hover {
        background-color: #34495e;
    }
    .header-text {
        text-align: center;
        color: #1a5276;
        font-family: 'Arial', sans-serif;
    }
    </style>
    """, unsafe_allow_html=True)

# --- GOOGLE SHEET CONNECTION ---
SHEET_URL = "https://docs.google.com/spreadsheets/d/1ixduO140X1VneMF6NGHUvqfQKYGYF9ApJBF-7Ct7W_E/edit?usp=sharing"
conn = st.connection("gsheets", type=GSheetsConnection)

try:
    df = conn.read(spreadsheet=SHEET_URL)
except Exception:
    df = pd.DataFrame(columns=["Username", "Password", "Full_Name", "Email", "Phone", "Grade/Course", "Registered_Date"])

# --- SIDEBAR ---
with st.sidebar:
    st.markdown("## 🎓 Academy Menu")
    choice = st.radio("Navigation", ["Home", "Student Login", "Register (Sign Up)"])
    st.divider()
    st.info("ඔබේ ඉගෙනුම් ගමන අදම ආරම්භ කරන්න.")

# --- HOME PAGE ---
if choice == "Home":
    st.markdown("<h1 class='header-text'>Smart Learning Academy</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center;'>ඔබේ අනාගතය වෙනුවෙන් හොඳම අධ්‍යාපනය</h3>", unsafe_allow_html=True)
    # අධ්‍යාපනයට ගැලපෙන පින්තූරයක්
    st.image("https://images.unsplash.com/photo-1523050853051-be991f93302d?w=1200", use_container_width=True)
    st.write("අපගේ පාඨමාලා හරහා ඔබට අවශ්‍ය දැනුම සහ කුසලතා වර්ධනය කරගන්න. සියලුම පාඩම් මාලාවන් දැන් අන්තර්ජාලය ඔස්සේ ලබාගත හැක.")

# --- SIGN UP PAGE (ශිෂ්‍ය ලියාපදිංචිය) ---
elif choice == "Register (Sign Up)":
    st.markdown("<h1 class='header-text'>නව ශිෂ්‍ය ලියාපදිංචිය</h1>", unsafe_allow_html=True)
    
    with st.form("student_reg"):
        col1, col2 = st.columns(2)
        with col1:
            u_name = st.text_input("Username *")
            u_pwd = st.text_input("Password *", type='password')
            f_name = st.text_input("Full Name (සම්පූර්ණ නම) *")
        with col2:
            u_email = st.text_input("Email (ඊමේල් ලිපිනය) *")
            u_phone = st.text_input("Phone (දුරකථන අංකය)")
            u_grade = st.selectbox("Grade / Course", ["Grade 10", "Grade 11", "A/L", "Other Courses"])
            
        submit = st.form_submit_button("දැන් ලියාපදිංචි වන්න")
        
        if submit:
            if u_name and u_pwd and f_name and u_email:
                new_row = pd.DataFrame([{
                    "Username": u_name,
                    "Password": u_pwd,
                    "Full_Name": f_name,
                    "Email": u_email,
                    "Phone": u_phone,
                    "Grade/Course": u_grade,
                    "Registered_Date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }])
                updated_df = pd.concat([df, new_row], ignore_index=True)
                conn.update(spreadsheet=SHEET_URL, data=updated_df)
                st.success(f"නියමයි {f_name}! ඔබ සාර්ථකව ලියාපදිංචි වුණා.")
                st.balloons()
            else:
                st.error("කරුණාකර සියලුම තොරතුරු ඇතුළත් කරන්න.")

# --- LOGIN PAGE ---
elif choice == "Student Login":
    st.markdown("<h1 class='header-text'>ශිෂ්‍ය පිවිසුම</h1>", unsafe_allow_html=True)
    l_user = st.text_input("Username")
    l_pwd = st.text_input("Password", type='password')
    
    if st.button("Login"):
        if not df.empty:
            res = df[(df['Username'] == l_user) & (df['Password'] == l_pwd)]
            if not res.empty:
                st.success(f"Welcome back, {res.iloc[0]['Full_Name']}!")
                st.info(f"ඔබේ පාඨමාලාව: {res.iloc[0]['Grade/Course']}")
            else:
                st.error("Username හෝ Password වැරදියි.")

import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st

from backend.user_data import validate_profile, save_or_update_profile, get_profile

st.set_page_config(page_title="Smart Fitness", page_icon="🏋️", layout="centered")

# ---------- التصميم (CSS) ----------
st.markdown("""
<style>
#MainMenu, footer, header {visibility: hidden;}
.stApp {background: radial-gradient(circle at 85% 8%, #0b1e45 0%, #000000 55%); color: white;}
.block-container {max-width: 760px; padding-top: 1rem;}

.nav {display:flex; justify-content:space-between; align-items:center;
      border-bottom:1px solid #1d4ed8; padding:8px 0 14px 0;}
.logo {font-size:30px; font-weight:700; color:white;}
.logo span {color:#2f7bff;}
.nav-links span {color:white; margin-left:22px; font-size:16px;}

.hero-title {font-size:80px; font-weight:800; line-height:0.95; margin:45px 0 12px 0; color:white;}
.hero-title span {color:#2f7bff; font-style:italic; display:block;}
.hero-sub {font-size:20px; color:#d6d9e0; margin-bottom:25px;}

[data-testid="stForm"] {
    background: rgba(5, 12, 30, 0.9);
    border: 1px solid #2f7bff;
    border-radius: 18px;
    padding: 22px;
}
.form-title {font-size:24px; font-weight:700; color:white; margin-bottom:8px;}

label, label p {color:#e5e7eb !important;}
[data-baseweb="input"], [data-baseweb="select"] > div, [data-baseweb="base-input"] {
    background-color: #0a1226 !important;
    border-radius: 10px !important;
}
[data-baseweb="input"], [data-baseweb="select"] > div {
    border: 1px solid #3b4a6b !important;
}
input {color: white !important;}

div[data-testid="stFormSubmitButton"] > button {
    width: 100%;
    background: linear-gradient(90deg, #1d63e8, #2f7bff);
    color: white;
    border: none;
    border-radius: 25px;
    padding: 12px;
    font-size: 18px;
    font-weight: 700;
}

.features {display:flex; justify-content:space-around; margin-top:35px;
           border-top:1px solid #1b2745; padding-top:25px; color:white; text-align:center;}
.features div {font-size:16px;}
.footer {text-align:center; margin-top:35px; border-top:1px solid #1d4ed8; padding-top:18px;}
.footer b {font-size:22px;}
.footer b span {color:#2f7bff;}
.footer p {color:#d6d9e0; margin:4px 0 0 0;}
</style>
""", unsafe_allow_html=True)

# ---------- الهيدر ----------
st.markdown("""
<div class="nav">
<div class="logo">🏋️ Smart <span>Fitness</span></div>
<div class="nav-links"><span>About</span><span>Tips</span><span>Contact</span></div>
</div>
""", unsafe_allow_html=True)

# ---------- العنوان الرئيسي ----------
st.markdown("""
<div class="hero-title">Smart<span>Fitness</span></div>
<div class="hero-sub">Your Personalized Workout Plan,<br>Based on Your Body &amp; Goals</div>
""", unsafe_allow_html=True)

# ---------- user_id (جاي من Member 1 بعد الـ Login) ----------
# لحد ما Member 1 يخلّص الـ Login، بنستخدم رقم تجريبي
user_id = st.session_state.get("user_id", 1)

# ---------- البيانات القديمة (لو موجودة) ----------
old = get_profile(user_id)

GENDERS = ["Male", "Female"]
GOALS = ["Fat Loss", "Muscle Gain", "Maintenance"]

# ---------- الفورم ----------
with st.form("profile_form"):
    st.markdown('<div class="form-title">👤 Tell Us About You</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        name = st.text_input("Name", value=old["name"] if old else "", placeholder="Name")
    with col2:
        age = st.number_input("Age", min_value=1, max_value=100, step=1,
                              value=old["age"] if old else None, placeholder="Age")

    col3, col4 = st.columns(2)
    with col3:
        height = st.number_input("Height (cm)", min_value=1.0, max_value=300.0,
                                 value=old["height"] if old else None, placeholder="Height (cm)")
    with col4:
        weight = st.number_input("Weight (kg)", min_value=1.0, max_value=500.0,
                                 value=old["weight"] if old else None, placeholder="Weight (kg)")

    gender = st.selectbox("Gender", GENDERS,
                          index=GENDERS.index(old["gender"]) if old else None,
                          placeholder="Gender")

    goal = st.selectbox("Fitness Goal", GOALS,
                        index=GOALS.index(old["goal"]) if old else None,
                        placeholder="Fitness Goal")

    submitted = st.form_submit_button("➜  Get My Plan")

# ---------- بعد الضغط على الزرار ----------
if submitted:
    errors = validate_profile(name, age, gender, height, weight, goal)

    if errors:
        for e in errors:
            st.error(e)
    else:
        profile = {
            "name": name.strip(),
            "age": int(age),
            "gender": gender,
            "height": float(height),
            "weight": float(weight),
            "goal": goal,
        }
        save_or_update_profile(user_id, profile)

        # عشان Member 3 و Member 4 يستخدموا البيانات
        st.session_state["profile"] = profile

        st.success("Profile saved successfully! ✅")

# ---------- الجزء اللي تحت ----------
st.markdown("""
<div class="features">
<div>🏋️<br>Personalized<br>Plans</div>
<div>📈<br>Track Your<br>Progress</div>
<div>💙<br>Be Healthier<br>&amp; Stronger</div>
</div>
<div class="footer">
<b>Smart <span>Fitness</span></b>
<p>Stronger You. A Healthier Life.</p>
</div>
""", unsafe_allow_html=True)
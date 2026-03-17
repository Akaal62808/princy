import streamlit as st

# Page config
st.set_page_config(page_title="Happy Birthday Sister 🎉", layout="centered")

# Session state for page control
if "page" not in st.session_state:
    st.session_state.page = 1

# ---------- PAGE 1 ----------
if st.session_state.page == 1:
    st.markdown("<h1 style='text-align: center;'>🎂 Happy Birthday Dear Sister 💖</h1>", unsafe_allow_html=True)

    st.write("")
    st.markdown("""
    ### 💌 Birthday Wishes
    Dear Sister,  
    Tu meri life da sab ton special hissa ae ❤️  
    Rabb kare tera har din khushi naal bhareya hove 😊  
    Tu hamesha hassdi reh te success paandi reh ✨  
    """)

    st.write("")
    if st.button("Open Your Surprise 🎁"):
        st.session_state.page = 2

# ---------- PAGE 2 ----------
elif st.session_state.page == 2:

    st.markdown("<h2 style='text-align: center;'>📖 Birthday Card</h2>", unsafe_allow_html=True)

    # Card animation style
    st.markdown("""
    <style>
    .card {
        padding: 40px;
        margin: 20px;
        border-radius: 15px;
        background: linear-gradient(135deg, #ff9a9e, #fad0c4);
        color: black;
        text-align: center;
        animation: fadeIn 2s;
    }

    @keyframes fadeIn {
        from {opacity: 0;}
        to {opacity: 1;}
    }
    </style>
    """, unsafe_allow_html=True)

    # Card pages using slider
    page = st.slider("📖 Swipe pages", 1, 3, 1)

    # -------- Card Page 1 --------
    if page == 1:
        st.markdown("""
        <div class="card">
            <h2>💖 Happy Birthday Sister 💖</h2>
            <p>Tu meri duniya da sab ton pyara hissa ae 😊</p>
        </div>
        """, unsafe_allow_html=True)

    # -------- Card Page 2 --------
    elif page == 2:
        st.markdown("""
        <div class="card">
            <h3>✨ Wishes For You ✨</h3>
            <p>Rabb kare tere sare sapne pure hon 🌸</p>
            <p>Tu hamesha khush reh te muskurandi reh 💫</p>
            <p>Tu meri life di strongest support ae ❤️</p>
        </div>
        """, unsafe_allow_html=True)

    # -------- Card Page 3 --------
    elif page == 3:
        st.markdown("""
        <div class="card">
            <h2>🙏 Thank You 💖</h2>
            <p>For being the best sister ever 😊</p>
        </div>
        """, unsafe_allow_html=True)

import html
import smtplib
from datetime import datetime
from email.message import EmailMessage

import streamlit as st

from config import GIFTS


def apply_styles():
    st.html("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=Poppins:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif;
    }

    .stApp {
        background:
            radial-gradient(circle at 15% 10%, rgba(255, 192, 203, .42), transparent 28%),
            radial-gradient(circle at 85% 85%, rgba(255, 215, 160, .34), transparent 30%),
            linear-gradient(135deg, #fff8f4 0%, #fff0f5 100%);
    }

    .main-wrap {
        max-width: 720px;
        margin: 0 auto;
    }

    .hero {
        text-align: center;
        padding: 42px 18px 18px;
    }

    .rakhi {
        font-size: 62px;
        display: inline-block;
        animation: float 3s ease-in-out infinite;
        filter: drop-shadow(0 8px 14px rgba(120, 40, 70, .12));
    }

    @keyframes float {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-9px); }
    }

    .eyebrow {
        color: #a33c5a;
        font-size: 13px;
        font-weight: 700;
        letter-spacing: 2px;
        margin-top: 18px;
    }

    .title {
        font-family: 'DM Serif Display', serif;
        font-size: 42px;
        line-height: 1.15;
        color: #3b1726;
        margin-top: 8px;
    }

    .subtitle, .message {
        color: #684452;
        font-size: 16px;
        line-height: 1.75;
    }

    .card {
        background: rgba(255,255,255,.88);
        border: 1px solid rgba(255,255,255,.95);
        border-radius: 28px;
        padding: 32px 28px;
        margin: 20px 0;
        box-shadow: 0 18px 55px rgba(100,40,60,.12);
        text-align: center;
        backdrop-filter: blur(8px);
    }

    .name {
        font-family: 'DM Serif Display', serif;
        font-size: 34px;
        color: #3b1726;
    }

    .gift-icon {
        font-size: 72px;
        line-height: 1.1;
        margin: 12px 0;
    }

    .gift-name {
        font-family: 'DM Serif Display', serif;
        font-size: 34px;
        color: #3b1726;
    }

    .duration {
        color: #a33c5a;
        font-size: 19px;
        font-weight: 700;
        margin-top: 5px;
    }

    .feature {
        color: #684452;
        font-size: 15px;
        line-height: 1.9;
    }

    .success-title {
        font-family: 'DM Serif Display', serif;
        font-size: 35px;
        color: #3b1726;
    }

    .footer {
        text-align: center;
        color: #9b7480;
        font-size: 13px;
        margin: 42px 0 25px;
    }

    div.stButton > button {
        border-radius: 16px;
        min-height: 50px;
        font-weight: 700;
        font-size: 15px;
    }

    @media (max-width: 600px) {
        .title { font-size: 34px; }
        .card { padding: 26px 19px; border-radius: 23px; }
        .name, .gift-name { font-size: 29px; }
        .success-title { font-size: 31px; }
    }
    </style>
    """)


def send_claim_email(gift):
    gmail = st.secrets.get("gmail", {})
    sender = gmail.get("sender_email", "")
    app_password = gmail.get("app_password", "")
    receiver = gmail.get("receiver_email", "")

    if not sender or not app_password or not receiver:
        raise RuntimeError("Gmail SMTP is not configured correctly.")

    claimed_at = datetime.now().astimezone().strftime("%d %B %Y, %I:%M %p")

    subject = f"🎁 {gift['sisterName']} Claimed Her Raksha Bandhan Gift"
    body = f"""🎁 RAKSHA BANDHAN GIFT CLAIMED

{gift['sisterName']} has just clicked "Claim My Gift".

Gift:
{gift['giftName']}

Duration:
{gift['duration']}

Status:
CLAIMED

Claimed at:
{claimed_at}

You can now send her the gift. ❤️

Happy Raksha Bandhan! 🪢❤️
"""

    message = EmailMessage()
    message["Subject"] = subject
    message["From"] = sender
    message["To"] = receiver
    message.set_content(body)

    with smtplib.SMTP("smtp.gmail.com", 587, timeout=20) as smtp:
        smtp.ehlo()
        smtp.starttls()
        smtp.ehlo()
        smtp.login(sender, app_password)
        smtp.send_message(message)


def run_app(sister_name):
    st.set_page_config(
        page_title=f"{sister_name} ❤️ | Raksha Bandhan",
        page_icon="🪢",
        layout="centered",
        initial_sidebar_state="collapsed",
    )

    apply_styles()

    gift = GIFTS[sister_name]

    if "unlocked" not in st.session_state:
        st.session_state.unlocked = False

    if "claimed" not in st.session_state:
        st.session_state.claimed = False

    st.html("""
    <div class="main-wrap">
        <div class="hero">
            <div class="rakhi">🪢</div>
            <div class="eyebrow">A LITTLE SURPRISE FOR YOU ❤️</div>
            <div class="title">A Raksha Bandhan Gift</div>
            <div class="subtitle">
                Something special, just for you.
            </div>
        </div>
    </div>
    """)

    st.html(f"""
    <div class="main-wrap">
        <div class="card">
            <div class="name">HEY {html.escape(sister_name.upper())}! ❤️</div>
            <br>
            <div class="message">
                Your brother has prepared something special for you.
                <br><br>🎁✨🌸
            </div>
        </div>
    </div>
    """)

    if st.session_state.claimed:
        st.html("""
        <div class="main-wrap">
            <div class="card">
                <div class="gift-icon">🎁</div>
                <div class="success-title">GIFT CLAIMED! 🎉</div>
                <p class="message">
                    Your gift is arriving shortly ❤️
                    <br><br>
                    ✨ Your surprise is on its way! ✨
                    <br><br>
                    Your brother has received your gift claim notification.
                    <br><br>
                    ✓ Gift successfully claimed
                    <br><br>
                    You can safely close this page.
                    <br><br>
                    Happy Raksha Bandhan! 🪢❤️
                </p>
            </div>
        </div>
        """)
        return

    if not st.session_state.unlocked:
        st.html("""
        <div class="main-wrap">
            <div class="card">
                <div style="font-size:38px;">🔐</div>
                <div class="name" style="font-size:28px;">SECRET GIFT CODE</div>
                <p class="message">
                    Enter the code from your Raksha Bandhan letter.
                </p>
            </div>
        </div>
        """)

        # A form prevents reruns on every keystroke and keeps the page stable.
        with st.form("secret_code_form", clear_on_submit=False):
            code = st.text_input(
                "Secret gift code",
                type="password",
                placeholder="Enter your secret code",
                label_visibility="collapsed",
            )
            submitted = st.form_submit_button(
                "🔓 REVEAL MY GIFT ❤️",
                use_container_width=True,
            )

        if submitted:
            if code.strip().upper() == gift["secretCode"].upper():
                st.session_state.unlocked = True
                st.rerun()
            else:
                st.error("❌ That doesn't look like your secret code. ❤️")

        st.html("""
        <div class="footer">
            Made with ❤️ by your brother
        </div>
        """)
        return

    features = "".join(
        f'<div class="feature">{html.escape(feature)}</div>'
        for feature in gift["features"]
    )

    st.html(f"""
    <div class="main-wrap">
        <div class="card">
            <div class="eyebrow">YOUR RAKSHA BANDHAN GIFT</div>
            <div class="gift-icon">{gift["icon"]}</div>
            <div class="gift-name">{html.escape(gift["giftName"])}</div>
            <div class="duration">{html.escape(gift["duration"])}</div>
            <br>
            {features}
        </div>
    </div>
    """)

    if st.button("🎁 CLAIM MY GIFT ❤️", use_container_width=True):
        try:
            send_claim_email(gift)
        except Exception:
            # Never expose SMTP credentials/configuration details to the sister.
            st.error(
                "We couldn't complete the gift claim just yet. "
                "Please try the button again in a moment. ❤️"
            )
            return

        st.session_state.claimed = True
        st.rerun()

    st.html("""
    <div class="footer">
        Made with ❤️ by your brother
    </div>
    """)

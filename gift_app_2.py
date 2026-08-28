import html
import smtplib
from datetime import datetime
from email.message import EmailMessage

import streamlit as st

from config import GIFTS
from ui import (
    apply_raksha_ui,
    render_hero,
    render_welcome,
    render_code_header,
    render_gift,
    render_claimed,
    render_footer,
)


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

    apply_raksha_ui()

    gift = GIFTS[sister_name]

    if "unlocked" not in st.session_state:
        st.session_state.unlocked = False

    if "claimed" not in st.session_state:
        st.session_state.claimed = False

    # HERO
    render_hero()

    # PERSONALIZED WELCOME
    render_welcome(sister_name)

    # CLAIMED SCREEN
    if st.session_state.claimed:
        render_claimed()
        return

    # SECRET CODE
    if not st.session_state.unlocked:

        render_code_header()

        # IMPORTANT:
        # Form prevents reruns while typing.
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

                st.error(
                    "❌ That doesn't look like your secret code. ❤️"
                )

        render_footer()
        return

    # GIFT REVEAL
    render_gift(
        gift["giftName"],
        gift["duration"],
        gift["icon"],
        gift["features"],
    )

    # CLAIM BUTTON
    if st.button(
        "🎁 CLAIM MY GIFT ❤️",
        use_container_width=True,
    ):

        try:

            send_claim_email(gift)

        except Exception:

            st.error(
                "We couldn't complete the gift claim just yet. "
                "Please try the button again in a moment. ❤️"
            )

            return

        st.session_state.claimed = True
        st.rerun()

    render_footer()
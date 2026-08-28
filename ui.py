"""
Raksha Bandhan UI Theme
-----------------------
Reusable Streamlit UI layer for the Raksha Bandhan gift apps.

Usage:
    from ui import apply_raksha_ui

    apply_raksha_ui()
"""

import streamlit as st


def apply_raksha_ui():
    """Apply the complete Raksha Bandhan visual theme."""

    st.markdown(
        """
        <style>
        /* =========================================================
           PAGE / BACKGROUND
           ========================================================= */

        .stApp {
            background:
                radial-gradient(circle at 12% 18%, rgba(255, 166, 195, 0.20), transparent 28%),
                radial-gradient(circle at 88% 22%, rgba(255, 205, 165, 0.24), transparent 30%),
                linear-gradient(135deg, #ffe4ee 0%, #fff1f5 48%, #ffe9d8 100%);
            min-height: 100vh;
            overflow-x: hidden;
        }

        /* Keep Streamlit's main content above the decorative hearts */
        .main .block-container {
            position: relative;
            z-index: 10;
            max-width: 900px;
            padding-top: 2.5rem;
            padding-bottom: 4rem;
        }

        /* =========================================================
           FLOATING HEART BACKGROUND
           ========================================================= */

        .raksha-hearts {
            position: fixed;
            inset: 0;
            width: 100%;
            height: 100%;
            pointer-events: none;
            overflow: hidden;
            z-index: 1;
        }

        .raksha-heart {
            position: absolute;
            bottom: -80px;
            display: block;
            color: #f45b87;
            opacity: 0;
            font-size: 22px;
            animation: rakshaFloat linear infinite;
            filter: drop-shadow(0 4px 8px rgba(170, 35, 85, 0.10));
        }

        .raksha-heart:nth-child(1)  { left: 5%;  font-size: 18px; animation-duration: 12s; animation-delay: 1s; }
        .raksha-heart:nth-child(2)  { left: 12%; font-size: 26px; animation-duration: 15s; animation-delay: 5s; }
        .raksha-heart:nth-child(3)  { left: 21%; font-size: 15px; animation-duration: 11s; animation-delay: 2s; }
        .raksha-heart:nth-child(4)  { left: 30%; font-size: 23px; animation-duration: 17s; animation-delay: 8s; }
        .raksha-heart:nth-child(5)  { left: 39%; font-size: 17px; animation-duration: 13s; animation-delay: 4s; }
        .raksha-heart:nth-child(6)  { left: 48%; font-size: 27px; animation-duration: 16s; animation-delay: 10s; }
        .raksha-heart:nth-child(7)  { left: 57%; font-size: 16px; animation-duration: 12s; animation-delay: 6s; }
        .raksha-heart:nth-child(8)  { left: 66%; font-size: 24px; animation-duration: 18s; animation-delay: 3s; }
        .raksha-heart:nth-child(9)  { left: 75%; font-size: 18px; animation-duration: 14s; animation-delay: 9s; }
        .raksha-heart:nth-child(10) { left: 84%; font-size: 28px; animation-duration: 17s; animation-delay: 1s; }
        .raksha-heart:nth-child(11) { left: 92%; font-size: 16px; animation-duration: 13s; animation-delay: 7s; }
        .raksha-heart:nth-child(12) { left: 96%; font-size: 21px; animation-duration: 19s; animation-delay: 12s; }

        @keyframes rakshaFloat {
            0% {
                transform: translate3d(0, 30px, 0) rotate(0deg) scale(0.75);
                opacity: 0;
            }

            10% {
                opacity: 0.28;
            }

            35% {
                transform: translate3d(18px, -30vh, 0) rotate(8deg) scale(1);
                opacity: 0.34;
            }

            65% {
                transform: translate3d(-16px, -65vh, 0) rotate(-8deg) scale(0.92);
                opacity: 0.26;
            }

            90% {
                opacity: 0.12;
            }

            100% {
                transform: translate3d(12px, -115vh, 0) rotate(12deg) scale(0.72);
                opacity: 0;
            }
        }

        /* =========================================================
           HERO
           ========================================================= */

        .raksha-hero {
            text-align: center;
            padding: 20px 12px 28px;
        }

        .raksha-thread {
            font-size: 42px;
            line-height: 1;
            margin-bottom: 15px;
            animation: threadFloat 3s ease-in-out infinite;
        }

        @keyframes threadFloat {
            0%, 100% { transform: translateY(0) rotate(-3deg); }
            50% { transform: translateY(-7px) rotate(3deg); }
        }

        .raksha-hero h1 {
            margin: 0;
            color: #7f1745;
            font-family: Georgia, "Times New Roman", serif;
            font-size: clamp(2.25rem, 6vw, 4rem);
            line-height: 1.08;
            font-weight: 700;
            letter-spacing: -1px;
        }

        .raksha-hero-heart {
            display: inline-block;
            margin-left: 8px;
            animation: heartPulse 1.7s ease-in-out infinite;
        }

        @keyframes heartPulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.16); }
        }

        .raksha-divider {
            color: #d49a38;
            font-size: 20px;
            letter-spacing: 9px;
            margin: 17px 0 10px;
        }

        .raksha-subtitle {
            color: #92516e;
            font-size: 15px;
            margin: 0 auto;
        }

        /* =========================================================
           PERSONAL WELCOME CARD
           ========================================================= */

        .raksha-welcome {
            margin: 24px auto 30px;
            padding: 34px 28px 38px;
            text-align: center;
            border-radius: 27px;
            background: rgba(255, 255, 255, 0.84);
            border: 1px solid rgba(224, 173, 190, 0.55);
            box-shadow:
                0 20px 50px rgba(137, 40, 82, 0.12),
                0 4px 16px rgba(137, 40, 82, 0.07);
            backdrop-filter: blur(10px);
        }

        .raksha-small-title {
            color: #b24973;
            font-size: 13px;
            font-weight: 700;
            letter-spacing: 1.5px;
            text-transform: uppercase;
            margin-bottom: 13px;
        }

        .raksha-welcome h2 {
            margin: 0;
            color: #7c1645;
            font-family: Georgia, "Times New Roman", serif;
            font-size: clamp(2rem, 5vw, 3rem);
            line-height: 1.1;
        }

        .raksha-welcome p {
            color: #765267;
            font-size: 16px;
            line-height: 1.7;
            margin: 20px auto 15px;
            max-width: 620px;
        }

        .raksha-gift-icon {
            font-size: 68px;
            line-height: 1;
            margin-top: 8px;
            filter: drop-shadow(0 9px 12px rgba(160, 40, 85, 0.16));
            animation: giftBounce 2.5s ease-in-out infinite;
        }

        @keyframes giftBounce {
            0%, 100% { transform: translateY(0); }
            50% { transform: translateY(-8px); }
        }

        /* =========================================================
           SECRET CODE CARD
           ========================================================= */

        .raksha-code-card {
            margin: 26px auto;
            padding: 35px 28px 30px;
            text-align: center;
            border-radius: 26px;
            background: linear-gradient(135deg, #861443, #ad1558);
            box-shadow:
                0 22px 48px rgba(126, 17, 65, 0.23),
                inset 0 1px 0 rgba(255,255,255,0.12);
        }

        .raksha-code-icon {
            font-size: 38px;
            margin-bottom: 8px;
        }

        .raksha-code-card h2 {
            color: #ffe4a8;
            font-family: Georgia, "Times New Roman", serif;
            font-size: clamp(1.8rem, 4vw, 2.45rem);
            margin: 0 0 10px;
        }

        .raksha-code-card p {
            color: rgba(255,255,255,0.94);
            font-size: 14px;
            line-height: 1.6;
            margin: 0 auto;
            max-width: 650px;
        }

        /* =========================================================
           STREAMLIT INPUT / BUTTON POLISH
           ========================================================= */

        div[data-testid="stTextInput"] input {
            border-radius: 13px !important;
            border: 1px solid rgba(171, 40, 92, 0.18) !important;
            min-height: 48px !important;
            font-size: 16px !important;
            box-shadow: 0 5px 18px rgba(127, 23, 69, 0.06) !important;
        }

        div[data-testid="stTextInput"] input:focus {
            border-color: #b21d5d !important;
            box-shadow: 0 0 0 2px rgba(178, 29, 93, 0.10) !important;
        }

        div[data-testid="stFormSubmitButton"] button,
        div.stButton > button {
            width: 100%;
            border: none !important;
            border-radius: 13px !important;
            min-height: 50px !important;
            background: linear-gradient(135deg, #ff1767, #c80c58) !important;
            color: white !important;
            font-size: 16px !important;
            font-weight: 700 !important;
            box-shadow: 0 10px 22px rgba(201, 16, 87, 0.22) !important;
            transition: transform 0.2s ease, box-shadow 0.2s ease !important;
        }

        div[data-testid="stFormSubmitButton"] button:hover,
        div.stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 14px 28px rgba(201, 16, 87, 0.28) !important;
        }

        div[data-testid="stFormSubmitButton"] button:active,
        div.stButton > button:active {
            transform: translateY(0);
        }

        /* =========================================================
           GIFT REVEAL CARD
           ========================================================= */

        .raksha-gift-card {
            margin: 30px auto;
            padding: 42px 28px;
            text-align: center;
            border-radius: 28px;
            background: rgba(255,255,255,0.90);
            border: 2px solid rgba(218, 169, 61, 0.45);
            box-shadow: 0 24px 55px rgba(131, 31, 76, 0.14);
        }

        .raksha-gift-card h2 {
            color: #7f1745;
            font-family: Georgia, "Times New Roman", serif;
            font-size: clamp(2rem, 5vw, 3rem);
            margin: 0 0 8px;
        }

        .raksha-gift-name {
            color: #a51457;
            font-family: Georgia, "Times New Roman", serif;
            font-size: clamp(2rem, 6vw, 3.4rem);
            font-weight: 700;
            margin: 15px 0 4px;
        }

        .raksha-duration {
            color: #9b7183;
            font-size: 17px;
            font-weight: 600;
            letter-spacing: 1px;
        }

        .raksha-feature {
            display: inline-block;
            margin: 18px 5px 5px;
            padding: 9px 14px;
            border-radius: 999px;
            background: #fff1f6;
            color: #8c3a5c;
            font-size: 13px;
        }

        /* =========================================================
           CLAIMED CARD
           ========================================================= */

        .raksha-claimed {
            margin: 30px auto;
            padding: 45px 28px;
            text-align: center;
            border-radius: 28px;
            background: rgba(255,255,255,0.92);
            border: 1px solid rgba(214, 157, 181, 0.55);
            box-shadow: 0 24px 55px rgba(131, 31, 76, 0.14);
        }

        .raksha-claimed-icon {
            font-size: 64px;
            animation: claimedPop 0.8s ease-out;
        }

        @keyframes claimedPop {
            0% { transform: scale(0.5); opacity: 0; }
            70% { transform: scale(1.12); }
            100% { transform: scale(1); opacity: 1; }
        }

        .raksha-claimed h2 {
            color: #7f1745;
            font-family: Georgia, "Times New Roman", serif;
            font-size: clamp(2rem, 5vw, 3rem);
            margin: 14px 0;
        }

        .raksha-claimed p {
            color: #795267;
            line-height: 1.75;
            font-size: 16px;
        }

        .raksha-check {
            display: inline-block;
            margin-top: 14px;
            padding: 10px 18px;
            border-radius: 999px;
            background: #fff1f6;
            color: #8b3c5c;
            font-weight: 700;
        }

        /* =========================================================
           FOOTER
           ========================================================= */

        .raksha-footer {
            text-align: center;
            margin: 35px 0 10px;
            color: #a46a82;
            font-size: 13px;
        }

        /* =========================================================
           MOBILE
           ========================================================= */

        @media (max-width: 640px) {
            .main .block-container {
                padding: 1.2rem 1rem 3rem;
            }

            .raksha-hero {
                padding-top: 12px;
            }

            .raksha-welcome,
            .raksha-code-card,
            .raksha-gift-card,
            .raksha-claimed {
                padding-left: 18px;
                padding-right: 18px;
                border-radius: 21px;
            }

            .raksha-heart {
                font-size: 15px !important;
            }
        }

        /* Respect users who prefer reduced motion */
        @media (prefers-reduced-motion: reduce) {
            .raksha-heart,
            .raksha-thread,
            .raksha-hero-heart,
            .raksha-gift-icon,
            .raksha-claimed-icon {
                animation: none !important;
            }
        }
        </style>

        <div class="raksha-hearts" aria-hidden="true">
            <span class="raksha-heart">♥</span>
            <span class="raksha-heart">♥</span>
            <span class="raksha-heart">♥</span>
            <span class="raksha-heart">♥</span>
            <span class="raksha-heart">♥</span>
            <span class="raksha-heart">♥</span>
            <span class="raksha-heart">♥</span>
            <span class="raksha-heart">♥</span>
            <span class="raksha-heart">♥</span>
            <span class="raksha-heart">♥</span>
            <span class="raksha-heart">♥</span>
            <span class="raksha-heart">♥</span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_hero():
    """Render the top Raksha Bandhan hero section."""
    st.markdown(
        """
        <div class="raksha-hero">
            <div class="raksha-thread">🪢</div>
            <h1>
                A Little Surprise For You
                <span class="raksha-hero-heart">❤️</span>
            </h1>
            <div class="raksha-divider">✦ ── ❀ ── ✦</div>
            <p class="raksha-subtitle">
                Because having a brother like me deserves at least one good gift. 💕
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_welcome(name: str):
    """Render the personalized welcome card."""
    st.markdown(
        f"""
        <div class="raksha-welcome">
            <div class="raksha-small-title">💕 A Special Surprise For You 💕</div>
            <h2>HEY {name.upper()}! ❤️</h2>
            <p>
                Your brother has prepared something special for you.<br>
                Something personal. Something just for you. 🎁
            </p>
            <div class="raksha-gift-icon">🎁</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_code_header():
    """Render the secret-code section header."""
    st.markdown(
        """
        <div class="raksha-code-card">
            <div class="raksha-code-icon">🔐</div>
            <h2>SECRET GIFT CODE</h2>
            <p>
                Enter the special code written inside your Raksha Bandhan
                letter to unlock your surprise. ❤️
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_gift(gift_name: str, duration: str, icon: str = "🎁", features=None):
    """Render the gift reveal card."""
    features = features or []

    feature_html = "".join(
        f'<span class="raksha-feature">{feature}</span>'
        for feature in features
    )

    st.markdown(
        f"""
        <div class="raksha-gift-card">
            <div style="font-size: 62px;">{icon}</div>
            <h2>YOUR RAKSHA BANDHAN GIFT</h2>
            <div class="raksha-gift-name">{gift_name.upper()}</div>
            <div class="raksha-duration">{duration.upper()}</div>
            <div>{feature_html}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_claimed():
    """Render the final claimed screen."""
    st.markdown(
        """
        <div class="raksha-claimed">
            <div class="raksha-claimed-icon">🎁</div>
            <h2>GIFT CLAIMED! 🎉</h2>
            <p>
                Your gift is arriving shortly ❤️
            </p>
            <p>
                ✨ Your surprise is on its way! ✨
            </p>
            <p>
                Your brother has received<br>
                your gift claim notification.
            </p>
            <div class="raksha-check">✓ Gift successfully claimed</div>
            <p style="margin-top: 24px;">
                You can safely close this page.<br><br>
                Happy Raksha Bandhan! 🪢❤️
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_footer():
    """Render the small footer."""
    st.markdown(
        """
        <div class="raksha-footer">
            Made with ❤️ by your brother
        </div>
        """,
        unsafe_allow_html=True,
    )

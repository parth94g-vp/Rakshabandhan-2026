# 🎁 Raksha Bandhan — Four Separate Gift Apps

A single GitHub repository containing four completely separate Streamlit apps for four sisters.

## Fixed mapping

| Sister | Gift | Duration | Secret code | Streamlit main file |
|---|---|---|---|---|
| Aarohi | Amazon Prime | 1 Year | `RAKHI-A1` | `app.py` |
| Riya | Netflix | 1 Year | `RAKHI-B2` | `riya.py` |
| Priya | Spotify Premium | 1 Year | `RAKHI-C3` | `priya.py` |
| Neha | YouTube Premium | 1 Year | `RAKHI-D4` | `neha.py` |

## Architecture

```text
ONE GITHUB REPOSITORY
│
├── app.py       → Aarohi
├── riya.py      → Riya
├── priya.py     → Priya
├── neha.py      → Neha
├── gift_app.py  → shared UI + Gmail SMTP logic
└── config.py    → fixed sister/gift configuration
```

Deploy the same repository four times on Streamlit Community Cloud, selecting a different **Main file path** for each deployment.

There are **no query parameters**. Each app knows its sister from its entry-point file.

## Claim flow

```text
QR code
  ↓
Individual Streamlit app
  ↓
Personalized welcome
  ↓
Secret code form
  ↓
Correct code
  ↓
Gift reveal
  ↓
CLAIM MY GIFT ❤️
  ↓
Gmail SMTP
  ↓
Your Gmail
  ↓
Gift claimed screen
```

No database is used. Claim state exists only in the current Streamlit session, as required.

## Gmail setup

Create `.streamlit/secrets.toml` locally:

```toml
[gmail]
sender_email = "YOUR_GMAIL@gmail.com"
app_password = "YOUR_16_CHARACTER_GOOGLE_APP_PASSWORD"
receiver_email = "YOUR_GMAIL@gmail.com"
```

Use a Google **App Password**, not your normal Gmail password.

Never commit `.streamlit/secrets.toml` to GitHub.

## Local setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Run each app separately:

```bash
streamlit run app.py
streamlit run riya.py
streamlit run priya.py
streamlit run neha.py
```

## Final deployment plan

Create four separate Streamlit deployments from the same GitHub repository:

```text
Deployment 1 → Main file: app.py   → Aarohi
Deployment 2 → Main file: riya.py  → Riya
Deployment 3 → Main file: priya.py → Priya
Deployment 4 → Main file: neha.py  → Neha
```

Each deployment gets its own public URL.

Only after local testing is complete should deployment happen.

## Explicitly NOT included

- Firebase
- Firestore
- FCM
- Resend
- Database
- Admin dashboard
- Admin login
- User accounts
- Query parameters
- Automatic gift activation
- Backend server
- Permanent claim database

## Testing checklist

For every sister:

- [ ] Open correct app
- [ ] Welcome screen shows correct name
- [ ] Type code without UI breaking
- [ ] Wrong code shows a simple error
- [ ] Correct code reveals the correct gift
- [ ] Claim button works
- [ ] Gmail notification arrives
- [ ] Email contains correct sister, gift, duration and timestamp
- [ ] Claimed screen appears
- [ ] Test on phone

# main_app.py - MnakaFindMe MAIN APP - CUSTOMER WEBSITE - NO ADMIN HERE
import streamlit as st
import random, string
from datetime import date

st.set_page_config(page_title="MnakaFindMe", page_icon="📍", layout="centered")

# --- LOGO - RED GREEN BLUE - NO YELLOW - SAME AS ADMIN ---
st.markdown("""
<div style="background:#000;border:2px solid #fff;border-radius:16px;padding:14px;text-align:center">
<div style="font-size:28px">📍🛒</div>
<div style="font-size:36px;font-weight:900;line-height:1"><span style="color:#ff2d2d">Mnaka</span><span style="color:#fff">Find</span><span style="color:#2196f3">Me</span></div>
<div style="color:#fff;font-size:12px;margin-top:6px">Your Local Vendor • Shop Next Door</div>
<div style="display:flex;height:6px;border-radius:10px;overflow:hidden;margin-top:10px"><div style="flex:1;background:#ff2d2d"></div><div style="flex:1;background:#00e676"></div><div style="flex:1;background:#2196f3"></div></div>
</div>
""", unsafe_allow_html=True)

# --- SESSION - 1 USER ---
if "user" not in st.session_state: st.session_state.user = None
if "token" not in st.session_state: st.session_state.token = None
if "page" not in st.session_state: st.session_state.page = "Welcome"

# --- PAYMENT PLANS - SAME AS ADMIN - Admin changes these in Admin App ---
# When we connect to same DB later, Admin changes show here automatically
if "plans" not in st.session_state:
    st.session_state.plans = [
        {"name": "30 Days Unlock", "price": 50, "days": 30, "on": True},
        {"name": "Advertise Business", "price": 100, "days": 30, "on": True},
        {"name": "7 Days Pass", "price": 20, "days": 7, "on": True},
        {"name": "90 Days - 3 Months", "price": 200, "days": 90, "on": True},
    ]
plans = st.session_state.plans

def make_token():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=20))

# --- CHECK VERIFY LINK - TAP LINK -> VERIFIED -> HOME ---
# User taps "Verify Account" in WhatsApp / Email, comes back with ?token=ABC123
query = st.query_params
token_in_link = query.get("token", "")
if token_in_link and st.session_state.token == token_in_link:
    st.balloons()
    st.success("🎉 VERIFICATION COMPLETE!")
    if st.session_state.user:
        st.session_state.user["verified"] = True
    st.session_state.page = "Home"
    st.query_params.clear()
    st.rerun()

# --- SIDEBAR - ONLY PAGES WE CREATED - NO ADMIN BUTTON - CUSTOMERS NEVER SEE ADMIN ---
with st.sidebar:
    st.markdown("### ☰ Menu — Everything We Have")
    pages = ["Welcome", "Register", "Home", "Findings", "Lost & Found", "MnakaFM", "Create Business", "My CV", "Logout"]
    # Only show pages we created - No Admin, No fake buttons
    choice = st.radio("Go to:", pages, index=pages.index(st.session_state.page) if st.session_state.page in pages else 0)
    st.session_state.page = choice
    st.divider()
    st.write("🎨 Theme")
    st.selectbox("Theme", ["Classic", "Clean", "Kasi", "Fresh"])
    if st.session_state.user:
        st.write(f"👤 {st.session_state.user.get('name','')}")
        st.write(f"✅ Verified: {st.session_state.user.get('verified', False)} | Paid: {st.session_state.user.get('paid', False)}")
    st.caption("No Admin here. Admin is separate app, only owner runs it.")

# --- HELPER - IS PAID? ---
def is_paid():
    u = st.session_state.user
    if not u: return False
    if u.get("banned"): return False
    return u.get("paid", False)

# --- WELCOME - PAYMENT PLANS SHOW HERE ---
if st.session_state.page == "Welcome":
    st.title("Find People. Pay Small. Unlock.")
    st.write("Tap Menu to see everything we have.")
    st.subheader("💳 Payment Plans — Set By Admin")
    for p in plans:
        if p["on"]:
            st.write(f"✅ **R{p['price']} — {p['name']} — {p['days']} Days**")
    st.info("🔒 LOCKED — Pay to unlock Home, Findings, Business, CV, MnakaFM. Admin approves your payment in Admin App.")
    if st.session_state.user and st.session_state.user.get("verified"):
        st.success(f"Welcome {st.session_state.user['name']} — Verified via {st.session_state.user.get('choice','')}")
        if is_paid():
            st.success("✅ PAID — All unlocked for 30 Days!")
        else:
            st.warning("⏳ WAITING — Your payment is WAITING for Admin to APPROVE. Check again soon.")
    col1, col2 = st.columns(2)
    if col1.button("➕ Register", use_container_width=True):
        st.session_state.page = "Register"; st.rerun()
    if col2.button("🏡 Go Home", use_container_width=True):
        st.session_state.page = "Home"; st.rerun()

# --- REGISTER - CHOOSE 1 WAY - WHATSAPP OR EMAIL - TAP LINK ---
elif st.session_state.page == "Register":
    st.title("➕ Register — Choose 1 Way")
    st.write("Choose 1 way ONLY — WhatsApp OR Email — Not both. Tap link, no typing code.")
    name = st.text_input("Your Name - e.g. Thabo")
    choice = st.radio("How do you want to verify?", ["📱 WhatsApp", "📧 Email"], horizontal=True)
    phone = ""; email = ""
    if choice == "📱 WhatsApp":
        phone = st.text_input("WhatsApp Number - e.g. 071 123 4567")
        st.info("We will send link ONLY to WhatsApp.")
    else:
        email = st.text_input("Email - e.g. thabo@gmail.com")
        st.info("We will send link ONLY to Email.")
    password = st.text_input("Choose Password", type="password")
    if st.button("✅ VERIFY MY ACCOUNT — Send 1 Link", use_container_width=True):
        if not name or not password or (choice=="📱 WhatsApp" and not phone) or (choice=="📧 Email" and not email):
            st.error("Fill Name + Password + Your Chosen Way")
        else:
            token = make_token()
            st.session_state.token = token
            st.session_state.user = {"name": name, "phone": phone, "email": email, "password": password, "verified": False, "paid": False, "choice": choice, "banned": False}
            link = f"https://mnakafindmeza.streamlit.app/?token={token}"
            st.success(f"✅ Link Ready! Special Code: {token} — Check {choice}")
            st.write("In HTML we tap SEND ourselves. In Streamlit with pywhatkit, Admin auto-sends. For now use DEMO link to test:")
            st.markdown(f"[👉 Verify Account — Tap To Verify]({link})")
            st.write(f"Link: {link}")
            st.info("After you tap, you go to Home. Then pay — Admin will APPROVE in Admin App.")

# --- HOME - LOCKED IF NOT PAID / NOT VERIFIED ---
elif st.session_state.page == "Home":
    if not st.session_state.user or not st.session_state.user.get("verified"):
        st.warning("🔒 Please Register + Verify first — Tap Link in WhatsApp / Email")
        if st.button("Go to Register"): st.session_state.page="Register"; st.rerun()
    elif st.session_state.user.get("banned"):
        st.error("🚫 You are BANNED — Contact Admin. You cannot enter Main App.")
    elif not is_paid():
        st.warning("⏳ WAITING — You are Verified, but NOT Paid yet. Admin must APPROVE your payment.")
        st.write("Payment Plans:")
        for p in plans:
            if p["on"]: st.write(f"R{p['price']} — {p['name']} — {p['days']} Days")
        st.write("After Admin APPROVES in Admin App, come back here — you will be unlocked.")
        if st.button("Check Again — Am I Approved?"): st.rerun()
    else:
        st.title(f"🏡 Welcome Home {st.session_state.user['name']}!")
        st.success(f"🟢 VERIFIED via {st.session_state.user.get('choice','')} + ✅ PAID — All unlocked!")
        if st.button("🔍 Findings — Search Business", use_container_width=True): st.session_state.page="Findings"; st.rerun()
        if st.button("🧳 Lost & Found", use_container_width=True): st.session_state.page="Lost & Found"; st.rerun()
        if st.button("📻 MnakaFM", use_container_width=True): st.session_state.page="MnakaFM"; st.rerun()

elif st.session_state.page == "Findings":
    if not is_paid():
        st.warning("🔒 LOCKED — Pay first. Admin must APPROVE. Go to Welcome.")
    else:
        st.title("🔍 Findings — Search Business")
        st.text_input("Search Business — e.g. Spaza, Hair, Taxi")
        st.info("Findings page — Businesses approved by Admin show here.")

elif st.session_state.page == "Lost & Found":
    if not is_paid(): st.warning("🔒 LOCKED — Pay first.")
    else:
        st.title("🧳 Lost & Found")
        st.text_input("What did you lose / find?")
        st.button("Post Lost / Found", use_container_width=True)

elif st.session_state.page == "MnakaFM":
    if not is_paid(): st.warning("🔒 LOCKED — Pay first.")
    else:
        st.title("📻 MnakaFM — Voice + Audio + Obituaries + Missing")
        st.button("🎙️ Play MnakaFM", use_container_width=True)
        st.button("📢 Add Obituary", use_container_width=True)
        st.button("🚨 Add Missing Person", use_container_width=True)

elif st.session_state.page == "Create Business":
    if not is_paid(): st.warning("🔒 LOCKED — Pay first.")
    else:
        st.title("🏪 Create Business — CONSULT / SELL / SERVICE")
        st.text_input("Business Name")
        st.selectbox("Type", ["CONSULT", "SELL", "SERVICE"])
        st.button("Save Business — Admin Must Approve Before Live", use_container_width=True)

elif st.session_state.page == "My CV":
    if not is_paid(): st.warning("🔒 LOCKED — Pay first.")
    else:
        st.title("📄 My CV — PIN Locked")
        st.text_input("Enter CV PIN", type="password")
        st.button("Unlock CV", use_container_width=True)

elif st.session_state.page == "Logout":
    st.title("🚪 Logout")
    if st.button("Logout Now", use_container_width=True):
        st.session_state.user = None; st.session_state.token = None; st.session_state.page="Welcome"; st.rerun()

st.caption("MnakaFindMe — Your Local Vendor • Shop Next Door — Customer App — Admin Is Separate")

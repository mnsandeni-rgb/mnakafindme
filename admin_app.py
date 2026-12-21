# admin_app.py - MnakaFindMe ADMIN - SEPARATE APP - ONLY OWNER - NOT FOR CUSTOMERS
import streamlit as st
from datetime import date, datetime, timedelta

st.set_page_config(page_title="MnakaFindMe ADMIN - Owner Only", page_icon="👑", layout="wide")

# --- LOGO - RED GREEN BLUE - NO YELLOW ---
st.markdown("""
<div style="background:#000;border:2px solid #fff;border-radius:16px;padding:12px;text-align:center;max-width:500px;margin:0 auto">
<div style="font-size:24px">📍🛒 👑</div>
<div style="font-size:30px;font-weight:900"><span style="color:#ff2d2d">Mnaka</span><span style="color:#fff">Find</span><span style="color:#2196f3">Me</span> <span style="color:#00e676;font-size:16px">ADMIN</span></div>
<div style="color:#fff;font-size:11px">Your Local Vendor • Shop Next Door — OWNER ONLY</div>
<div style="display:flex;height:6px;border-radius:10px;overflow:hidden;margin-top:8px"><div style="flex:1;background:#ff2d2d"></div><div style="flex:1;background:#00e676"></div><div style="flex:1;background:#2196f3"></div></div>
</div>
""", unsafe_allow_html=True)

# --- SESSION ---
if "admin_user" not in st.session_state: st.session_state.admin_user = None
if "admin_logged" not in st.session_state: st.session_state.admin_logged = False

# --- DEMO DATA - Replace with Supabase / Google Sheet later for real connection to Main App ---
if "users" not in st.session_state:
    today = str(date.today())
    st.session_state.users = [
        {"name": "Thabo", "phone": "0711234567", "email": "thabo@gmail.com", "joined": today, "paid": True, "amount": 50, "plan": "R50 - 30 Days", "date": today, "voucher": "DONE", "banned": False, "ban_reason": "", "ban_until": ""},
        {"name": "Lerato", "phone": "0821234567", "email": "lerato@gmail.com", "joined": today, "paid": True, "amount": 100, "plan": "R100 - Advertise", "date": today, "voucher": "DONE", "banned": False, "ban_reason": "", "ban_until": ""},
        {"name": "Sipho", "phone": "0731234567", "email": "sipho@gmail.com", "joined": today, "paid": False, "amount": 0, "plan": "", "date": "", "voucher": "WAITING", "banned": False, "ban_reason": "", "ban_until": ""},
        {"name": "Naledi", "phone": "0781234567", "email": "naledi@gmail.com", "joined": today, "paid": False, "amount": 0, "plan": "", "date": "", "voucher": "WAITING", "banned": False, "ban_reason": "", "ban_until": ""},
    ]
if "plans" not in st.session_state:
    st.session_state.plans = [
        {"name": "30 Days Unlock", "price": 50, "days": 30, "on": True},
        {"name": "Advertise Business", "price": 100, "days": 30, "on": True},
        {"name": "7 Days Pass", "price": 20, "days": 7, "on": True},
        {"name": "90 Days - 3 Months", "price": 200, "days": 90, "on": True},
    ]

users = st.session_state.users
plans = st.session_state.plans

# --- FIRST OWNER SETUP - ONLY ONCE ---
if st.session_state.admin_user is None:
    st.title("👑 First Owner Setup — Only You")
    st.warning("This Admin App is SEPARATE. Customers never see this. Only you set this.")
    a_name = st.text_input("Admin Username - Only You Know")
    a_pass = st.text_input("Admin Password", type="password")
    a_pin = st.text_input("Admin PIN - 4 digits", type="password")
    if st.button("👑 CREATE ADMIN — I Am The Owner", use_container_width=True):
        if a_name and a_pass and a_pin:
            st.session_state.admin_user = {"name": a_name, "password": a_pass, "pin": a_pin}
            st.session_state.admin_logged = True
            st.success(f"✅ Admin Created! Welcome Owner {a_name} — Keep this link secret!")
            st.rerun()
        else:
            st.error("Fill Name + Password + PIN")
    st.stop()

# --- ADMIN LOGIN ---
if not st.session_state.admin_logged:
    st.title("👑 Admin Login — Owner Only")
    a_name = st.text_input("Admin Username")
    a_pass = st.text_input("Admin Password", type="password")
    a_pin = st.text_input("Admin PIN", type="password")
    if st.button("🔑 Login As Owner", use_container_width=True):
        u = st.session_state.admin_user
        if a_name == u["name"] and a_pass == u["password"] and a_pin == u["pin"]:
            st.session_state.admin_logged = True; st.success("✅ Welcome Owner"); st.rerun()
        else:
            st.error("❌ Wrong — Owner Only")
    st.stop()

# --- DASHBOARD - JOINED / ACCOUNTS / PAID / MONEY ---
st.title(f"👑 Welcome Owner {st.session_state.admin_user['name']} — Admin App")
st.caption("Separate App — Customers Never See This — Changes Here Show In Main App When Connected To Same DB")

today = date.today()
week_start = today - timedelta(days=today.weekday())
month_start = today.replace(day=1)

def _d(s):
    try: return date.fromisoformat(s)
    except: return None

total_accounts = len(users)
new_today = len([u for u in users if u["joined"] == str(today)])
new_week = len([u for u in users if _d(u["joined"]) and _d(u["joined"]) >= week_start])
new_month = len([u for u in users if _d(u["joined"]) and _d(u["joined"]) >= month_start])
paid_today = len([u for u in users if u["paid"] and u["date"] == str(today)])
paid_week = len([u for u in users if u["paid"] and _d(u["date"]) and _d(u["date"]) >= week_start])
paid_month = len([u for u in users if u["paid"] and _d(u["date"]) and _d(u["date"]) >= month_start])
unpaid = len([u for u in users if not u["paid"] and not u["banned"]])
made_today = sum(u["amount"] for u in users if u["paid"] and u["date"] == str(today))
made_week = sum(u["amount"] for u in users if u["paid"] and _d(u["date"]) and _d(u["date"]) >= week_start)
made_month = sum(u["amount"] for u in users if u["paid"] and _d(u["date"]) and _d(u["date"]) >= month_start)
made_all = sum(u["amount"] for u in users if u["paid"])
banned_count = len([u for u in users if u["banned"]])

st.subheader("📊 Dashboard — Joined / Paid / Money")
c1, c2, c3, c4 = st.columns(4)
c1.metric("👥 Total Accounts", total_accounts)
c2.metric("🆕 New Today", new_today)
c3.metric("🆕 New This Week", new_week)
c4.metric("🆕 New This Month", new_month)
c1, c2, c3, c4 = st.columns(4)
c1.metric("✅ Paid Today", paid_today)
c2.metric("✅ Paid This Week", paid_week)
c3.metric("✅ Paid This Month", paid_month)
c4.metric("❌ Unpaid", unpaid)
c1, c2, c3, c4 = st.columns(4)
c1.metric("💰 Made Today", f"R{made_today}")
c2.metric("💰 Made This Week", f"R{made_week}")
c3.metric("💰 Made This Month", f"R{made_month}")
c4.metric("💰 Made All Time", f"R{made_all}")
st.write(f"🚫 Banned: {banned_count} | ✅ Paid Total: {len([u for u in users if u['paid']])}")

# --- TABS ---
tab1, tab2, tab3, tab4 = st.tabs(["📩 Approve Payments", "💳 Payment Plans", "👥 All Users", "🚫 Banned List"])

# TAB 1 - APPROVE PAYMENTS - WAITING -> APPROVE
with tab1:
    st.subheader("📩 New Voucher Sent - Check Here")
    st.write("Customer pays → WAITING → You tap APPROVE → R50 / Plan → Unlocked in Main App")
    waiting = [u for u in users if u["voucher"] == "WAITING" and not u["banned"]]
    if not waiting:
        st.success("No new vouchers. All clear ✅")
    else:
        st.warning(f"🔔 {len(waiting)} NEW VOUCHER(S) WAITING!")
        for i, u in enumerate(waiting):
            st.write(f"**{u['name']}** — {u['phone']} — {u['email']} — WAITING — 1Voucher PIN sent — Joined {u['joined']}")
            # Choose plan to approve with - uses current plans
            plan_names = [f"R{p['price']} - {p['name']} - {p['days']} Days" for p in plans if p["on"]]
            sel = st.selectbox(f"Approve {u['name']} with which plan?", plan_names, key=f"plan_{i}")
            col1, col2 = st.columns(2)
            if col1.button(f"✅ APPROVE {u['name']}", key=f"ap_{i}", use_container_width=True):
                # Find plan price/days from selection
                price = int(sel.split("R")[1].split(" ")[0])
                u["paid"] = True; u["amount"] = price; u["plan"] = sel; u["date"] = str(today); u["voucher"] = "DONE"
                st.success(f"{u['name']} APPROVED - {sel} - Unlocked in Main App"); st.rerun()
            if col2.button(f"❌ CANCEL {u['name']}", key=f"can_{i}", use_container_width=True):
                u["voucher"] = "CANCELLED"; st.error(f"{u['name']} CANCELLED"); st.rerun()

# TAB 2 - PAYMENT PLANS - A + B - CHANGE + ADD NEW
with tab2:
    st.subheader("💳 Payment Plans — You Control Price / Days / ON-OFF")
    st.write("Change here → Main App shows new price straight away when connected. Old paid users keep old price until days finish.")
    for idx, p in enumerate(plans):
        st.write(f"**Plan {idx+1}: R{p['price']} — {p['name']} — {p['days']} Days — {'🟢 ON' if p['on'] else '🔴 OFF'}**")
        col1, col2, col3, col4 = st.columns(4)
        new_price = col1.number_input("Price R", value=p["price"], min_value=0, key=f"price_{idx}")
        new_days = col2.number_input("Days", value=p["days"], min_value=1, key=f"days_{idx}")
        new_name = col3.text_input("Name", value=p["name"], key=f"name_{idx}")
        new_on = col4.checkbox("ON", value=p["on"], key=f"on_{idx}")
        c1, c2 = st.columns(2)
        if c1.button(f"💾 Save Plan {idx+1}", key=f"save_{idx}", use_container_width=True):
            p["price"] = new_price; p["days"] = new_days; p["name"] = new_name; p["on"] = new_on
            st.success(f"Saved: R{new_price} - {new_name} - {new_days} Days"); st.rerun()
        if c2.button(f"🗑️ Delete Plan {idx+1}", key=f"del_{idx}", use_container_width=True):
            plans.pop(idx); st.warning("Plan Deleted"); st.rerun()
        st.divider()
    st.subheader("➕ Add New Plan — B")
    n_name = st.text_input("New Plan Name - e.g. 14 Days Pass")
    n_price = st.number_input("New Price R", value=30, min_value=0)
    n_days = st.number_input("New Days", value=14, min_value=1)
    if st.button("➕ ADD NEW PLAN", use_container_width=True):
        if n_name:
            plans.append({"name": n_name, "price": n_price, "days": n_days, "on": True})
            st.success(f"Added: R{n_price} - {n_name} - {n_days} Days"); st.rerun()
        else:
            st.error("Fill Plan Name")

# TAB 3 - ALL USERS
with tab3:
    st.subheader("👥 All Users — Search + Block")
    search = st.text_input("Search by Name / Phone")
    for u in users:
        if search and search.lower() not in u["name"].lower() and search not in u["phone"]: continue
        status = "✅ PAID" if u["paid"] else "❌ UNPAID"
        ban = "🚫 BANNED" if u["banned"] else ""
        st.write(f"{u['name']} — {u['phone']} — {u['email']} — {status} — R{u['amount']} — {u['plan']} — {u['voucher']} — Joined {u['joined']} {ban}")
        col1, col2 = st.columns(2)
        if not u["banned"]:
            reason = col1.text_input(f"Ban reason for {u['name']}", key=f"reason_{u['phone']}", placeholder="e.g. Scam / Fake business")
            if col2.button(f"🔒 Block {u['name']}", key=f"block_{u['phone']}", use_container_width=True):
                u["banned"] = True; u["ban_reason"] = reason or "Blocked by Admin"; u["ban_until"] = "Forever"; u["paid"] = False
                st.error(f"{u['name']} BLOCKED — Locked even if paid"); st.rerun()
        else:
            if col1.button(f"🟢 Unblock {u['name']}", key=f"unblock_{u['phone']}", use_container_width=True):
                u["banned"] = False; u["ban_reason"] = ""; u["ban_until"] = ""
                st.success(f"{u['name']} UNBLOCKED — Can login again"); st.rerun()

# TAB 4 - BANNED LIST
with tab4:
    st.subheader("🚫 Banned / Burned People — Blocked List")
    banned = [u for u in users if u["banned"]]
    if not banned:
        st.success("No banned people. All clean ✅")
    else:
        st.warning(f"🚫 Banned: {len(banned)} people")
        for u in banned:
            st.write(f"**{u['name']}** — {u['phone']} — {u['email']} — Reason: {u['ban_reason']} — Until: {u['ban_until']} — Joined {u['joined']}")
            if st.button(f"🟢 Unblock {u['name']}", key=f"unban_{u['phone']}", use_container_width=True):
                u["banned"] = False; u["ban_reason"] = ""; u["ban_until"] = ""
                st.success(f"{u['name']} UNBLOCKED"); st.rerun()

st.divider()
if st.button("🚪 Admin Logout"):
    st.session_state.admin_logged = False; st.rerun()
st.caption("MnakaFindMe ADMIN — Separate App — Owner Only — Customers Never See This")

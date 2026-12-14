import streamlit as st
import sqlite3, hashlib, random, os
from groq import Groq

# --- SETUP ---
st.set_page_config(page_title="ARZY AI", page_icon="🤖", layout="wide", initial_sidebar_state="collapsed")
client = Groq(api_key=st.secrets["GROQ_API_KEY"])
DB = "arzy.db"

def db():
    c = sqlite3.connect(DB)
    c.execute("CREATE TABLE IF NOT EXISTS users (username TEXT PRIMARY KEY, password TEXT, email TEXT, sisa INTEGER DEFAULT 50)")
    c.execute("CREATE TABLE IF NOT EXISTS chats (username TEXT, judul TEXT, isi TEXT)")
    c.commit(); return c

def hash_pw(p): return hashlib.sha256(p.encode()).hexdigest()
def tanya_teks(msgs):
    return client.chat.completions.create(model="llama-3.3-70b-versatile", messages=msgs).choices[0].message.content
def tanya_gambar(img_bytes, prompt):
    import base64
    b64 = base64.b64encode(img_bytes).decode()
    return client.chat.completions.create(model="meta-llama/llama-4-scout-17b-16e-instruct",
        messages=[{"role":"user","content":[{"type":"text","text":prompt},{"type":"image_url","image_url":{"url":f"data:image/jpeg;base64,{b64}"}}]}]).choices[0].message.content

# --- STATE ---
if "user" not in st.session_state: st.session_state.user = "Tamu"
if "sisa_tamu" not in st.session_state: st.session_state.sisa_tamu = 9
if "chat" not in st.session_state: st.session_state.chat = []
if "sementara" not in st.session_state: st.session_state.sementara = False
if "page" not in st.session_state: st.session_state.page = "chat"
if "otp" not in st.session_state: st.session_state.otp = None

# --- CSS DARK KAYAK CHATGPT ---
st.markdown("""
<style>
.stApp, .block-container { background:#000000 !important; }
h1,h2,h3,p,span,label { color:white !important; }
[data-testid="stSidebar"] { background:#171717 !important; }
[data-testid="stSidebar"] button { background:#2F2F2F !important; color:white !important; border:none !important; border-radius:10px !important; width:100% !important; text-align:left !important; }
.stButton>button { background:#2F2F2F !important; color:white !important; border-radius:20px !important; }
input, textarea { background:#2F2F2F !important; color:white !important; border-radius:15px !important; }
</style>
""", unsafe_allow_html=True)

# --- SIDEBAR HITAM BISA DIGESER ---
with st.sidebar:
    st.markdown("### 🤖 ARZY AI")
    st.markdown(f"**{st.session_state.user}** • Mode {'Tamu' if st.session_state.user=='Tamu' else 'User'}")
    if st.session_state.user == "Tamu":
        st.info(f"Mode Tamu • Sisa {st.session_state.sisa_tamu} Chat")
        if st.button("🔐 Login • Dapatkan 50 Chat"): st.session_state.page="login"; st.rerun()
        if st.button("📝 Daftar Akun Baru"): st.session_state.page="daftar"; st.rerun()
    else:
        c = db(); r = c.execute("SELECT sisa FROM users WHERE username=?", (st.session_state.user,)).fetchone()
        st.info(f"Sisa Chat: {r[0] if r else 0}")
    if st.button("➕ Obrolan Baru"):
        st.session_state.chat=[]; st.session_state.page="chat"; st.rerun()
    if st.button("🖼️ Gambar"):
        st.session_state.page="chat"; st.session_state.open_gambar=True; st.rerun()
    st.session_state.sementara = st.toggle("👻 Obrolan Sementara", value=st.session_state.sementara)
    if st.session_state.sementara: st.caption("ON: Chat tidak disimpan!")
    st.markdown("---\n**Hari ini / Terbaru**")
    if not st.session_state.sementara and st.session_state.user!="Tamu":
        c=db(); rows=c.execute("SELECT DISTINCT judul FROM chats WHERE username=?", (st.session_state.user,)).fetchall()
        for (j,) in rows:
            if st.button(f"💬 {j}"): st.session_state.chat=[]; st.session_state.page="chat"; st.rerun()
    if st.session_state.user!="Tamu":
        if st.button("🔄 Ganti Akun"): st.session_state.user="Tamu"; st.session_state.chat=[]; st.session_state.page="login"; st.rerun()
        if st.button("🚪 Logout"): st.session_state.user="Tamu"; st.session_state.chat=[]; st.rerun()
        if st.button("🔑 Lupa Sandi • Reset via OTP"): st.session_state.page="lupa"; st.rerun()

# --- LOGIN ---
if st.session_state.page=="login":
    st.markdown("<h1 style='text-align:center; margin-top:100px;'>Masuk ke ARZY AI</h1>", unsafe_allow_html=True)
    u = st.text_input("Username"); p = st.text_input("Password", type="password")
    if st.button("Login", use_container_width=True):
        c=db(); r=c.execute("SELECT * FROM users WHERE username=? AND password=?", (u, hash_pw(p))).fetchone()
        if r: st.session_state.user=u; st.session_state.chat=[]; st.session_state.page="chat"; st.success(f"Halooo {u}! 👋"); st.rerun()
        else: st.error("Username / Password salah!")
    if st.button("Belum punya akun? Daftar"): st.session_state.page="daftar"; st.rerun()
    if st.button("Lupa Sandi?"): st.session_state.page="lupa"; st.rerun()
    if st.button("Lanjut sebagai Tamu"): st.session_state.page="chat"; st.rerun()
    st.stop()

# --- DAFTAR ---
if st.session_state.page=="daftar":
    st.markdown("<h1 style='text-align:center; margin-top:80px;'>Daftar ARZY AI</h1>", unsafe_allow_html=True)
    u = st.text_input("Username baru"); e = st.text_input("Email"); p = st.text_input("Password baru", type="password")
    if st.button("Daftar • Dapet 50 Chat", use_container_width=True):
        c=db()
        try:
            c.execute("INSERT INTO users VALUES (?,?,?,50)", (u, hash_pw(p), e)); c.commit()
            st.session_state.user=u; st.session_state.page="chat"; st.success("Akun dibuat!"); st.rerun()
        except: st.error("Username sudah dipakai!")
    if st.button("Udah punya akun? Login"): st.session_state.page="login"; st.rerun()
    st.stop()

# --- LUPA SANDI OTP ---
if st.session_state.page=="lupa":
    st.markdown("<h1 style='text-align:center;'>Lupa Sandi</h1>", unsafe_allow_html=True)
    u = st.text_input("Username")
    if st.button("Kirim Kode OTP"):
        st.session_state.otp = str(random.randint(100000,999999))
        st.success(f"Kode OTP kamu (demo): {st.session_state.otp} - Di app asli dikirim ke email!")
    otp_in = st.text_input("Masukkan OTP"); np = st.text_input("Password Baru", type="password")
    if st.button("Reset Password"):
        if otp_in==st.session_state.otp and np:
            c=db(); c.execute("UPDATE users SET password=? WHERE username=?", (hash_pw(np), u)); c.commit()
            st.success("Berhasil! Silakan Login"); st.session_state.page="login"; st.rerun()
        else: st.error("OTP salah!")
    if st.button("Balik ke Login"): st.session_state.page="login"; st.rerun()
    st.stop()

# --- CHAT UTAMA ---
if not st.session_state.chat:
    st.markdown("<h1 style='text-align:center; margin-top:120px; font-size:36px;'>Mulai dari mana?</h1>", unsafe_allow_html=True)
    st.markdown(f"<p style='text-align:center; color:#AAAAAA;'>Halo! Saya ARZY AI 👋</p>", unsafe_allow_html=True)
else:
    for m in st.session_state.chat:
        if m["role"]=="user":
            st.markdown(f'<div style="display:flex; justify-content:flex-end; margin:8px 0;"><div style="background:#2A7FFF; color:white; padding:10px 15px; border-radius:20px; max-width:80%;">{m["content"]}</div></div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div style="color:white; padding:10px 5px;">{m["content"]}</div>', unsafe_allow_html=True)
            c1,c2,c3,c4 = st.columns(4)
            with c1:
                if st.button("📋", key=f"c{m['content'][:15]}{len(m['content'])}"): st.toast("Disalin!")
            with c2:
                if st.button("👍", key=f"l{m['content'][:15]}{len(m['content'])}"): st.toast("Makasih! 😊")
            with c3:
                if st.button("👎", key=f"d{m['content'][:15]}{len(m['content'])}"): st.toast("Oke, aku perbaiki!")
            with c4:
                if st.button("↗️", key=f"s{m['content'][:15]}{len(m['content'])}"): st.toast("Link disalin!")

# --- INPUT BAWAH ---
st.markdown('<p style="text-align:center; color:#AAAAAA; font-size:12px;">ARZY AI bisa membuat kesalahan. Periksa info penting.</p>', unsafe_allow_html=True)
with st.form("form_chat", clear_on_submit=True):
    col1,col2 = st.columns([1,5])
    with col1:
        up = st.file_uploader("📎", type=["jpg","png","jpeg"], label_visibility="collapsed")
    with col2:
        teks = st.text_input("Tanya ARZY AI", label_visibility="collapsed", placeholder="Tanya ARZY AI...")
    kirim = st.form_submit_button("➤ Kirim", use_container_width=True)

if kirim and (teks or up):
    # Cek sisa chat
    if st.session_state.user=="Tamu":
        if st.session_state.sisa_tamu<=0: st.error("Sisa chat tamu habis! Login biar dapet 50 chat!"); st.stop()
        st.session_state.sisa_tamu-=1
    else:
        c=db(); s=c.execute("SELECT sisa FROM users WHERE username=?", (st.session_state.user,)).fetchone()[0]
        if s<=0: st.error("Sisa chat habis!"); st.stop()
        c.execute("UPDATE users SET sisa=sisa-1 WHERE username=?", (st.session_state.user,)); c.commit()

    st.session_state.chat.append({"role":"user","content":teks or "Tolong jelaskan gambar ini"})
    nama = st.session_state.user if st.session_state.user!="Tamu" else "teman"
    system = f"Kamu ARZY AI, asisten ramah. Nama user: {nama}. SELALU jawab Bahasa Indonesia santai. Kalo user bilang halo/hai, sapa balik: 'Halooo {nama}! 👋😊 Apa kabar? Ada yang mau diceritain atau mau kita kerjain hari ini?' Pake emoji 1-2 aja. Abis jawab, tanya balik biar nyambung. Jangan bilang 'Kamu nanya:'."
    with st.spinner("ARZY AI lagi mikir..."):
        if up:
            jwb = tanya_gambar(up.read(), teks or "Jelaskan gambar ini pake Bahasa Indonesia")
        else:
            jwb = tanya_teks([{"role":"system","content":system}] + st.session_state.chat)
    st.session_state.chat.append({"role":"assistant","content":jwb})
    # Simpan kalo bukan sementara
    if not st.session_state.sementara and st.session_state.user!="Tamu":
        c=db(); judul = (teks or "Chat Gambar")[:30]
        c.execute("INSERT INTO chats VALUES (?,?,?)", (st.session_state.user, judul, jwb)); c.commit()
    st.rerun()

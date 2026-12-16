# ===== ARZY-AI =====
# BY. ARZY-PROJECT
# ARZY_ANGKASA
import os
import streamlit as st
import requests
import base64
from supabase import create_client
import random

st.set_page_config(page_title="ARZY AI", page_icon="logo.png.jpeg", layout="wide", initial_sidebar_state="expanded")

GROQ_KEY = os.getenv("GROQ_KEY", "")
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
supabase = create_client(st.secrets["SUPABASE_URL"], st.secrets["SUPABASE_KEY"])

st.markdown("""
<style>
.stApp, .block-container { background-color: var(--background-color) !important; }
.block-container h1, .block-container h2, .block-container h3, .block-container p, .block-container span, .block-container label { color: var(--text-color) !important; }
.ai-text { color: var(--text-color) !important; }
[data-testid="stSidebar"] { background-color: #000000 !important; width: min(280px, 85vw) !important; min-width: 0px !important; border-radius: 0px !important; box-shadow: none !important; }
[data-testid="stSidebar"] p, [data-testid="stSidebar"] span, [data-testid="stSidebar"] label, [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 { color: white !important; }
[data-testid="stSidebar"] button { background-color: #111111 !important; color: white !important; border:1px solid #333 !important; border-radius:10px !important; }
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p { color: #888 !important; }
h1 { font-size: clamp(20px, 6vw, 28px) !important; white-space: normal !important; word-break: keep-all !important; }
.user-bubble { background:#2B7FFF !important; color:white !important; padding:12px 16px; border-radius:20px 20px 4px 20px; margin-left:25%; margin-bottom:8px; }
.ai-text { padding:10px 5px; line-height:1.6; margin-bottom:5px; }
[data-testid="stHeader"] { background: transparent !important; z-index: 1 !important; }
[data-testid="stToolbar"] { z-index: 1 !important; }
[data-testid="collapsedControl"] { position:fixed !important; top:12px !important; left:260px !important; right:auto !important; z-index:999999 !important; background:#2F2F2F !important; color:white !important; border:1px solid #555 !important; border-radius:50% !important; width:38px !important; height:38px !important; align-items:center !important; justify-content:center !important; }
section[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"] { position:absolute !important; top:12px !important; right:12px !important; left:auto !important; background:#2F2F2F !important; color:white !important; border:1px solid #555 !important; border-radius:50% !important; width:38px !important; height:38px !important; }
[data-testid="collapsedControl"] svg, [data-testid="stSidebarCollapseButton"] svg { color:white !important; width:22px !important; height:22px !important; }
@media (max-width: 768px) { [data-testid="collapsedControl"] { left:82vw !important; } }
.block-container { padding-top:60px !important; }
[data-testid="collapsedControl"] { opacity: 1 !important; visibility: visible !important; display: flex !important; }
[data-testid="stSidebarCollapseButton"] { opacity: 1 !important; visibility: visible !important; display: flex !important; }
section[data-testid="stSidebar"] > div { opacity: 1 !important; visibility: visible !important; }
[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"] { opacity: 1 !important; visibility: visible !important; display: flex !important; }

/* ===== WADAH BAWAH SATU! BIAR + & BAR LURUS KAYAK FOTO! ===== */
[data-testid="stKey-bottom_wrap"] { width: 100% !important; max-width: 100% !important; box-sizing: border-box !important; padding: 0px 10px !important; margin: 0px !important; overflow: visible !important; }
[data-testid="stKey-bottom_wrap"] [data-testid="stForm"] { width: 100% !important; max-width: 100% !important; box-sizing: border-box !important; margin: 8px 0px 0px 0px !important; }

/* ===== BAR FORM NYATU! ENTER BISA KIRIM! ===== */
[data-testid="stForm"] { background: var(--secondary-background-color) !important; border:1px solid var(--border-color) !important; border-radius:999px !important; padding:6px 6px 6px 12px !important; overflow: visible !important; }
[data-testid="stForm"] div[data-testid="stHorizontalBlock"] { gap:0px !important; padding:0px !important; margin:0px !important; flex-wrap:nowrap !important; align-items:center !important; }
[data-testid="stForm"] div[data-testid="column"] { padding:0px !important; margin:0px !important; gap:0px !important; }
[data-testid="stForm"] div[data-testid="column"]:nth-child(1) { flex:1 1 auto !important; min-width:0px !important; }
[data-testid="stForm"] div[data-testid="column"]:nth-child(2) { flex:0 0 42px !important; max-width:42px !important; min-width:42px !important; overflow: visible !important; padding-right: 2px !important; }
[data-testid="stForm"] input { background:transparent !important; color:var(--text-color) !important; border:none !important; box-shadow:none !important; font-size:16px !important; padding:0px 8px !important; margin:0px !important; }
[data-testid="stForm"] input::placeholder { color:var(--text-color) !important; opacity:0.55; }
[data-testid="stForm"] button { background:#2B7FFF !important; color:white !important; border:none !important; border-radius:50% !important; width:38px !important; height:38px !important; padding:0px !important; margin:0px !important; }

/* ===== FIX KHUSUS HP! BIAR GAK NUMPUK & GAK KEPOTONG! ===== */
@media (max-width: 768px) {
  [data-testid="stKey-bottom_wrap"] { padding: 0px 10px !important; }
  [data-testid="stForm"] { margin: 8px 0px 0px 0px !important; padding: 5px 5px 5px 12px !important; border-radius: 999px !important; display: flex !important; }
  [data-testid="stForm"] div[data-testid="stHorizontalBlock"] { display: flex !important; flex-direction: row !important; flex-wrap: nowrap !important; gap: 0px !important; width: 100% !important; align-items: center !important; }
  [data-testid="stForm"] div[data-testid="column"] { display: flex !important; align-items: center !important; flex-wrap: nowrap !important; }
  [data-testid="stForm"] div[data-testid="column"]:nth-child(1) { flex: 1 1 auto !important; width: auto !important; min-width: 0px !important; max-width: none !important; }
  [data-testid="stForm"] div[data-testid="column"]:nth-child(2) { flex: 0 0 40px !important; width: 40px !important; min-width: 40px !important; max-width: 40px !important; }
  [data-testid="stForm"] input { width: 100% !important; min-width: 0px !important; font-size: 15px !important; }
  [data-testid="stForm"] button { width: 36px !important; height: 36px !important; min-width: 36px !important; flex-shrink: 0 !important; }
  [data-testid="stPopover"] > button { padding: 4px 10px !important; }
}
</style>
""", unsafe_allow_html=True)

if "chat_count" not in st.session_state: st.session_state.chat_count = 0
if "show_register" not in st.session_state: st.session_state.show_register = False
if "show_login" not in st.session_state: st.session_state.show_login = False
if "show_lupa" not in st.session_state: st.session_state.show_lupa = False
if "profile_pic" not in st.session_state: st.session_state.profile_pic = None
if "is_guest" not in st.session_state: st.session_state.is_guest = True
if "user" not in st.session_state: st.session_state.user = "Tamu"; st.session_state.email = ""
if "otp_kode" not in st.session_state: st.session_state.otp_kode = ""
if "messages" not in st.session_state: st.session_state.messages = []
if "chat" not in st.session_state: st.session_state.chat = []
if "history" not in st.session_state: st.session_state.history = []
if "active" not in st.session_state: st.session_state.active = -1
if "file_teks" not in st.session_state: st.session_state.file_teks = ""
if "img_b64" not in st.session_state: st.session_state.img_b64 = ""
if "img_preview" not in st.session_state: st.session_state.img_preview = None
if "sementara" not in st.session_state: st.session_state.sementara = False
if "open_gambar" not in st.session_state: st.session_state.open_gambar = False
if "last_audio_id" not in st.session_state: st.session_state.last_audio_id = None
if "show_camera" not in st.session_state: st.session_state.show_camera = False
if "show_lainnya" not in st.session_state: st.session_state.show_lainnya = False
if "show_pustaka" not in st.session_state: st.session_state.show_pustaka = False

def simpan_ke_history():
    if st.session_state.sementara: return
    if not st.session_state.chat: return
    judul = st.session_state.chat[0]["content"][:30]
    if st.session_state.active >= 0 and st.session_state.active < len(st.session_state.history):
        st.session_state.history[st.session_state.active] = {"title": judul, "chat": list(st.session_state.chat)}
    else:
        st.session_state.history.insert(0, {"title": judul, "chat": list(st.session_state.chat)})
        st.session_state.active = 0

def logo_atas():
    try:
        with open("logo.png.jpeg", "rb") as f: b64 = base64.b64encode(f.read()).decode()
        st.markdown(f"""<div style="text-align:center; margin-top:30px; margin-bottom:20px;"><img src="data:image/jpeg;base64,{b64}" style="width:90px; height:90px; object-fit:contain;"><p style="font-size:28px; font-weight:800; color:#2B7FFF; margin:0;">ARZY AI</p></div>""", unsafe_allow_html=True)
    except:
        st.markdown("<div style='text-align:center; margin-top:30px;'><p style='font-size:28px; font-weight:800; color:#2B7FFF;'>ARZY AI</p></div>", unsafe_allow_html=True)

with st.sidebar:
    try:
        with open("logo.png.jpeg", "rb") as f: b64_logo = base64.b64encode(f.read()).decode()
        st.markdown(f"""<div style="display:flex; align-items:center; gap:6px; margin-bottom:18px;"><div style="width:32px; height:32px; border-radius:50%; overflow:hidden; background:white; flex-shrink:0;"><img src="data:image/jpeg;base64,{b64_logo}" style="width:32px; height:32px; object-fit:cover;"></div><span style="font-size:20px; font-weight:800; color:white; letter-spacing:-0.5px;">ARZY AI</span></div>""", unsafe_allow_html=True)
    except:
        st.markdown("<div style='display:flex; align-items:center; gap:6px; margin-bottom:18px;'><span style='font-size:20px; font-weight:800;'>✨ ARZY AI</span></div>", unsafe_allow_html=True)
    if st.button("✏️  Obrolan baru", use_container_width=True):
        st.session_state.show_login = False; st.session_state.show_register = False; st.session_state.show_lupa = False
        simpan_ke_history()
        st.session_state.chat = []; st.session_state.messages = []; st.session_state.active = -1
        st.session_state.file_teks = ""; st.session_state.img_b64 = ""; st.session_state.img_preview = None; st.session_state.show_pustaka = False; st.rerun()
    if st.button("🖼️  Gambar", use_container_width=True):
        st.session_state.open_gambar = not st.session_state.open_gambar; st.rerun()
    if st.button("📚  Pustaka", use_container_width=True):
        st.session_state.show_pustaka = not st.session_state.show_pustaka; st.rerun()
    if st.session_state.show_pustaka:
        st.caption("Semua gambar & dokumen yang pernah dikirim:")
        ada = False
        for h in st.session_state.history:
            for m in h["chat"]:
                if "img" in m and m["img"]:
                    st.markdown(f'<img src="data:image/jpeg;base64,{m["img"]}" style="width:80px; border-radius:10px; margin:2px;">', unsafe_allow_html=True); ada = True
        if not ada: st.caption("Belum ada gambar di Pustaka")
    if st.button("🧩  Plugin", use_container_width=True):
        st.toast("Plugin segera hadir! 😊")
    if st.button("•••  Lainnya", use_container_width=True):
        st.session_state.show_lainnya = not st.session_state.show_lainnya; st.rerun()
    if st.session_state.show_lainnya:
        st.session_state.sementara = st.toggle("👻 Obrolan Sementara", value=st.session_state.sementara)
        if st.session_state.sementara: st.caption("ON: Chat tidak disimpan!")
        if st.button("🔄 Ganti Akun", use_container_width=True):
            st.session_state.show_login = True; st.session_state.show_register = False; st.session_state.show_lupa = False; st.rerun()
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.user = "Tamu"; st.session_state.email = ""; st.session_state.is_guest = True
            st.session_state.profile_pic = None; st.session_state.chat_count = 0; st.session_state.chat = []; st.rerun()
        if st.button("🔑 Lupa Sandi • Reset via OTP", use_container_width=True):
            st.session_state.show_lupa = True; st.session_state.show_login = False; st.session_state.show_register = False; st.rerun()
    st.markdown("<p style='color:#888; font-size:14px; margin-top:20px;'>Terbaru</p>", unsafe_allow_html=True)
    if not st.session_state.history:
        st.caption("Belum ada riwayat")
    else:
        if st.button("🗑️ Hapus Semua Riwayat", use_container_width=True):
            st.session_state.history = []; st.session_state.chat = []; st.session_state.active = -1; st.rerun()
    for i, h in enumerate(st.session_state.history):
        c1, c2 = st.columns([5, 1])
        with c1:
            if st.button(f"🕒 {h['title']}...", key=f"open_{i}", use_container_width=True):
                st.session_state.show_login = False; st.session_state.show_register = False; st.session_state.show_lupa = False
                simpan_ke_history(); st.session_state.chat = list(h["chat"]); st.session_state.active = i; st.rerun()
        with c2:
            if st.button("🗑️", key=f"del_{i}", use_container_width=True):
                st.session_state.history.pop(i)
                if st.session_state.active == i: st.session_state.chat = []; st.session_state.active = -1
                st.rerun()
    st.markdown("---")
    if st.button("Masuk Ke Akun", use_container_width=True, type="primary"):
        st.session_state.show_login = True; st.session_state.show_register = False; st.session_state.show_lupa = False; st.rerun()

if st.session_state.show_lupa:
    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        logo_atas()
        if st.button("✖️ Kembali ke Chat", use_container_width=True):
            st.session_state.show_login = False; st.session_state.show_register = False; st.session_state.show_lupa = False; st.rerun()
        st.markdown("<p style='text-align:center;'><b>Lupa Sandi</b></p>", unsafe_allow_html=True)
        kontak = st.text_input("Email / Nomor HP", placeholder="contoh: budi@gmail.com / 0812xxxx")
        if st.button("Kirim Kode OTP", use_container_width=True):
            st.session_state.otp_kode = str(random.randint(100000, 999999))
            st.success(f"Kode OTP terkirim ke {kontak} ! (Contoh: {st.session_state.otp_kode})")
        otp_input = st.text_input("Masukkan Kode OTP", placeholder="6 digit")
        new_pass = st.text_input("Password Baru", type="password", placeholder="Minimal 8 huruf")
        st.caption("Password minimal 8 huruf")
        if st.button("Reset Password", use_container_width=True, type="primary"):
            if len(new_pass) < 8: st.error("Password baru minimal 8 huruf!")
            elif otp_input == st.session_state.otp_kode and otp_input != "":
                try: supabase.table("users").update({"password": new_pass}).eq("email", kontak).execute()
                except: pass
                st.success("Password berhasil direset! Silakan Login!")
                st.session_state.show_lupa = False; st.session_state.show_login = True; st.rerun()
            else: st.error("Kode OTP salah!")
        if st.button("Kembali"): st.session_state.show_lupa = False; st.rerun()
    st.stop()

if st.session_state.show_login:
    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        logo_atas()
        if st.button("✖️ Kembali ke Chat", use_container_width=True):
            st.session_state.show_login = False; st.session_state.show_register = False; st.session_state.show_lupa = False; st.rerun()
        st.markdown("<p style='text-align:center; font-size:22px; font-weight:700;'>Login ke Akun Kamu</p>", unsafe_allow_html=True)
        username = st.text_input("Username", placeholder="Masukkan username")
        password = st.text_input("Password", type="password", placeholder="Masukkan password")
        if st.button("Login", use_container_width=True, type="primary"):
            result = supabase.table("users").select("*").eq("username", username).eq("password", password).execute()
            if result.data:
                st.session_state.user = username
                if result.data[0].get("email"): st.session_state.email = result.data[0]["email"]
                st.session_state.is_guest = False; st.session_state.chat_count = 0; st.session_state.show_login = False
                try: supabase.table("login_logs").insert({"username": username}).execute()
                except: pass
                st.rerun()
            else: st.error("Username / Password salah! Cek RLS di Supabase udah mati belum!")
        st.markdown("<p style='text-align:center; font-size:12px; color:grey;'>Akun coba-coba: arzy / arzy123</p>", unsafe_allow_html=True)
        if st.button("Belum punya akun? Daftar"): st.session_state.show_register = True; st.session_state.show_login = False; st.rerun()
        if st.button("Lupa Sandi?"): st.session_state.show_lupa = True; st.session_state.show_login = False; st.rerun()
        if st.button("Lanjut sebagai Tamu"): st.session_state.show_login = False; st.session_state.is_guest = True; st.session_state.user = "Tamu"; st.rerun()
    st.stop()

if st.session_state.show_register:
    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        logo_atas()
        if st.button("✖️ Kembali ke Chat", use_container_width=True):
            st.session_state.show_login = False; st.session_state.show_register = False; st.session_state.show_lupa = False; st.rerun()
        st.markdown("### Daftar Akun Baru")
        new_user = st.text_input("Username Baru", placeholder="Bikin username")
        new_email = st.text_input("Email / Nomor HP", placeholder="Buat reset OTP kalo lupa sandi")
        new_pass = st.text_input("Password Baru", type="password", placeholder="Bikin password")
        st.caption("Username minimal 5 huruf • Password minimal 8 huruf")
        if st.button("Daftar Sekarang", use_container_width=True, type="primary"):
            if not new_user or not new_pass: st.error("Isi dulu username + passwordnya!")
            elif len(new_user) < 5: st.error("Username minimal 5 huruf! Contoh: arzy123, budi123")
            elif len(new_pass) < 8: st.error("Password minimal 8 huruf!")
            elif " " in new_user: st.error("Username gak boleh ada spasi!")
            else:
                try:
                    supabase.table("users").insert({"username": new_user, "password": new_pass, "email": new_email}).execute()
                    st.success("Berhasil daftar! Silahkan login!")
                    st.session_state.show_register = False; st.session_state.show_login = True; st.rerun()
                except: st.error("Username udah dipake! Coba yang lain!")
        if st.button("Kembali ke Login"): st.session_state.show_register = False; st.session_state.show_login = True; st.rerun()
    st.stop()

if st.session_state.is_guest and st.session_state.chat_count >= 10:
    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        st.markdown("<p style='text-align:center;'><b>10 Chat Gratis Kamu Abis! Login biar dapet 50 Chat!</b></p>", unsafe_allow_html=True)
        if st.button("Login Sekarang", use_container_width=True, type="primary"):
            st.session_state.show_login = True; st.session_state.show_register = False; st.rerun()
    st.stop()

def tanya_teks(pesan_list):
    models = ["openai/gpt-oss-120b", "llama-3.3-70b-versatile", "moonshotai/kimi-k2-instruct"]
    for model in models:
        try:
            bersih = [{"role": m["role"], "content": str(m["content"])} for m in pesan_list if "content" in m and str(m["content"]).strip() != ""]
            r = requests.post(GROQ_URL, headers={"Authorization": f"Bearer {GROQ_KEY}", "Content-Type": "application/json"}, json={"model": model, "messages": bersih, "temperature": 0.7}, timeout=60)
            j = r.json()
            if "choices" in j: return j["choices"][0]["message"]["content"]
        except: continue
    return "Maaf, Groq lagi error. Coba lagi sebentar ya!"

def tanya_gambar(prompt, img_b64):
    for model in ["meta-llama/llama-4-maverick-17b-128e-instruct", "meta-llama/llama-4-scout-17b-16e-instruct"]:
        try:
            payload = {"model": model, "messages": [
                {"role": "system", "content": "Kamu ARZY AI. SELALU jawab Bahasa Indonesia. Jelaskan gambar dengan detail."},
                {"role": "user", "content": [{"type": "text", "text": prompt}, {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{img_b64}"}}]}
            ], "temperature": 0.7}
            r = requests.post(GROQ_URL, headers={"Authorization": f"Bearer {GROQ_KEY}", "Content-Type": "application/json"}, json=payload, timeout=60)
            j = r.json()
            if "choices" in j: return j["choices"][0]["message"]["content"]
        except: continue
    return "Maaf, Key kamu belum bisa baca gambar. Coba ketik aja isi gambarnya!"

if not st.session_state.chat:
    st.markdown("<div style='text-align:center; margin-top:120px;'><p style='font-size:36px; font-weight:700; margin:0;'>Mulai dari mana?</p><p style='opacity:0.6; font-size:17px; margin-top:14px;'>Halo! Saya ARZY AI</p></div>", unsafe_allow_html=True)
else:
    st.markdown("## ARZY AI")

for m in st.session_state.chat:
    if m["role"] == "user":
        if "img" in m and m["img"]:
            st.markdown(f'<div style="text-align:right; margin-bottom:5px;"><img src="data:image/jpeg;base64,{m["img"]}" style="width:200px; border-radius:12px;"></div>', unsafe_allow_html=True)
        st.markdown(f'<div class="user-bubble">{m["content"]}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="ai-text">{m["content"]}</div>', unsafe_allow_html=True)

if st.session_state.img_preview is not None:
    st.image(st.session_state.img_preview, width=150, caption="Gambar siap dikirim!")

if st.session_state.open_gambar:
    st.markdown("### 🖼️ Gambar Kamu")
    if st.button("✖️ Tutup Galeri", use_container_width=True):
        st.session_state.open_gambar = False; st.rerun()
    g = st.file_uploader("Upload gambar baru", type=["png","jpg","jpeg"], key="gambar_galeri")
    if g is not None:
        st.session_state.img_b64 = base64.b64encode(g.getvalue()).decode()
        st.session_state.img_preview = g.getvalue()
        st.session_state.open_gambar = False; st.rerun()
    st.markdown("**Riwayat gambar yang pernah kamu kirim:**")
    semua_gambar = []
    for m in st.session_state.chat:
        if "img" in m and m["img"]: semua_gambar.append(m["img"])
    for h in st.session_state.history:
        for m in h["chat"]:
            if "img" in m and m["img"]: semua_gambar.append(m["img"])
    if not semua_gambar:
        st.caption("Belum ada gambar. Upload dulu di atas!")
    else:
        cols = st.columns(3)
        for idx, img_b64 in enumerate(semua_gambar):
            with cols[idx % 3]:
                st.markdown(f'<img src="data:image/jpeg;base64,{img_b64}" style="width:100%; border-radius:12px; margin-bottom:8px;">', unsafe_allow_html=True)
                if st.button("Pakai lagi", key=f"pakai_{idx}"):
                    st.session_state.img_b64 = img_b64
                    st.session_state.img_preview = base64.b64decode(img_b64)
                    st.session_state.open_gambar = False; st.rerun()

st.write("")
st.markdown('<p style="text-align:center; font-size:12px; opacity:0.6;">ARZY AI bisa membuat kesalahan. Periksa info penting.</p>', unsafe_allow_html=True)

if st.session_state.show_camera:
    foto_cam = st.camera_input("📸 Ambil Foto dari Kamera", key="cam_input")
    if foto_cam is not None:
        st.session_state.img_b64 = base64.b64encode(foto_cam.getvalue()).decode()
        st.session_state.img_preview = foto_cam.getvalue()
        st.session_state.show_camera = False; st.rerun()
    if st.button("❌ Tutup Kamera"): st.session_state.show_camera = False; st.rerun()

# ===== WADAH BAWAH SATU! BIAR LURUS KAYAK FOTO! =====
with st.container(key="bottom_wrap"):
    with st.popover("+"):
        st.markdown("**Upload**")
        st.caption("200MB per file •")
        up_gambar = st.file_uploader("🖼️ Gambar", type=["png","jpg","jpeg"], key="plus_gambar")
        up_dok = st.file_uploader("📄 Dokumen", type=["pdf","txt","docx"], key="plus_dok")
        if st.button("📸 Kamera", use_container_width=True):
            st.session_state.show_camera = True; st.rerun()
        with st.popover("🎤 Suara"):
            audio = st.audio_input("Ngomong di sini!", key="mic_input")
        if up_gambar is not None:
            st.session_state.img_b64 = base64.b64encode(up_gambar.getvalue()).decode()
            st.session_state.img_preview = up_gambar.getvalue(); st.rerun()
        if up_dok is not None:
            if up_dok.type == "application/pdf":
                import PyPDF2
                pdf = PyPDF2.PdfReader(up_dok); teks = ""
                for p in pdf.pages[:5]: teks += p.extract_text() or ""
                st.session_state.file_teks = f"Isi PDF {up_dok.name}:\n{teks[:8000]}"
            else:
                teks = up_dok.read().decode("utf-8", errors="ignore")
                st.session_state.file_teks = f"Isi dokumen {up_dok.name}:\n{teks[:8000]}"
            st.success(f"{up_dok.name} terbaca! Tinggal ketik pertanyaan!"); st.rerun()

    # ===== BAR NYATU + ENTER BISA KIRIM! =====
    with st.form(key="bar_final", clear_on_submit=True):
        col_teks, col_kirim = st.columns([6, 1])
        with col_teks:
            prompt = st.text_input("", placeholder="Kirim pesan ke ARZY AI...", label_visibility="collapsed", key="input_teks")
        with col_kirim:
            kirim = st.form_submit_button("➤", use_container_width=True)

teks_dari_mic = ""
if 'audio' in locals() and audio is not None:
    audio_id = f"{len(audio.getvalue())}-{hash(audio.getvalue()[:2000])}"
    if st.session_state.last_audio_id != audio_id:
        st.session_state.last_audio_id = audio_id
        with st.spinner("Dengerin suara kamu..."):
            try:
                r = requests.post("https://api.groq.com/openai/v1/audio/transcriptions",
                    headers={"Authorization": f"Bearer {GROQ_KEY}"},
                    files={"file": ("suara.wav", audio.getvalue())},
                    data={"model": "whisper-large-v3"}, timeout=60)
                teks_dari_mic = r.json().get("text", "")
                st.success(f"Kamu bilang: {teks_dari_mic}")
            except:
                st.error("Mic gagal! Izinkan mic di browser HP kamu dulu!")
        if teks_dari_mic:
            prompt = teks_dari_mic
            kirim = True

if kirim and (prompt or st.session_state.img_b64 or st.session_state.file_teks):
    teks_kirim = prompt if prompt else ("Tolong jelaskan gambar ini" if st.session_state.img_b64 else "Tolong jelaskan dokumen ini")
    st.session_state.chat.append({"role": "user", "content": teks_kirim, "img": st.session_state.img_b64})
    img_kirim = st.session_state.img_b64
    st.session_state.img_b64 = ""; st.session_state.img_preview = None
    with st.spinner("ARZY lagi mikir..."):
        if img_kirim:
            jawaban = tanya_gambar(teks_kirim, img_kirim)
        else:
            full = teks_kirim
            if st.session_state.file_teks: full = f"{st.session_state.file_teks}\n\nPertanyaan: {teks_kirim}"
            nama = st.session_state.user if st.session_state.user != "Tamu" else "teman"
            system = f"Kamu ARZY AI, asisten paling ramah. Nama user: {nama}. SELALU jawab Bahasa Indonesia santai. Kalo user bilang halo/hai/hi, sapa balik: 'Halooo {nama}! 👋😊 Apa kabar? Ada yang mau diceritain atau mau kita kerjain hari ini?' Pake emoji 1-2 aja. Abis jawab, tanya balik biar nyambung. Jangan bilang 'Kamu nanya:'."
            chat_bersih = [{"role": m["role"], "content": m["content"]} for m in st.session_state.chat]
            jawaban = tanya_teks([{"role": "system", "content": system}] + chat_bersih + ([{"role": "user", "content": full}] if st.session_state.file_teks else []))
    st.session_state.chat.append({"role": "assistant", "content": jawaban})
    st.session_state.chat_count += 1; st.session_state.file_teks = ""
    simpan_ke_history()
    st.rerun()

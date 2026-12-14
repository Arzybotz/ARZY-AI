import os
import streamlit as st
import requests
import base64
from supabase import create_client

st.set_page_config(page_title="ARZY AI", page_icon="logoArzyAI.png", layout="wide")

supabase = create_client(st.secrets["SUPABASE_URL"], st.secrets["SUPABASE_KEY"])

if "chat_count" not in st.session_state:
    st.session_state.chat_count = 0
if "show_register" not in st.session_state:
    st.session_state.show_register = False
if "profile_pic" not in st.session_state:
    st.session_state.profile_pic = None
if "is_guest" not in st.session_state:
    st.session_state.is_guest = False

# ===== SIDEBAR - KALO UDAH LOGIN =====
if "user" in st.session_state and not st.session_state.is_guest:
    limit = 50
    if st.session_state.profile_pic:
        st.sidebar.image(st.session_state.profile_pic, width=80)
    else:
        st.sidebar.image("logoArzyAI.png", width=80)
    st.sidebar.write(f"Halo, {st.session_state.user}! 👋")
    st.sidebar.write(f"Sisa: {limit - st.session_state.chat_count} Chat")
    foto = st.sidebar.file_uploader("Ganti Foto Profil", type=["png","jpg","jpeg"])
    if foto:
        st.session_state.profile_pic = foto
        st.rerun()
    if st.sidebar.button("Logout"):
        del st.session_state.user
        st.session_state.profile_pic = None
        st.session_state.is_guest = False
        st.rerun()
elif "user" in st.session_state and st.session_state.is_guest:
    limit = 5
    st.sidebar.write("Mode Tamu! Sisa: " + str(limit - st.session_state.chat_count))
    if st.sidebar.button("Login biar dapet 50 Chat!"):
        del st.session_state.user
        st.session_state.is_guest = False
        st.rerun()
else:
    limit = 5

# ===== HALAMAN LOGIN - LANGSUNG MUNCUL =====
if "user" not in st.session_state:
    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        st.markdown("""<div style="background:white; padding:30px; border-radius:15px; box-shadow:0 4px 20px rgba(0,0,0,0.1); text-align:center;">""", unsafe_allow_html=True)
        # LOGO AJA! GAK PAKE TULISAN ARZY AI LAGI! SOALNYA LOGO UDAH ADA TULISANNYA!
        st.image("logoArzyAI.png", width=150)
        st.markdown("<p style='text-align:center;'>Login ke Akun Kamu</p>", unsafe_allow_html=True)

        if not st.session_state.show_register:
            username = st.text_input("Username", placeholder="Masukkan username")
            password = st.text_input("Password", type="password", placeholder="Masukkan password")
            if st.button("Login", use_container_width=True, type="primary"):
                result = supabase.table("users").select("*").eq("username", username).eq("password", password).execute()
                if result.data:
                    st.session_state.user = username
                    st.session_state.is_guest = False
                    st.session_state.chat_count = 0
                    supabase.table("login_logs").insert({"username": username}).execute()
                    st.rerun()
                else:
                    st.error("Username / Password salah! Kalo belum punya akun, klik Daftar dulu!")
            st.markdown("<p style='text-align:center; font-size:12px; color:grey;'>Akun coba-coba: arzy / arzy123</p>", unsafe_allow_html=True)
            c1, c2 = st.columns(2)
            with c1:
                if st.button("Belum punya akun? Daftar"):
                    st.session_state.show_register = True
                    st.rerun()
            with c2:
                if st.button("Lanjut sebagai Tamu"):
                    st.session_state.user = "Tamu"
                    st.session_state.is_guest = True
                    st.session_state.chat_count = 0
                    st.rerun()
        else:
            st.markdown("### Daftar Akun Baru")
            st.markdown("Buat akun dulu biar bisa login!")
            new_user = st.text_input("Username Baru", placeholder="Bikin username")
            new_pass = st.text_input("Password Baru", type="password", placeholder="Bikin password")
            if st.button("Daftar Sekarang", use_container_width=True, type="primary"):
                if not new_user or not new_pass:
                    st.error("Isi dulu username + passwordnya!")
                else:
                    try:
                        supabase.table("users").insert({"username": new_user, "password": new_pass}).execute()
                        st.success("Berhasil daftar! Silahkan login!")
                        st.session_state.show_register = False
                        st.rerun()
                    except:
                        st.error("Username udah dipake! Coba yang lain!")
            if st.button("Kembali ke Login"):
                st.session_state.show_register = False
                st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)
        st.markdown("<p style='text-align:center; color:grey; font-size:12px;'>© 2024 ARZY AI • Kebijakan Privasi • Bantuan</p>", unsafe_allow_html=True)
    st.stop()
GROQ_KEY = os.getenv("GROQ_KEY", "")
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

st.set_page_config(page_title="ARZY AI", layout="wide")

def logo_bulat(size=40):
    try:
        with open("logo.png.jpeg", "rb") as f:
            b64 = base64.b64encode(f.read()).decode()
        return f'<img src="data:image/png;base64,{b64}" style="width:{size}px; height:{size}px; border-radius:50%; object-fit:cover; border:2px solid #2B7FFF;">'
    except:
        return "🔷"

st.markdown("""
<style>
    [data-testid="stSidebar"] { background-color: #1B2A6B !important; }
    [data-testid="stSidebar"] p, [data-testid="stSidebar"] h3, [data-testid="stSidebar"] span { color: white !important; }
    [data-testid="stSidebar"] button { background-color: #2A3A9E !important; color: white !important; border: 1px solid white !important; border-radius: 10px !important; }
    [data-testid="stSidebar"] button * { color: white !important; }
    .user-bubble { background: #2B7FFF; color: white; padding: 12px 16px; border-radius: 16px 16px 4px 16px; margin-left: 30%; margin-bottom: 15px; }
    .ai-row { display:flex; gap:10px; align-items:flex-start; margin-bottom:15px; }
    .ai-bubble { background: #F2F2F2; color: black; padding: 14px 16px; border-radius: 16px 16px 16px 4px; line-height: 1.6; flex:1; }
    div[data-testid="stForm"] { border: 1px solid #DDD !important; border-radius: 30px !important; padding: 8px 8px 8px 16px !important; background: white !important; }
    div[data-testid="stForm"] input { border: none !important; box-shadow: none !important; font-size: 15px !important; }
    div[data-testid="stForm"] button[kind="secondaryFormSubmit"] { background: #2B7FFF !important; color: white !important; border: none !important; border-radius: 50% !important; width: 42px !important; height: 42px !important; font-size: 18px !important; padding: 0 !important; }
    div[data-testid="stForm"] [data-testid="stFileUploader"] { border: none !important; background: transparent !important; padding: 0 !important; }
    div[data-testid="stForm"] [data-testid="stFileUploader"] section { border: none !important; background: transparent !important; padding: 0 !important; min-height: 0 !important; }
    div[data-testid="stForm"] [data-testid="stFileUploader"] button { border: none !important; background: transparent !important; color: #555 !important; }
    div[data-testid="stForm"] [data-testid="stFileUploader"] small { display: none !important; }
</style>
""", unsafe_allow_html=True)

def tanya_teks(pesan_list):
    # MODEL BARU GROQ - MODEL LAMA UDAH DIBUANG!
    models = ["openai/gpt-oss-120b", "llama-3.3-70b-versatile", "moonshotai/kimi-k2-instruct"]
    for model in models:
        try:
            bersih = [{"role": m["role"], "content": str(m["content"])} for m in pesan_list if "content" in m and str(m["content"]).strip() != ""]
            r = requests.post(GROQ_URL, headers={"Authorization": f"Bearer {GROQ_KEY}", "Content-Type": "application/json"},
                json={"model": model, "messages": bersih, "temperature": 0.7}, timeout=60)
            j = r.json()
            if "choices" in j:
                return j["choices"][0]["message"]["content"]
        except:
            continue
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
            if "choices" in j:
                return j["choices"][0]["message"]["content"]
        except:
            continue
    return "Maaf, Key kamu belum bisa baca gambar. Coba ketik aja isi gambarnya, misalnya angka dBm-nya berapa? Kalau -50 dBm itu jelek, bagus itu -15 s/d -25 dBm!"

if "chat" not in st.session_state:
    st.session_state.chat = []
if "history" not in st.session_state:
    st.session_state.history = []
if "active" not in st.session_state:
    st.session_state.active = -1
if "file_teks" not in st.session_state:
    st.session_state.file_teks = ""
if "img_b64" not in st.session_state:
    st.session_state.img_b64 = ""
if "img_preview" not in st.session_state:
    st.session_state.img_preview = None

def simpan_ke_history():
    if not st.session_state.chat:
        return
    judul = st.session_state.chat[0]["content"][:30]
    if st.session_state.active >= 0 and st.session_state.active < len(st.session_state.history):
        st.session_state.history[st.session_state.active] = {"title": judul, "chat": list(st.session_state.chat)}
    else:
        st.session_state.history.insert(0, {"title": judul, "chat": list(st.session_state.chat)})
        st.session_state.active = 0

with st.sidebar:
    st.markdown(f'<div style="display:flex; align-items:center; gap:10px;">{logo_bulat(45)}<h3 style="margin:0;">ARZY AI</h3></div>', unsafe_allow_html=True)
    st.write("")
    if st.button("➕ Chat Baru", use_container_width=True):
        simpan_ke_history()
        st.session_state.chat = []
        st.session_state.active = -1
        st.session_state.file_teks = ""
        st.session_state.img_b64 = ""
        st.session_state.img_preview = None
        st.rerun()
    st.write("Hari ini")
    if not st.session_state.history:
        st.write("Belum ada riwayat")
    for i, h in enumerate(st.session_state.history):
        c1, c2 = st.columns([4, 1])
        with c1:
            if st.button(f"{h['title']}...", key=f"open_{i}", use_container_width=True):
                simpan_ke_history()
                st.session_state.chat = list(h["chat"])
                st.session_state.active = i
                st.rerun()
        with c2:
            if st.button("🗑️", key=f"del_{i}"):
                st.session_state.history.pop(i)
                if st.session_state.active == i:
                    st.session_state.chat = []
                    st.session_state.active = -1
                st.rerun()
    st.write("---")
    st.write("🧭 Jelajah   📖 Perpustakaan   ⚙️ Pengaturan")
    st.write("Ⓚ Kamu")

st.markdown("## ARZY AI")
if not st.session_state.chat:
    st.markdown(f'<div class="ai-row">{logo_bulat(40)}<div class="ai-bubble">Halo! Saya ARZY AI, mau nanya apa hari ini?</div></div>', unsafe_allow_html=True)

for m in st.session_state.chat:
    if m["role"] == "user":
        if "img" in m and m["img"]:
            st.markdown(f'<div style="text-align:right; margin-bottom:5px;"><img src="data:image/jpeg;base64,{m["img"]}" style="width:200px; border-radius:12px;"></div>', unsafe_allow_html=True)
        st.markdown(f'<div class="user-bubble">{m["content"]}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="ai-row">{logo_bulat(40)}<div class="ai-bubble">{m["content"]}</div></div>', unsafe_allow_html=True)

if st.session_state.img_preview is not None:
    st.image(st.session_state.img_preview, width=150, caption="Gambar siap dikirim!")

st.write("")
with st.form("chat_form", clear_on_submit=True):
    col1, col2, col3 = st.columns([6, 1.2, 0.8])
    with col1:
        prompt = st.text_input("", placeholder="Kirim pesan ke ARZY AI...", label_visibility="collapsed")
    with col2:
        uploaded = st.file_uploader("📎", type=["png", "jpg", "jpeg", "pdf", "txt", "docx"], label_visibility="collapsed")
    with col3:
        kirim = st.form_submit_button("➤")

if uploaded is not None:
    if uploaded.type.startswith("image"):
        st.session_state.img_b64 = base64.b64encode(uploaded.getvalue()).decode()
        st.session_state.img_preview = uploaded.getvalue()
        st.session_state.file_teks = ""
        st.rerun()
    elif uploaded.type == "text/plain":
        teks = uploaded.read().decode("utf-8", errors="ignore")
        st.session_state.file_teks = f"Isi dokumen {uploaded.name}:\n{teks[:8000]}"
        st.session_state.img_b64 = ""
        st.session_state.img_preview = None
        st.success(f"Dokumen {uploaded.name} terbaca!")
    elif uploaded.type == "application/pdf":
        try:
            import PyPDF2
            pdf = PyPDF2.PdfReader(uploaded)
            teks = ""
            for p in pdf.pages[:5]:
                teks += p.extract_text() or ""
            st.session_state.file_teks = f"Isi PDF {uploaded.name}:\n{teks[:8000]}"
            st.session_state.img_b64 = ""
            st.session_state.img_preview = None
            st.success(f"PDF {uploaded.name} terbaca!")
        except:
            st.error("Install dulu: pip install PyPDF2")

if kirim and prompt:
    st.session_state.chat.append({"role": "user", "content": prompt, "img": st.session_state.img_b64})
    img_kirim = st.session_state.img_b64
    st.session_state.img_b64 = ""
    st.session_state.img_preview = None
    with st.spinner("ARZY lagi mikir..."):
        if img_kirim:
            jawaban = tanya_gambar(prompt, img_kirim)
        else:
            full = prompt
            if st.session_state.file_teks:
                full = f"{st.session_state.file_teks}\n\nPertanyaan: {prompt}"
            chat_bersih = [{"role": m["role"], "content": m["content"]} for m in st.session_state.chat]
            jawaban = tanya_teks([{"role": "system", "content": "Kamu ARZY AI, asisten ramah. SELALU jawab pake Bahasa Indonesia!"}] + chat_bersih + ([{"role": "user", "content": full}] if st.session_state.file_teks else []))
    st.session_state.chat.append({"role": "assistant", "content": jawaban})
    st.session_state.chat_count += 1
    st.session_state.file_teks = ""
    simpan_ke_history()
    st.rerun()

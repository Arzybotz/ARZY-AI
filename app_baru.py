import os, streamlit as st, requests, base64, random
from supabase import create_client
st.set_page_config(page_title="ARZY AI", page_icon="logo.png.jpeg", layout="wide", initial_sidebar_state="collapsed")
GROQ_KEY = os.getenv("GROQ_KEY", "")
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
supabase = create_client(st.secrets["SUPABASE_URL"], st.secrets["SUPABASE_KEY"])

st.markdown("""
<style>
.stApp, .block-container { background:#000000 !important; padding-top:10px !important; }
h1,h2,h3,p,span,label { color:white !important; }
[data-testid="stSidebar"] { background:#171717 !important; }
[data-testid="stSidebar"] button { background:transparent !important; color:white !important; border:none !important; text-align:left !important; }
[data-testid="stSidebar"] button:hover { background:#2F2F2F !important; border-radius:10px !important; }
.judul { color:white; font-size:34px; font-weight:700; text-align:center; margin-top:140px; white-space:nowrap; }
.sub { color:#AAAAAA; font-size:17px; text-align:center; margin-top:12px; }
/* INPUT BAR PIL KAYAK GAMBAR 1 */
[data-testid="stKey-bar_chat"] { background:#2F2F2F !important; border-radius:30px !important; padding:6px 8px !important; }
[data-testid="stKey-bar_chat"] [data-testid="stHorizontalBlock"] { flex-wrap:nowrap !important; display:flex !important; align-items:center !important; gap:5px !important; }
[data-testid="stKey-bar_chat"] [data-testid="column"] { min-width:0px !important; }
[data-testid="stKey-bar_chat"] input { background:transparent !important; color:white !important; border:none !important; box-shadow:none !important; font-size:16px !important; }
[data-testid="stKey-bar_chat"] button { border-radius:50% !important; border:none !important; }
[data-testid="stKey-btn_plus"] button { background:#555555 !important; color:black !important; width:42px !important; height:42px !important; font-size:20px !important; }
[data-testid="stKey-btn_kirim"] button { background:#2B7FFF !important; color:white !important; width:50px !important; height:50px !important; font-size:22px !important; }
[data-testid="stKey-mic"] [data-testid="stAudioInput"] { background:transparent !important; }
</style>
""", unsafe_allow_html=True)

if "chat_count" not in st.session_state: st.session_state.chat_count = 0
if "show_register" not in st.session_state: st.session_state.show_register = False
if "show_login" not in st.session_state: st.session_state.show_login = False
if "show_lupa" not in st.session_state: st.session_state.show_lupa = False
if "is_guest" not in st.session_state: st.session_state.is_guest = True
if "user" not in st.session_state: st.session_state.user = "Tamu"; st.session_state.email = ""
if "otp_kode" not in st.session_state: st.session_state.otp_kode = ""
if "chat" not in st.session_state: st.session_state.chat = []
if "history" not in st.session_state: st.session_state.history = [{"title":"Hapus Tanda Merah","chat":[]},{"title":"Jawab Soal Gambar","chat":[]},{"title":"Mewarnai Gambar Acuan","chat":[]},{"title":"Kartu Ucapan Ulang Tahun","chat":[]}]
if "active" not in st.session_state: st.session_state.active = -1
if "file_teks" not in st.session_state: st.session_state.file_teks = ""
if "img_b64" not in st.session_state: st.session_state.img_b64 = ""
if "img_preview" not in st.session_state: st.session_state.img_preview = None
if "sementara" not in st.session_state: st.session_state.sementara = True
if "open_gambar" not in st.session_state: st.session_state.open_gambar = False
if "last_audio_id" not in st.session_state: st.session_state.last_audio_id = None
if "show_camera" not in st.session_state: st.session_state.show_camera = False

def simpan():
    if st.session_state.sementara: return
    if not st.session_state.chat: return
    j = st.session_state.chat[0]["content"][:30]
    if st.session_state.active >= 0 and st.session_state.active < len(st.session_state.history):
        st.session_state.history[st.session_state.active] = {"title": j, "chat": list(st.session_state.chat)}
    else:
        st.session_state.history.insert(0, {"title": j, "chat": list(st.session_state.chat)}); st.session_state.active = 0

with st.sidebar:
    st.markdown("<h1 style='font-size:32px; font-weight:800;'>✨ ARZY AI</h1>", unsafe_allow_html=True)
    if st.button("✏️  Obrolan baru", use_container_width=True): simpan(); st.session_state.chat = []; st.session_state.active = -1; st.rerun()
    if st.button("🖼️  Gambar", use_container_width=True): st.session_state.open_gambar = True; st.rerun()
    if st.button("📚  Pustaka", use_container_width=True): st.toast("Pustaka: Lihat riwayat gambar!")
    if st.button("🧩  Plugin", use_container_width=True): st.toast("Plugin segera hadir! 😊")
    if st.button("•••  Lainnya", use_container_width=True): st.session_state.show_login = True; st.rerun()
    st.markdown("<p style='color:#888; font-size:14px; margin-top:20px;'>Terbaru</p>", unsafe_allow_html=True)
    for i, h in enumerate(st.session_state.history):
        if st.button(f"🕒 {h['title']}", key=f"open_{i}", use_container_width=True): st.session_state.chat = list(h["chat"]); st.session_state.active = i; st.rerun()
    st.markdown("---")
    st.markdown(f"<div style='display:flex; align-items:center; gap:10px;'><div style='background:#E53935; color:white; width:50px; height:50px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:28px; font-weight:bold;'>Z</div><div><p style='margin:0; font-weight:600;'>{st.session_state.user if st.session_state.user != 'Tamu' else 'Zyy Azza'} Gratis</p></div></div>", unsafe_allow_html=True)
    if st.button("Klaim penawaran", use_container_width=True): st.session_state.show_login = True; st.rerun()

if st.session_state.show_lupa:
    c1,c2,c3 = st.columns([1,1.2,1])
    with c2:
        st.markdown("<p style='text-align:center;'><b>Lupa Sandi</b></p>", unsafe_allow_html=True)
        kontak = st.text_input("Email / Nomor HP")
        if st.button("Kirim Kode OTP", use_container_width=True): st.session_state.otp_kode = str(random.randint(100000,999999)); st.success(f"Kode OTP: {st.session_state.otp_kode}")
        otp = st.text_input("Masukkan Kode OTP"); np = st.text_input("Password Baru", type="password")
        if st.button("Reset Password", use_container_width=True):
            if len(np) < 8: st.error("Password minimal 8 huruf!")
            elif otp == st.session_state.otp_kode and otp != "":
                try: supabase.table("users").update({"password": np}).eq("email", kontak).execute()
                except: pass
                st.success("Berhasil! Silakan Login!"); st.session_state.show_lupa = False; st.session_state.show_login = True; st.rerun()
            else: st.error("OTP salah!")
        if st.button("Kembali"): st.session_state.show_lupa = False; st.rerun()
    st.stop()
if st.session_state.show_login:
    c1,c2,c3 = st.columns([1,1.2,1])
    with c2:
        st.markdown("<p style='text-align:center;'>Login ke Akun Kamu</p>", unsafe_allow_html=True)
        u = st.text_input("Username"); p = st.text_input("Password", type="password")
        if st.button("Login", use_container_width=True):
            r = supabase.table("users").select("*").eq("username", u).eq("password", p).execute()
            if r.data: st.session_state.user = u; st.session_state.email = r.data[0].get("email",""); st.session_state.is_guest = False; st.session_state.chat_count = 0; st.session_state.show_login = False; st.rerun()
            else: st.error("Username / Password salah!")
        if st.button("Belum punya akun? Daftar"): st.session_state.show_register = True; st.session_state.show_login = False; st.rerun()
        if st.button("Lupa Sandi?"): st.session_state.show_lupa = True; st.session_state.show_login = False; st.rerun()
        if st.button("Lanjut sebagai Tamu"): st.session_state.show_login = False; st.session_state.is_guest = True; st.session_state.user = "Tamu"; st.rerun()
    st.stop()
if st.session_state.show_register:
    c1,c2,c3 = st.columns([1,1.2,1])
    with c2:
        st.markdown("### Daftar Akun Baru")
        nu = st.text_input("Username Baru"); ne = st.text_input("Email / Nomor HP"); np = st.text_input("Password Baru", type="password")
        if st.button("Daftar Sekarang", use_container_width=True):
            if len(nu) < 5: st.error("Username minimal 5 huruf!")
            elif len(np) < 8: st.error("Password minimal 8 huruf!")
            else:
                try: supabase.table("users").insert({"username": nu, "password": np, "email": ne}).execute(); st.success("Berhasil! Silakan login!"); st.session_state.show_register = False; st.session_state.show_login = True; st.rerun()
                except: st.error("Username udah dipake!")
        if st.button("Kembali ke Login"): st.session_state.show_register = False; st.session_state.show_login = True; st.rerun()
    st.stop()
if st.session_state.is_guest and st.session_state.chat_count >= 10:
    st.markdown("<p style='text-align:center;'><b>10 Chat Gratis Kamu Abis! Login biar dapet 50 Chat!</b></p>", unsafe_allow_html=True)
    if st.button("Login Sekarang", use_container_width=True): st.session_state.show_login = True; st.rerun()
    st.stop()

def tanya_teks(msgs):
    for model in ["openai/gpt-oss-120b", "llama-3.3-70b-versatile", "moonshotai/kimi-k2-instruct"]:
        try:
            b = [{"role": m["role"], "content": str(m["content"])} for m in msgs if str(m["content"]).strip() != ""]
            r = requests.post(GROQ_URL, headers={"Authorization": f"Bearer {GROQ_KEY}", "Content-Type": "application/json"}, json={"model": model, "messages": b, "temperature": 0.7}, timeout=60)
            j = r.json()
            if "choices" in j: return j["choices"][0]["message"]["content"]
        except: continue
    return "Maaf, Groq lagi error. Coba lagi ya!"
def tanya_gambar(prompt, img_b64):
    for model in ["meta-llama/llama-4-maverick-17b-128e-instruct", "meta-llama/llama-4-scout-17b-16e-instruct"]:
        try:
            payload = {"model": model, "messages": [{"role": "system", "content": "Kamu ARZY AI. SELALU jawab Bahasa Indonesia."}, {"role": "user", "content": [{"type": "text", "text": prompt}, {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{img_b64}"}}]}], "temperature": 0.7}
            r = requests.post(GROQ_URL, headers={"Authorization": f"Bearer {GROQ_KEY}", "Content-Type": "application/json"}, json=payload, timeout=60)
            j = r.json()
            if "choices" in j: return j["choices"][0]["message"]["content"]
        except: continue
    return "Maaf, Key belum bisa baca gambar!"

# ===== HEADER KAYAK GAMBAR 2 =====
ck, cn = st.columns([1, 1.3])
with ck:
    try:
        with open("logo.png.jpeg", "rb") as f: b64_logo = base64.b64encode(f.read()).decode()
        st.markdown(f"""<div style="display:flex; align-items:center; gap:8px;"><div style="width:42px; height:42px; border-radius:50%; overflow:hidden; background:white; display:flex; align-items:center; justify-content:center;"><img src="data:image/jpeg;base64,{b64_logo}" style="width:42px; height:42px; object-fit:cover;"></div><p style="font-size:16px; font-weight:700; margin:0; color:white;">ARZY AI</p></div>""", unsafe_allow_html=True)
    except: st.markdown("<p style='font-weight:700;'>✨ ARZY AI</p>", unsafe_allow_html=True)
with cn:
    st.session_state.sementara = st.toggle("👻 Obrolan Sementara", value=st.session_state.sementara, key="toggle_atas")
    st.caption("ON - Chat tidak disimpan" if st.session_state.sementara else "OFF - Chat disimpan")

if not st.session_state.chat:
    st.markdown("<div class='judul'>Mulai dari mana?</div>", unsafe_allow_html=True)
    st.markdown("<div class='sub'>Halo! Saya ARZY AI</div>", unsafe_allow_html=True)
else:
    for m in st.session_state.chat:
        if m["role"] == "user":
            if "img" in m and m["img"]: st.markdown(f'<div style="text-align:right;"><img src="data:image/jpeg;base64,{m["img"]}" style="width:200px; border-radius:12px;"></div>', unsafe_allow_html=True)
            st.markdown(f'<div style="background:#2B7FFF; color:white; padding:12px 16px; border-radius:20px 20px 4px 20px; margin-left:25%; margin-bottom:8px;">{m["content"]}</div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div style="color:white; padding:10px 5px;">{m["content"]}</div>', unsafe_allow_html=True)
            cc1,cc2,cc3,cc4 = st.columns(4)
            with cc1:
                if st.button("📋", key=f"c{m['content'][:12]}{len(m['content'])}"): st.toast("Disalin!")
            with cc2:
                if st.button("👍", key=f"l{m['content'][:12]}{len(m['content'])}"): st.toast("Makasih! 😊")
            with cc3:
                if st.button("👎", key=f"d{m['content'][:12]}{len(m['content'])}"): st.toast("Oke, aku perbaiki!")
            with cc4:
                if st.button("↗️", key=f"s{m['content'][:12]}{len(m['content'])}"): st.toast("Link disalin!")

if st.session_state.img_preview is not None: st.image(st.session_state.img_preview, width=150, caption="Gambar siap dikirim!")
if st.session_state.open_gambar:
    g = st.file_uploader("Pilih Gambar", type=["png","jpg","jpeg"], key="gambar_sidebar")
    if g is not None: st.session_state.img_b64 = base64.b64encode(g.getvalue()).decode(); st.session_state.img_preview = g.getvalue(); st.session_state.open_gambar = False; st.rerun()
if st.session_state.show_camera:
    fc = st.camera_input("📸 Ambil Foto", key="cam_input")
    if fc is not None: st.session_state.img_b64 = base64.b64encode(fc.getvalue()).decode(); st.session_state.img_preview = fc.getvalue(); st.session_state.show_camera = False; st.rerun()
    if st.button("❌ Tutup Kamera"): st.session_state.show_camera = False; st.rerun()

st.markdown("<div style='height:180px;'></div>", unsafe_allow_html=True)

# ===== INPUT BAR PIL KAYAK GAMBAR 1 =====
with st.container(key="bar_chat"):
    c1,c2,c3,c4 = st.columns([0.7, 4, 0.7, 0.8], gap="small")
    with c1:
        with st.popover("➕", use_container_width=True):
            ug = st.file_uploader("🖼️ Gambar", type=["png","jpg","jpeg"], key="plus_g")
            ud = st.file_uploader("📄 Dokumen", type=["pdf","txt","docx"], key="plus_d")
            if st.button("📸 Kamera", use_container_width=True): st.session_state.show_camera = True; st.rerun()
            if ug is not None: st.session_state.img_b64 = base64.b64encode(ug.getvalue()).decode(); st.session_state.img_preview = ug.getvalue(); st.rerun()
            if ud is not None:
                if ud.type == "application/pdf":
                    import PyPDF2; pdf = PyPDF2.PdfReader(ud); teks = ""
                    for p in pdf.pages[:5]: teks += p.extract_text() or ""
                    st.session_state.file_teks = f"Isi PDF {ud.name}:\n{teks[:8000]}"
                else: teks = ud.read().decode("utf-8", errors="ignore"); st.session_state.file_teks = f"Isi dokumen {ud.name}:\n{teks[:8000]}"
                st.success(f"{ud.name} terbaca!"); st.rerun()
    with c2: prompt = st.text_input("", placeholder="Tanya ARZY AI", label_visibility="collapsed", key="input_final")
    with c3: audio = st.audio_input("", label_visibility="collapsed", key="mic_final")
    with c4: kirim = st.button("➤", key="btn_kirim", use_container_width=True)

teks_mic = ""
if audio is not None:
    aid = f"{len(audio.getvalue())}-{hash(audio.getvalue()[:2000])}"
    if st.session_state.last_audio_id != aid:
        st.session_state.last_audio_id = aid
        with st.spinner("Dengerin suara kamu..."):
            try:
                r = requests.post("https://api.groq.com/openai/v1/audio/transcriptions", headers={"Authorization": f"Bearer {GROQ_KEY}"}, files={"file": ("suara.wav", audio.getvalue())}, data={"model": "whisper-large-v3"}, timeout=60)
                teks_mic = r.json().get("text", ""); st.success(f"Kamu bilang: {teks_mic}")
            except: st.error("Mic gagal! Izinkan mic dulu!")
        if teks_mic: prompt = teks_mic; kirim = True

if kirim and (prompt or st.session_state.img_b64 or st.session_state.file_teks):
    tk = prompt if prompt else ("Tolong jelaskan gambar ini" if st.session_state.img_b64 else "Tolong jelaskan dokumen ini")
    st.session_state.chat.append({"role": "user", "content": tk, "img": st.session_state.img_b64})
    ik = st.session_state.img_b64; st.session_state.img_b64 = ""; st.session_state.img_preview = None
    with st.spinner("ARZY lagi mikir..."):
        if ik: jwb = tanya_gambar(tk, ik)
        else:
            full = tk
            if st.session_state.file_teks: full = f"{st.session_state.file_teks}\n\nPertanyaan: {tk}"
            nama = st.session_state.user if st.session_state.user != "Tamu" else "teman"
            sys = f"Kamu ARZY AI, asisten paling ramah. Nama user: {nama}. SELALU jawab Bahasa Indonesia santai. Kalo user bilang halo/hai/hi, sapa balik: 'Halooo {nama}! 👋😊 Apa kabar? Ada yang mau diceritain atau mau kita kerjain hari ini?' Pake emoji 1-2 aja."
            cb = [{"role": m["role"], "content": m["content"]} for m in st.session_state.chat]
            jwb = tanya_teks([{"role": "system", "content": sys}] + cb + ([{"role": "user", "content": full}] if st.session_state.file_teks else []))
    st.session_state.chat.append({"role": "assistant", "content": jwb})
    st.session_state.chat_count += 1; st.session_state.file_teks = ""; simpan(); st.rerun()

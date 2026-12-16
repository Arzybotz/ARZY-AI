# ===== ARZY-AI =====
# BY. ARZY-PROJECT
# ARZY_ANGKASA
# AUTHOR @MHMD.PUTRA19
import os, streamlit as st, requests, base64, random
from supabase import create_client
st.set_page_config(page_title="ARZY AI", page_icon="logo.png.jpeg", layout="wide", initial_sidebar_state="expanded")
GROQ_KEY = os.getenv("GROQ_KEY", "")
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
supabase = create_client(st.secrets["SUPABASE_URL"], st.secrets["SUPABASE_KEY"])

# ===== SAKLAR MAINTENANCE! =====
MAINTENANCE_MODE = False

if MAINTENANCE_MODE:
    try:
        with open("logo.png.jpeg","rb") as f: b64_logo = base64.b64encode(f.read()).decode()
        logo_html = f'<img src="data:image/jpeg;base64,{b64_logo}" style="width:110px;height:110px;object-fit:cover;border-radius:50%;border:2px solid #2B7FFF;box-shadow:0 0 30px #2B7FFF;">'
    except:
        logo_html = '<div style="font-size:80px;">🤖</div>'
    try:
        with open("robot.png","rb") as f: b64_robot = base64.b64encode(f.read()).decode()
        robot_html = f'<img src="data:image/png;base64,{b64_robot}" style="width:200px;height:200px;object-fit:contain;" class="robot-img">'
    except:
        robot_html = '<div style="font-size:80px;"><span class="robot">🤖</span> <span class="gear">⚙️</span></div>'
    st.markdown(f"""
    <style>
    @keyframes muter {{ from {{ transform: rotate(0deg); }} to {{ transform: rotate(360deg); }} }}
    @keyframes ngambang {{ 0%,100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-12px); }} }}
    .gear {{ font-size: 50px; display: inline-block; animation: muter 3s linear infinite; }}
    .robot {{ font-size: 70px; display: inline-block; animation: ngambang 2s ease-in-out infinite; }}
    .robot-img {{ animation: ngambang 2s ease-in-out infinite; }}
    .block-container {{ max-width: 600px !important; margin: 0 auto !important; padding-top: 40px !important; text-align: center !important; }}
    [data-testid="stSidebar"] {{ display: none !important; }}
    [data-testid="collapsedControl"] {{ display: none !important; }}
    </style>
    <div style="text-align:center;">
        {logo_html}
        <p style="font-size:20px;font-weight:800;color:#2B7FFF;margin:10px 0 0 0;">ARZY AI</p>
        <p style="font-size:12px;opacity:0.6;margin:0;">— ARZY-PROJECT —</p>
        <div style="margin:25px 0 10px 0;">{robot_html}</div>
        <h1 style="font-size:32px;font-weight:800;margin:5px 0;">ARZY AI Lagi<br><span style="color:#2B7FFF;">Maintenance!</span></h1>
        <p style="font-size:16px;opacity:0.7;line-height:1.6;">Maaf ya! ARZY AI lagi dibenerin dulu<br>biar makin ngebut! Coba balik lagi<br>sebentar ya!</p>
        <p style="font-size:13px;opacity:0.5;margin-top:20px;">- Tim ARZY-PROJECT -</p>
    </div>
    """, unsafe_allow_html=True)
    if st.button("🔄 Cek Lagi", use_container_width=True):
        st.rerun()
    st.stop()

st.markdown("""
<style>
.stApp, .block-container { background-color: var(--background-color) !important; }
.block-container h1, .block-container h2, .block-container h3, .block-container p, .block-container span, .block-container label { color: var(--text-color) !important; }
.ai-text { color: var(--text-color) !important; }
[data-testid="stSidebar"] { background-color: #000000 !important; }
[data-testid="stSidebar"] p, [data-testid="stSidebar"] span, [data-testid="stSidebar"] label, [data-testid="stSidebar"] h1 { color: white !important; }
[data-testid="stSidebar"] button { background-color: #111111 !important; color: white !important; border:1px solid #333 !important; border-radius:10px !important; }
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p { color: #888 !important; }
[data-testid="stHeader"] { background: transparent !important; visibility: visible !important; display: block !important; }
[data-testid="collapsedControl"] { display: flex !important; visibility: visible !important; opacity: 1 !important; position: fixed !important; top: 10px !important; left: 10px !important; z-index: 999999 !important; background: var(--secondary-background-color) !important; color: var(--text-color) !important; border: 1px solid var(--border-color) !important; border-radius: 8px !important; width: 36px !important; height: 36px !important; align-items: center !important; justify-content: center !important; }
section[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"] { display: flex !important; visibility: visible !important; opacity: 1 !important; }
[data-testid="stSidebar"] div[data-testid="stHorizontalBlock"] { gap: 4px !important; flex-wrap: nowrap !important; align-items: center !important; }
[data-testid="stSidebar"] div[data-testid="stHorizontalBlock"] div[data-testid="column"]:nth-child(1) { flex: 1 1 auto !important; min-width: 0px !important; }
[data-testid="stSidebar"] div[data-testid="stHorizontalBlock"] div[data-testid="column"]:nth-child(2) { flex: 0 0 36px !important; min-width: 36px !important; max-width: 36px !important; }
[data-testid="stSidebar"] div[data-testid="stHorizontalBlock"] div[data-testid="column"]:nth-child(2) button { width: 36px !important; min-width: 36px !important; padding: 0px !important; }
h1 { font-size: clamp(20px, 6vw, 28px) !important; }
.user-bubble { background:#2B7FFF !important; color:white !important; padding:12px 16px; border-radius:20px 20px 4px 20px; margin-left:25%; margin-bottom:8px; word-break:break-word !important; }
.ai-text { padding:10px 5px; line-height:1.6; margin-bottom:5px; }
.block-container { padding-top:60px !important; padding-bottom:10px !important; max-width: 800px !important; margin: 0 auto !important; }
.stAppDeployButton, div[data-testid="stAppDeployButton"] { display:none !important; }
[data-testid="stStatusWidget"], [data-testid="stDecoration"], footer { display:none !important; }
[data-testid="stKey-bottom_wrap"] { width:100% !important; max-width: 720px !important; margin: 0 auto !important; box-sizing:border-box !important; padding:0px 10px 12px 10px !important; overflow:visible !important; display:block !important; }
[data-testid="stKey-bottom_wrap"] .disclaimer { text-align:center !important; font-size:12px !important; opacity:0.6 !important; margin-bottom:8px !important; width:100% !important; }
[data-testid="stKey-bottom_wrap"] [data-testid="stPopover"] > button {
  background: var(--secondary-background-color) !important;
  border: 1px solid var(--border-color) !important;
  color: var(--text-color) !important;
  border-radius: 10px !important;
  font-size: 18px !important;
  font-weight: 600 !important;
  padding: 4px 10px !important;
  margin: 0px 0px 10px 0px !important;
  width: 58px !important;
  height: 38px !important;
  min-width: 58px !important;
  box-shadow: none !important;
}
[data-testid="stKey-bottom_wrap"] [data-testid="stPopover"] > button::after { content: "v" !important; font-size: 10px !important; opacity: 0.7 !important; margin-left: 2px !important; }
[data-testid="stKey-bottom_wrap"] [data-testid="stForm"] { background: transparent !important; border: none !important; box-shadow: none !important; padding: 0px !important; margin: 0px !important; width: 100% !important; }

/* ===== TOMBOL BIRU DIKUNCI NYATU DI DALEM PIL! GAK BOLEH JATOH KE BAWAH! ===== */
[data-testid="stKey-bottom_wrap"] div[data-testid="stKey-bar_pill"] { background: var(--secondary-background-color) !important; border: 1px solid var(--border-color) !important; border-radius: 14px !important; padding: 6px 6px 6px 12px !important; width: 100% !important; box-sizing: border-box !important; display: flex !important; flex-direction: row !important; flex-wrap: nowrap !important; }
[data-testid="stKey-bottom_wrap"] div[data-testid="stKey-bar_pill"] > div { width: 100% !important; display: flex !important; flex-direction: row !important; flex-wrap: nowrap !important; }
[data-testid="stKey-bottom_wrap"] div[data-testid="stKey-bar_pill"] div[data-testid="stHorizontalBlock"] { display: flex !important; flex-direction: row !important; flex-wrap: nowrap !important; gap: 0px !important; width: 100% !important; align-items: center !important; background: transparent !important; border: none !important; }
[data-testid="stKey-bottom_wrap"] div[data-testid="stKey-bar_pill"] div[data-testid="column"] { flex-shrink: 1 !important; min-width: 0px !important; width: auto !important; padding:0px !important; margin:0px !important; background: transparent !important; }
[data-testid="stKey-bottom_wrap"] div[data-testid="stKey-bar_pill"] div[data-testid="column"]:nth-child(1) { flex: 1 1 auto !important; min-width: 0px !important; }
[data-testid="stKey-bottom_wrap"] div[data-testid="stKey-bar_pill"] div[data-testid="column"]:nth-child(2) { flex: 0 0 36px !important; min-width: 36px !important; max-width: 36px !important; width: 36px !important; overflow: visible !important; }
[data-testid="stKey-bottom_wrap"] div[data-testid="stKey-bar_pill"] input {
  background: transparent !important;
  border: none !important;
  color: var(--text-color) !important;
  font-size: 16px !important;
  padding: 8px 4px !important;
  height: 36px !important;
  box-shadow: none !important;
  width: 100% !important;
}
div[data-testid="stFormSubmitButton"] > button {
  background: #2B7FFF !important;
  background-color: #2B7FFF !important;
  color: white !important;
  border: none !important;
  border-radius: 50% !important;
  width: 34px !important;
  height: 34px !important;
  min-width: 34px !important;
  max-width: 34px !important;
  font-size: 16px !important;
  padding: 0px !important;
  display: flex !important;
  visibility: visible !important;
  opacity: 1 !important;
  align-items: center !important;
  justify-content: center !important;
}
div[data-testid="stFormSubmitButton"] > button p { color: white !important; font-size: 16px !important; }
[data-theme="light"] [data-testid="stKey-bottom_wrap"] [data-testid="stPopover"] > button { background: #F0F0F0 !important; border-color: #E0E0E0 !important; color: black !important; }
[data-theme="light"] [data-testid="stKey-bottom_wrap"] div[data-testid="stKey-bar_pill"] { background: #F0F0F0 !important; border-color: #E0E0E0 !important; }
[data-theme="light"] [data-testid="stKey-bottom_wrap"] div[data-testid="stKey-bar_pill"] input { color: black !important; }
[data-theme="light"] div[data-testid="stFormSubmitButton"] > button { background: #2B7FFF !important; background-color: #2B7FFF !important; }
[data-theme="dark"] [data-testid="stKey-bottom_wrap"] [data-testid="stPopover"] > button { background: #262730 !important; border-color: #3A3A3A !important; color: white !important; }
[data-theme="dark"] [data-testid="stKey-bottom_wrap"] div[data-testid="stKey-bar_pill"] { background: #262730 !important; border-color: #3A3A3A !important; }
[data-theme="dark"] [data-testid="stKey-bottom_wrap"] div[data-testid="stKey-bar_pill"] input { color: white !important; }
[data-theme="dark"] div[data-testid="stFormSubmitButton"] > button { background: #4D9FFF !important; background-color: #4D9FFF !important; }
@media (max-width: 768px) {
  .block-container { max-width: 100% !important; }
  [data-testid="stKey-bottom_wrap"] { max-width: 100% !important; padding: 0px 8px 10px 8px !important; }
  [data-testid="stKey-bottom_wrap"] div[data-testid="stKey-bar_pill"] div[data-testid="stHorizontalBlock"] { flex-direction: row !important; flex-wrap: nowrap !important; }
}
</style>
""", unsafe_allow_html=True)

for k,v in {"chat_count":0,"show_register":False,"show_login":False,"show_lupa":False,"is_guest":True,"user":"Tamu","email":"","otp_kode":"","chat":[],"history":[],"active":-1,"sementara":False,"open_gambar":False,"show_camera":False,"show_lainnya":False,"show_pustaka":False,"attachments":[],"up_nonce":0}.items():
    if k not in st.session_state: st.session_state[k]=v

_uniq=[]; _seen=set()
for _a in st.session_state.attachments:
    _sig=(_a.get("type"), _a.get("nama"))
    if _sig not in _seen:
        _seen.add(_sig); _uniq.append(_a)
st.session_state.attachments=_uniq

def simpan_ke_history():
    if st.session_state.sementara or not st.session_state.chat: return
    judul = st.session_state.chat[0]["content"][:30]
    if 0 <= st.session_state.active < len(st.session_state.history):
        st.session_state.history[st.session_state.active] = {"title": judul, "chat": list(st.session_state.chat)}
    else:
        st.session_state.history.insert(0, {"title": judul, "chat": list(st.session_state.chat)}); st.session_state.active=0

def logo_atas():
    try:
        with open("logo.png.jpeg","rb") as f: b64=base64.b64encode(f.read()).decode()
        st.markdown(f"""<div style="text-align:center;margin-top:30px;margin-bottom:20px;"><img src="data:image/jpeg;base64,{b64}" style="width:90px;height:90px;object-fit:contain;"><p style="font-size:28px;font-weight:800;color:#2B7FFF;margin:0;">ARZY AI</p></div>""", unsafe_allow_html=True)
    except: st.markdown("<div style='text-align:center;margin-top:30px;'><p style='font-size:28px;font-weight:800;color:#2B7FFF;'>ARZY AI</p></div>", unsafe_allow_html=True)

with st.sidebar:
    try:
        with open("logo.png.jpeg","rb") as f: b64_logo=base64.b64encode(f.read()).decode()
        st.markdown(f"""<div style="display:flex;align-items:center;gap:6px;margin-bottom:18px;"><div style="width:32px;height:32px;border-radius:50%;overflow:hidden;background:white;"><img src="data:image/jpeg;base64,{b64_logo}" style="width:32px;height:32px;object-fit:cover;"></div><span style="font-size:20px;font-weight:800;color:white;">ARZY AI</span></div>""", unsafe_allow_html=True)
    except: st.markdown("**✨ ARZY AI**")
    if st.button("✏️  Obrolan baru", use_container_width=True):
        simpan_ke_history(); st.session_state.chat=[]; st.session_state.active=-1; st.session_state.attachments=[]; st.rerun()
    if st.button("🖼️  Gambar", use_container_width=True): st.session_state.open_gambar=not st.session_state.open_gambar; st.rerun()
    if st.button("📚  Pustaka", use_container_width=True): st.session_state.show_pustaka=not st.session_state.show_pustaka; st.rerun()
    if st.session_state.show_pustaka:
        st.caption("Semua gambar & dokumen yang pernah dikirim:")
        ada=False
        for h in st.session_state.history:
            for m in h["chat"]:
                for a in m.get("attachments",[]):
                    if a["type"]=="gambar": st.markdown(f'<img src="data:image/jpeg;base64,{a["b64"]}" style="width:80px;border-radius:10px;">', unsafe_allow_html=True); ada=True
        if not ada: st.caption("Belum ada gambar di Pustaka")
    if st.button("🧩  Plugin", use_container_width=True): st.toast("Plugin segera hadir! 😊")
    if st.button("•••  Lainnya", use_container_width=True): st.session_state.show_lainnya=not st.session_state.show_lainnya; st.rerun()
    if st.session_state.show_lainnya:
        st.session_state.sementara=st.toggle("👻 Obrolan Sementara", value=st.session_state.sementara)
        if st.button("🔄 Ganti Akun", use_container_width=True): st.session_state.show_login=True; st.session_state.show_register=False; st.session_state.show_lupa=False; st.rerun()
        if st.button("🚪 Logout", use_container_width=True): st.session_state.user="Tamu"; st.session_state.email=""; st.session_state.is_guest=True; st.session_state.chat_count=0; st.session_state.chat=[]; st.rerun()
        if st.button("🔑 Lupa Sandi • Reset via OTP", use_container_width=True): st.session_state.show_lupa=True; st.session_state.show_login=False; st.session_state.show_register=False; st.rerun()
    st.markdown("<p style='color:#888;font-size:14px;margin-top:20px;'>Terbaru</p>", unsafe_allow_html=True)
    if not st.session_state.history: st.caption("Belum ada riwayat")
    else:
        if st.button("🗑️ Hapus Semua Riwayat", use_container_width=True): st.session_state.history=[]; st.session_state.chat=[]; st.session_state.active=-1; st.rerun()
    for i,h in enumerate(st.session_state.history):
        c1,c2=st.columns([5,1])
        with c1:
            if st.button(f"🕒 {h['title']}...", key=f"open_{i}", use_container_width=True): simpan_ke_history(); st.session_state.chat=list(h["chat"]); st.session_state.active=i; st.rerun()
        with c2:
            if st.button("🗑️", key=f"del_{i}", use_container_width=True):
                st.session_state.history.pop(i)
                if st.session_state.active==i: st.session_state.chat=[]; st.session_state.active=-1
                st.rerun()
    st.markdown("---")
    if st.button("Masuk Ke Akun", use_container_width=True, type="primary"): st.session_state.show_login=True; st.session_state.show_register=False; st.session_state.show_lupa=False; st.rerun()

if st.session_state.show_lupa:
    _,c2,_=st.columns([1,1.2,1])
    with c2:
        logo_atas()
        if st.button("✖️ Kembali ke Chat", use_container_width=True): st.session_state.show_lupa=False; st.session_state.show_login=False; st.session_state.show_register=False; st.rerun()
        st.markdown("<p style='text-align:center;'><b>Lupa Sandi</b></p>", unsafe_allow_html=True)
        kontak=st.text_input("Email / Nomor HP", placeholder="contoh: budi@gmail.com / 0812xxxx")
        if st.button("Kirim Kode OTP", use_container_width=True):
            st.session_state.otp_kode=str(random.randint(100000,999999)); st.success(f"Kode OTP terkirim ke {kontak} ! (Contoh: {st.session_state.otp_kode})")
        otp_input=st.text_input("Masukkan Kode OTP", placeholder="6 digit")
        new_pass=st.text_input("Password Baru", type="password", placeholder="Minimal 8 huruf")
        if st.button("Reset Password", use_container_width=True, type="primary"):
            if len(new_pass)<8: st.error("Password baru minimal 8 huruf!")
            elif otp_input==st.session_state.otp_kode and otp_input!="":
                try: supabase.table("users").update({"password":new_pass}).eq("email",kontak).execute()
                except: pass
                st.success("Password berhasil direset! Silakan Login!"); st.session_state.show_lupa=False; st.session_state.show_login=True; st.rerun()
            else: st.error("Kode OTP salah!")
    st.stop()

if st.session_state.show_login:
    _,c2,_=st.columns([1,1.2,1])
    with c2:
        logo_atas()
        if st.button("✖️ Kembali ke Chat", use_container_width=True): st.session_state.show_login=False; st.rerun()
        st.markdown("<p style='text-align:center;font-size:22px;font-weight:700;'>Login ke Akun Kamu</p>", unsafe_allow_html=True)
        username=st.text_input("Username", placeholder="Masukkan username")
        password=st.text_input("Password", type="password", placeholder="Masukkan password")
        if st.button("Login", use_container_width=True, type="primary"):
            result=supabase.table("users").select("*").eq("username",username).eq("password",password).execute()
            if result.data:
                st.session_state.user=username
                if result.data[0].get("email"): st.session_state.email=result.data[0]["email"]
                st.session_state.is_guest=False; st.session_state.chat_count=0; st.session_state.show_login=False
                try: supabase.table("login_logs").insert({"username":username}).execute()
                except: pass
                st.rerun()
            else: st.error("Username / Password salah!")
        if st.button("Belum punya akun? Daftar"): st.session_state.show_register=True; st.session_state.show_login=False; st.rerun()
        if st.button("Lupa Sandi?"): st.session_state.show_lupa=True; st.session_state.show_login=False; st.rerun()
        if st.button("Lanjut sebagai Tamu"): st.session_state.show_login=False; st.session_state.is_guest=True; st.session_state.user="Tamu"; st.rerun()
    st.stop()

if st.session_state.show_register:
    _,c2,_=st.columns([1,1.2,1])
    with c2:
        logo_atas()
        if st.button("✖️ Kembali ke Chat", use_container_width=True): st.session_state.show_register=False; st.rerun()
        st.markdown("### Daftar Akun Baru")
        new_user=st.text_input("Username Baru", placeholder="Bikin username")
        new_email=st.text_input("Email / Nomor HP", placeholder="Buat reset OTP kalo lupa sandi")
        new_pass=st.text_input("Password Baru", type="password", placeholder="Bikin password")
        st.caption("Username minimal 5 huruf • Password minimal 8 huruf")
        if st.button("Daftar Sekarang", use_container_width=True, type="primary"):
            if not new_user or not new_pass: st.error("Isi dulu username + passwordnya!")
            elif len(new_user)<5: st.error("Username minimal 5 huruf!")
            elif len(new_pass)<8: st.error("Password minimal 8 huruf!")
            elif " " in new_user: st.error("Username gak boleh ada spasi!")
            else:
                try:
                    supabase.table("users").insert({"username":new_user,"password":new_pass,"email":new_email}).execute()
                    st.success("Berhasil daftar! Silahkan login!"); st.session_state.show_register=False; st.session_state.show_login=True; st.rerun()
                except: st.error("Username udah dipake! Coba yang lain!")
        if st.button("Kembali ke Login"): st.session_state.show_register=False; st.session_state.show_login=True; st.rerun()
    st.stop()

if st.session_state.is_guest and st.session_state.chat_count>=10:
    _,c2,_=st.columns([1,1.2,1])
    with c2:
        st.markdown("<p style='text-align:center;'><b>10 Chat Gratis Kamu Abis! Login biar dapet 50 Chat!</b></p>", unsafe_allow_html=True)
        if st.button("Login Sekarang", use_container_width=True, type="primary"): st.session_state.show_login=True; st.rerun()
    st.stop()

def tanya_teks(pesan_list):
    for model in ["openai/gpt-oss-120b","llama-3.3-70b-versatile","moonshotai/kimi-k2-instruct"]:
        try:
            bersih=[{"role":m["role"],"content":str(m["content"])} for m in pesan_list if "content" in m and str(m["content"]).strip()!=""]
            r=requests.post(GROQ_URL, headers={"Authorization":f"Bearer {GROQ_KEY}","Content-Type":"application/json"}, json={"model":model,"messages":bersih,"temperature":0.7}, timeout=60)
            j=r.json()
            if "choices" in j: return j["choices"][0]["message"]["content"]
        except: continue
    return "Maaf, Groq lagi error. Coba lagi sebentar ya!"

def tanya_gambar(prompt, img_b64):
    for model in ["meta-llama/llama-4-maverick-17b-128e-instruct","meta-llama/llama-4-scout-17b-16e-instruct"]:
        try:
            payload={"model":model,"messages":[{"role":"system","content":"Kamu ARZY AI. SELALU jawab Bahasa Indonesia. Jelaskan gambar dengan detail."},{"role":"user","content":[{"type":"text","text":prompt},{"type":"image_url","image_url":{"url":f"data:image/jpeg;base64,{img_b64}"}}]}],"temperature":0.7}
            r=requests.post(GROQ_URL, headers={"Authorization":f"Bearer {GROQ_KEY}","Content-Type":"application/json"}, json=payload, timeout=60)
            j=r.json()
            if "choices" in j: return j["choices"][0]["message"]["content"]
        except: continue
    return "Maaf, Key kamu belum bisa baca gambar."

if not st.session_state.chat:
    st.markdown("<div style='text-align:center;margin-top:120px;'><p style='font-size:36px;font-weight:700;margin:0;'>Mulai dari mana?</p><p style='opacity:0.6;font-size:17px;margin-top:14px;'>Halo! Saya ARZY AI</p></div>", unsafe_allow_html=True)
else: st.markdown("## ARZY AI")

for m in st.session_state.chat:
    if m["role"]=="user":
        for a in m.get("attachments",[]):
            if a["type"]=="gambar": st.markdown(f'<div style="text-align:right;"><img src="data:image/jpeg;base64,{a["b64"]}" style="width:200px;border-radius:12px;margin-bottom:5px;"></div>', unsafe_allow_html=True)
            elif a["type"]=="file": st.markdown(f'<div style="text-align:right;margin-bottom:5px;"><span style="background:#333;color:white;padding:8px 12px;border-radius:12px;display:inline-block;max-width:85%;word-break:break-word;text-align:left;">📄 {a["nama"]}</span></div>', unsafe_allow_html=True)
            elif a["type"]=="vn": st.markdown(f'<div style="text-align:right;margin-bottom:5px;"><span style="background:#333;color:white;padding:8px 12px;border-radius:12px;display:inline-block;">🎤 {a["teks"]}</span></div>', unsafe_allow_html=True)
        st.markdown(f'<div class="user-bubble">{m["content"]}</div>', unsafe_allow_html=True)
    else: st.markdown(f'<div class="ai-text">{m["content"]}</div>', unsafe_allow_html=True)

if st.session_state.open_gambar:
    st.markdown("### 🖼️ Gambar Kamu")
    if st.button("✖️ Tutup Galeri", use_container_width=True): st.session_state.open_gambar=False; st.rerun()
    g=st.file_uploader("Upload gambar baru", type=["png","jpg","jpeg"], key="gambar_galeri")
    if g is not None:
        if not any(a.get("nama")==g.name for a in st.session_state.attachments):
            st.session_state.attachments.append({"type":"gambar","nama":g.name,"b64":base64.b64encode(g.getvalue()).decode()})
        st.session_state.open_gambar=False; st.rerun()

if st.session_state.show_camera:
    foto_cam=st.camera_input("📸 Ambil Foto dari Kamera", key="cam_input")
    if foto_cam is not None:
        if not any(a.get("nama")=="foto-kamera.jpg" for a in st.session_state.attachments):
            st.session_state.attachments.append({"type":"gambar","nama":"foto-kamera.jpg","b64":base64.b64encode(foto_cam.getvalue()).decode()})
        st.session_state.show_camera=False; st.rerun()
    if st.button("❌ Tutup Kamera"): st.session_state.show_camera=False; st.rerun()

for idx, a in enumerate(list(st.session_state.attachments)):
    c1,c2=st.columns([6,1])
    with c1:
        if a["type"]=="file": st.markdown(f"""<div style="background:var(--secondary-background-color);border:1px solid var(--border-color);border-radius:14px;padding:10px 12px;margin-bottom:6px;">📄 <b>{a["nama"]}</b> • Siap dikirim!</div>""", unsafe_allow_html=True)
        elif a["type"]=="gambar": st.markdown(f"""<div style="background:var(--secondary-background-color);border:1px solid var(--border-color);border-radius:14px;padding:10px 12px;margin-bottom:6px;">🖼️ <b>{a["nama"]}</b> • Siap dikirim!</div>""", unsafe_allow_html=True)
        elif a["type"]=="vn": st.markdown(f"""<div style="background:var(--secondary-background-color);border:1px solid var(--border-color);border-radius:14px;padding:10px 12px;margin-bottom:6px;">🎤 <b>{a["teks"][:50]}</b> • Siap dikirim!</div>""", unsafe_allow_html=True)
    with c2:
        if st.button("✖️", key=f"hapus_att_{idx}"): st.session_state.attachments.pop(idx); st.rerun()

with st.container(key="bottom_wrap"):
    st.markdown('<p class="disclaimer">ARZY AI bisa membuat kesalahan. Periksa info penting.</p>', unsafe_allow_html=True)
    with st.popover("+"):
        st.markdown("**Buka File**")
        st.caption("Pilih file-nya, nanti muncul di atas bar, baru ketik pertanyaan!")
        up_gambar = st.file_uploader("🖼️ Gambar", type=["png","jpg","jpeg"], key=f"plus_gambar_{st.session_state.up_nonce}")
        up_dok = st.file_uploader("📄 Dokumen", type=["pdf","txt","docx","pptx"], key=f"plus_dok_{st.session_state.up_nonce}")
        if st.button("📸 Kamera", use_container_width=True): st.session_state.show_camera=True; st.rerun()
        with st.popover("🎤 Suara / VN"):
            audio=st.audio_input("Ngomong di sini!", key="mic_input")
            if audio is not None:
                with st.spinner("Dengerin suara kamu..."):
                    try:
                        r=requests.post("https://api.groq.com/openai/v1/audio/transcriptions", headers={"Authorization":f"Bearer {GROQ_KEY}"}, files={"file":("suara.wav",audio.getvalue())}, data={"model":"whisper-large-v3"}, timeout=60)
                        teks_vn=r.json().get("text","")
                        if teks_vn and not any(a.get("teks")==teks_vn for a in st.session_state.attachments):
                            st.session_state.attachments.append({"type":"vn","nama":"voice-note.wav","teks":teks_vn})
                        st.session_state.up_nonce += 1; st.rerun()
                    except: st.error("Mic gagal! Izinkan mic di browser HP kamu dulu!")
        if up_gambar is not None:
            if not any(a.get("nama")==up_gambar.name for a in st.session_state.attachments):
                st.session_state.attachments.append({"type":"gambar","nama":up_gambar.name,"b64":base64.b64encode(up_gambar.getvalue()).decode()})
            st.session_state.up_nonce += 1; st.rerun()
        if up_dok is not None:
            if not any(a.get("nama")==up_dok.name for a in st.session_state.attachments):
                teks_dok=""
                try:
                    if up_dok.type=="application/pdf":
                        import PyPDF2
                        pdf=PyPDF2.PdfReader(up_dok)
                        for p in pdf.pages[:10]: teks_dok+=p.extract_text() or ""
                    else: teks_dok=up_dok.read().decode("utf-8", errors="ignore")
                except: teks_dok=""
                st.session_state.attachments.append({"type":"file","nama":up_dok.name,"teks":teks_dok[:10000]})
            st.session_state.up_nonce += 1; st.rerun()

    with st.form(key="bar_final", clear_on_submit=True):
        with st.container(key="bar_pill"):
            col_teks,col_kirim=st.columns([6,1])
            with col_teks:
                ph="Deskripsikan file ini..." if st.session_state.attachments else "Kirim pesan ke ARZY AI..."
                prompt=st.text_input("", placeholder=ph, label_visibility="collapsed", key="input_teks")
            with col_kirim:
                kirim=st.form_submit_button("➤", use_container_width=True)

if kirim and (prompt or st.session_state.attachments):
    atts=list(st.session_state.attachments)
    if not prompt and atts:
        if atts[0]["type"]=="file": teks_kirim=f"Tolong deskripsikan / jelaskan isi file {atts[0]['nama']} ini secara lengkap!"
        elif atts[0]["type"]=="gambar": teks_kirim="Tolong jelaskan gambar ini secara lengkap!"
        elif atts[0]["type"]=="vn": teks_kirim=atts[0]["teks"]
        else: teks_kirim="Tolong jelaskan lampiran ini!"
    else: teks_kirim=prompt
    st.session_state.chat.append({"role":"user","content":teks_kirim,"attachments":atts})
    st.session_state.attachments=[]
    with st.spinner("ARZY lagi mikir..."):
        img_att=[a for a in atts if a["type"]=="gambar"]
        if img_att: jawaban=tanya_gambar(teks_kirim, img_att[0]["b64"])
        else:
            full=teks_kirim
            for a in atts:
                if a["type"]=="file": full+=f"\n\nIsi file {a['nama']}:\n{a['teks']}"
                if a["type"]=="vn": full+=f"\n\nIsi VN: {a['teks']}"
            nama=st.session_state.user if st.session_state.user!="Tamu" else "teman"
            system=f"Kamu ARZY AI, asisten paling ramah. Nama user: {nama}. SELALU jawab Bahasa Indonesia santai. Kalo user bilang halo/hai/hi, sapa balik: 'Halooo {nama}! 👋😊 Apa kabar?' Pake emoji 1-2 aja. Abis jawab, tanya balik biar nyambung."
            chat_bersih=[{"role":m["role"],"content":m["content"]} for m in st.session_state.chat]
            jawaban=tanya_teks([{"role":"system","content":system}]+chat_bersih+([{"role":"user","content":full}] if atts else []))
    st.session_state.chat.append({"role":"assistant","content":jawaban})
    st.session_state.chat_count+=1
    simpan_ke_history()
    st.rerun()

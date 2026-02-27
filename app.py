import streamlit as st
from streamlit_mic_recorder import mic_recorder
from sarvamai import SarvamAI
from dotenv import load_dotenv
from system_prompt import SYSTEM_PROMPT
import os
import random
import tempfile
from datetime import datetime

load_dotenv()

st.set_page_config(page_title="Soul AI", page_icon="🔮", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600;700&family=Exo+2:wght@300;400;500;600&display=swap');
:root{--space-dark:#030712;--neon-cyan:#00d4ff;--neon-purple:#a855f7;--neon-pink:#ec4899;--star-white:#e2e8f0;--dim-white:#94a3b8;--muted:#475569;--user-bubble:rgba(168,85,247,0.15);--ai-bubble:rgba(0,212,255,0.08);}
html,body,[class*="css"]{font-family:'Exo 2',sans-serif!important;background-color:var(--space-dark)!important;color:var(--star-white)!important;}
.stApp{background:var(--space-dark)!important;background-image:radial-gradient(ellipse 80% 60% at 10% 0%,rgba(168,85,247,0.09) 0%,transparent 55%),radial-gradient(ellipse 60% 50% at 90% 100%,rgba(0,212,255,0.08) 0%,transparent 55%),url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='600' height='600'%3E%3Ccircle cx='50' cy='80' r='1' fill='white' opacity='0.5'/%3E%3Ccircle cx='150' cy='30' r='0.8' fill='white' opacity='0.7'/%3E%3Ccircle cx='280' cy='120' r='1.2' fill='white' opacity='0.4'/%3E%3Ccircle cx='320' cy='60' r='0.6' fill='white' opacity='0.8'/%3E%3Ccircle cx='200' cy='180' r='1' fill='white' opacity='0.5'/%3E%3Ccircle cx='360' cy='250' r='0.7' fill='white' opacity='0.6'/%3E%3Ccircle cx='480' cy='300' r='1' fill='white' opacity='0.4'/%3E%3Ccircle cx='120' cy='400' r='0.9' fill='white' opacity='0.5'/%3E%3Ccircle cx='520' cy='150' r='0.8' fill='white' opacity='0.6'/%3E%3C/svg%3E")!important;}
#MainMenu,footer,header{visibility:hidden;}.stDeployButton{display:none;}
[data-testid="stSidebar"]{background:linear-gradient(180deg,rgba(8,12,28,0.99) 0%,rgba(3,7,18,0.99) 100%)!important;border-right:1px solid rgba(0,212,255,0.1)!important;}
[data-testid="stSidebar"]>div{padding:20px 14px!important;}
h1,h2,h3{font-family:'Orbitron',sans-serif!important;}
[data-testid="stChatMessage"]{border-radius:18px!important;padding:14px 18px!important;margin-bottom:10px!important;border:1px solid transparent!important;}
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]){background:var(--user-bubble)!important;border-color:rgba(168,85,247,0.3)!important;margin-left:30px!important;box-shadow:0 0 24px rgba(168,85,247,0.1)!important;}
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]){background:var(--ai-bubble)!important;border-color:rgba(0,212,255,0.18)!important;margin-right:30px!important;box-shadow:0 0 24px rgba(0,212,255,0.07)!important;}
[data-testid="stChatInput"]{background:rgba(15,30,61,0.85)!important;border:1.5px solid rgba(0,212,255,0.25)!important;border-radius:16px!important;color:var(--star-white)!important;}
[data-testid="stChatInput"]:focus-within{border-color:var(--neon-cyan)!important;box-shadow:0 0 20px rgba(0,212,255,0.15)!important;}
.stChatInputContainer{background:rgba(3,7,18,0.95)!important;border-top:1px solid rgba(0,212,255,0.1)!important;padding:12px 20px 16px!important;}
.stButton>button{background:rgba(15,30,61,0.6)!important;border:1px solid rgba(0,212,255,0.2)!important;border-radius:10px!important;color:var(--dim-white)!important;font-family:'Exo 2',sans-serif!important;font-size:0.78rem!important;transition:all 0.25s ease!important;width:100%!important;}
.stButton>button:hover{background:rgba(0,212,255,0.08)!important;border-color:var(--neon-cyan)!important;color:var(--neon-cyan)!important;box-shadow:0 0 15px rgba(0,212,255,0.15)!important;transform:translateY(-1px)!important;}
[data-testid="stFileUploader"]{background:rgba(15,30,61,0.4)!important;border:1px dashed rgba(0,212,255,0.2)!important;border-radius:12px!important;}
[data-testid="stSelectbox"]>div>div{background:rgba(15,30,61,0.8)!important;border:1px solid rgba(0,212,255,0.2)!important;border-radius:10px!important;color:var(--star-white)!important;}
[data-testid="stSlider"]>div>div>div{background:var(--neon-cyan)!important;}
.stTextInput>div>div>input{background:rgba(15,30,61,0.8)!important;border:1px solid rgba(0,212,255,0.2)!important;border-radius:10px!important;color:var(--star-white)!important;}
[data-testid="stExpander"]{background:rgba(15,30,61,0.4)!important;border:1px solid rgba(0,212,255,0.1)!important;border-radius:12px!important;margin-bottom:6px!important;}
hr{border-color:rgba(0,212,255,0.08)!important;}
::-webkit-scrollbar{width:4px;}::-webkit-scrollbar-track{background:transparent;}::-webkit-scrollbar-thumb{background:rgba(0,212,255,0.2);border-radius:99px;}

.soul-header{text-align:center;padding:14px 0 6px;}
.soul-title{font-family:'Orbitron',sans-serif;font-size:clamp(2rem,5vw,3.5rem);font-weight:700;background:linear-gradient(135deg,#00d4ff 0%,#a855f7 50%,#ec4899 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;letter-spacing:0.12em;margin-bottom:4px;animation:soulGlow 3s ease infinite alternate;}
@keyframes soulGlow{from{filter:brightness(1) drop-shadow(0 0 8px rgba(0,212,255,0.3));}to{filter:brightness(1.15) drop-shadow(0 0 20px rgba(168,85,247,0.4));}}
.soul-sub{font-size:0.75rem;color:var(--dim-white);letter-spacing:0.2em;text-transform:uppercase;}
.online-badge{display:inline-flex;align-items:center;gap:7px;background:rgba(0,212,255,0.06);border:1px solid rgba(0,212,255,0.2);border-radius:99px;padding:5px 16px;font-size:0.7rem;color:var(--neon-cyan);margin-top:8px;letter-spacing:0.05em;}
.online-dot{width:6px;height:6px;background:#00ff88;border-radius:50%;animation:blink 1.5s ease infinite;box-shadow:0 0 6px #00ff88;}
@keyframes blink{0%,100%{opacity:1}50%{opacity:0.2}}
.section-label{font-size:0.56rem;font-weight:700;letter-spacing:0.18em;text-transform:uppercase;color:rgba(0,212,255,0.45);margin-bottom:8px;font-family:'Orbitron',sans-serif;}
.mood-card{background:rgba(15,30,61,0.5);border:1px solid rgba(0,212,255,0.1);border-radius:14px;padding:13px;margin-bottom:10px;position:relative;overflow:hidden;}
.mood-card::before{content:'';position:absolute;top:0;left:0;right:0;height:1px;background:linear-gradient(90deg,transparent,rgba(0,212,255,0.4),transparent);}
.mood-row{display:flex;align-items:center;gap:10px;margin-bottom:10px;}
.mood-emoji-big{font-size:1.8rem;}
.mood-info-text h4{font-family:'Orbitron',sans-serif;font-size:0.82rem;color:var(--neon-cyan);margin:0;}
.mood-info-text p{font-size:0.66rem;color:var(--dim-white);margin:0;}
.mood-bar-wrap{height:4px;background:rgba(255,255,255,0.05);border-radius:99px;overflow:hidden;margin-bottom:4px;}
.mood-bar-fill{height:100%;background:linear-gradient(90deg,#a855f7,#00d4ff);border-radius:99px;box-shadow:0 0 8px rgba(0,212,255,0.4);}
.mood-scale-row{display:flex;justify-content:space-between;font-size:0.56rem;color:var(--muted);}
.mood-log-entry{display:flex;align-items:center;gap:8px;font-size:0.66rem;color:var(--dim-white);padding:4px 0;border-bottom:1px solid rgba(0,212,255,0.05);}
.mood-log-dot{width:5px;height:5px;border-radius:50%;background:var(--neon-cyan);flex-shrink:0;box-shadow:0 0 4px var(--neon-cyan);}
.tag{border-radius:99px;padding:3px 10px;font-size:0.6rem;font-weight:600;font-family:'Exo 2',sans-serif;}
.tag-cyan{background:rgba(0,212,255,0.1);color:#00d4ff;border:1px solid rgba(0,212,255,0.25);}
.tag-purple{background:rgba(168,85,247,0.1);color:#a855f7;border:1px solid rgba(168,85,247,0.25);}
.tag-pink{background:rgba(236,72,153,0.1);color:#ec4899;border:1px solid rgba(236,72,153,0.25);}
.tag-green{background:rgba(0,255,136,0.08);color:#00ff88;border:1px solid rgba(0,255,136,0.2);}
.crisis-card{background:rgba(236,72,153,0.06);border:1px solid rgba(236,72,153,0.2);border-radius:12px;padding:12px;font-size:0.74rem;}
.crisis-title{font-size:0.58rem;font-weight:700;letter-spacing:0.12em;text-transform:uppercase;color:#ec4899;margin-bottom:8px;font-family:'Orbitron',sans-serif;}
.crisis-line{display:flex;justify-content:space-between;color:var(--dim-white);margin-bottom:4px;}
.crisis-line strong{color:var(--neon-cyan);}
.sidebar-logo{display:flex;align-items:center;gap:10px;margin-bottom:18px;}
.logo-orb{width:40px;height:40px;background:linear-gradient(135deg,#00d4ff,#a855f7);border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:20px;box-shadow:0 0 20px rgba(168,85,247,0.4);animation:orbPulse 3s ease infinite;}
@keyframes orbPulse{0%,100%{box-shadow:0 0 20px rgba(168,85,247,0.4)}50%{box-shadow:0 0 35px rgba(0,212,255,0.6)}}
.logo-text h2{font-family:'Orbitron',sans-serif;font-size:1.1rem;margin:0;background:linear-gradient(90deg,#00d4ff,#a855f7);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;}
.logo-text span{font-size:0.58rem;color:var(--muted);letter-spacing:0.1em;text-transform:uppercase;}
.doc-status{background:rgba(0,255,136,0.06);border:1px solid rgba(0,255,136,0.15);border-radius:10px;padding:10px 12px;font-size:0.7rem;color:#00ff88;margin-bottom:10px;}
.suggestion-label{font-size:0.58rem;color:var(--muted);letter-spacing:0.12em;text-transform:uppercase;font-weight:600;margin-bottom:8px;font-family:'Orbitron',sans-serif;}

/* ── VOICE BOX ── */
.voice-panel{background:rgba(168,85,247,0.06);border:1px solid rgba(168,85,247,0.2);border-radius:20px;padding:20px;margin-bottom:16px;text-align:center;}
.voice-panel-title{font-family:'Orbitron',sans-serif;font-size:0.7rem;letter-spacing:0.14em;text-transform:uppercase;color:#a855f7;margin-bottom:14px;}
.voice-status{font-size:0.8rem;color:var(--dim-white);margin-top:10px;min-height:24px;}
.voice-transcript{background:rgba(0,212,255,0.05);border:1px solid rgba(0,212,255,0.15);border-radius:12px;padding:12px 16px;font-size:0.85rem;color:#e2e8f0;line-height:1.6;margin:12px 0;text-align:left;min-height:48px;}
.listening-indicator{display:inline-flex;gap:4px;align-items:center;}
.listening-indicator span{width:6px;height:6px;border-radius:50%;background:var(--neon-pink);animation:bounce 1.2s ease infinite;}
.listening-indicator span:nth-child(2){animation-delay:0.2s;}
.listening-indicator span:nth-child(3){animation-delay:0.4s;}
@keyframes bounce{0%,100%{transform:translateY(0);opacity:0.4;}50%{transform:translateY(-6px);opacity:1;}}

@media(max-width:768px){
    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]){margin-left:5px!important;}
    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]){margin-right:5px!important;}
    .soul-title{font-size:2rem!important;}
}
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════
# INIT
# ══════════════════════════════════════════════════════════════
api_key = os.getenv("SARVAM_API_KEY")
if not api_key:
    st.error("⚠️ SARVAM_API_KEY not found in .env file. Get it free at dashboard.sarvam.ai")
    st.stop()
sarvam = SarvamAI(api_subscription_key=api_key)

# ══════════════════════════════════════════════════════════════
# LOGIN
# ══════════════════════════════════════════════════════════════
DEFAULT_USERNAME = "soul"
DEFAULT_PASSWORD = "soul2025"

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    st.markdown("""
    <div style="max-width:380px;margin:70px auto;text-align:center;">
        <div style="font-family:'Orbitron',sans-serif;font-size:3rem;font-weight:700;
            background:linear-gradient(135deg,#00d4ff,#a855f7,#ec4899);
            -webkit-background-clip:text;-webkit-text-fill-color:transparent;
            background-clip:text;margin-bottom:4px;letter-spacing:0.15em;">SOUL</div>
        <div style="font-size:0.7rem;color:#475569;letter-spacing:0.2em;
            text-transform:uppercase;margin-bottom:28px;">🔮 AI Psychological Companion</div>
    </div>
    """, unsafe_allow_html=True)
    c1, c2, c3 = st.columns([1, 1.4, 1])
    with c2:
        st.markdown('<div style="background:rgba(10,15,30,0.9);border:1px solid rgba(168,85,247,0.3);border-radius:20px;padding:28px;box-shadow:0 0 40px rgba(168,85,247,0.1);">', unsafe_allow_html=True)
        st.markdown('<p style="font-family:Orbitron;font-size:0.7rem;letter-spacing:0.12em;color:#a855f7;text-align:center;margin-bottom:18px;">🔐 ENTER YOUR SPACE</p>', unsafe_allow_html=True)
        uname = st.text_input("Username", placeholder="Username")
        pword = st.text_input("Password", type="password", placeholder="Password")
        if st.button("🔮  ENTER SOUL", use_container_width=True):
            if uname == DEFAULT_USERNAME and pword == DEFAULT_PASSWORD:
                st.session_state.authenticated = True
                st.rerun()
            else:
                st.error("❌ Invalid credentials")
        st.markdown('<p style="font-size:0.68rem;color:#334155;text-align:center;margin-top:12px;">soul / soul2025</p>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    st.stop()

# ══════════════════════════════════════════════════════════════
# FUNCTIONS
# ══════════════════════════════════════════════════════════════
def get_ai_reply(user_text, doc_context=""):
    system = SYSTEM_PROMPT
    if doc_context:
        system += f"\n\n## DOCUMENT KNOWLEDGE BASE:\n{doc_context[:3000]}"
    st.session_state.chat_history.append({"role": "user", "content": user_text})
    try:
        response = sarvam.chat.completions(
            messages=[{"role": "system", "content": system}] + st.session_state.chat_history,
            max_tokens=800, temperature=0.82
        )
        reply = response.choices[0].message.content
    except Exception as e:
        reply = f"⚠️ {str(e)}"
    st.session_state.chat_history.append({"role": "assistant", "content": reply})
    return reply


def transcribe_wav_bytes(wav_bytes):
    """Send WAV bytes from mic_recorder directly to Sarvam STT."""
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
            tmp.write(wav_bytes)
            tmp_path = tmp.name
        with open(tmp_path, "rb") as f:
            response = sarvam.speech_to_text.transcribe(
                file=f,
                model="saaras:v3",
                mode="transcribe"
            )
        try:
            os.unlink(tmp_path)
        except:
            pass
        # Extract transcript
        if hasattr(response, 'transcript') and response.transcript:
            return True, response.transcript.strip()
        elif hasattr(response, 'text') and response.text:
            return True, response.text.strip()
        elif isinstance(response, dict):
            t = response.get('transcript') or response.get('text') or ""
            if t: return True, t.strip()
        return False, f"Empty response from Sarvam: {str(response)[:100]}"
    except Exception as e:
        err = str(e)
        if "401" in err or "unauthorized" in err.lower():
            return False, "❌ Invalid API key"
        elif "quota" in err.lower() or "limit" in err.lower():
            return False, "❌ API quota exceeded"
        return False, f"❌ STT Error: {err}"


def extract_text_from_file(uploaded_file):
    try:
        if uploaded_file.type == "text/plain":
            return uploaded_file.read().decode("utf-8")
        elif uploaded_file.type == "application/pdf":
            try:
                import PyPDF2
                reader = PyPDF2.PdfReader(uploaded_file)
                return "\n".join(p.extract_text() or "" for p in reader.pages)
            except:
                return uploaded_file.read().decode("utf-8", errors="ignore")
        return uploaded_file.read().decode("utf-8", errors="ignore")
    except Exception as e:
        return f"Error: {str(e)}"


# ══════════════════════════════════════════════════════════════
# SESSION STATE
# ══════════════════════════════════════════════════════════════
defaults = {
    "messages": [], "chat_history": [], "mood_log": [],
    "greeted": False, "doc_context": "", "doc_name": "",
    "journal_prompt": None, "last_mic_id": None
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

MOOD_EMOJIS = {1:"😞",2:"😔",3:"😕",4:"😐",5:"😶",6:"🙂",7:"😌",8:"😊",9:"😁",10:"🤩"}
MOOD_LABELS = {1:"Very Low",2:"Low",3:"Struggling",4:"Below OK",5:"Neutral",6:"Okay",7:"Calm",8:"Good",9:"Great",10:"Amazing"}
JOURNAL_PROMPTS = ["What emotion am I feeling most strongly right now?","What is one thing I can control today?","What would I tell a friend going through this?","What am I grateful for, even now?","What small step could make tomorrow better?","What triggered this feeling?","What does my wisest self want me to know?"]
SUGGESTIONS = [("😰 Feeling Anxious","I've been feeling really anxious and I'm not sure why."),("😔 Need to Vent","I just need to vent about something bothering me."),("💭 Reframe Thought","Can you help me reframe a negative thought I keep having?"),("😴 Burnt Out","I feel completely burnt out and exhausted lately."),("😟 Overwhelmed","Everything feels overwhelming. I don't know where to begin."),("🌱 Want to Grow","I want to improve my mental health and daily habits.")]
LANGUAGES = {"🌐 Auto":"auto","🇮🇳 Hindi":"hi-IN","🇮🇳 Marathi":"mr-IN","🇮🇳 Tamil":"ta-IN","🇮🇳 Telugu":"te-IN","🇮🇳 Bengali":"bn-IN","🇮🇳 Gujarati":"gu-IN","🇮🇳 Kannada":"kn-IN","🇮🇳 Malayalam":"ml-IN","🇮🇳 Punjabi":"pa-IN","🇺🇸 English":"en-IN"}
STT_LANG_MAP = {"🌐 Auto":"hi-IN","🇮🇳 Hindi":"hi-IN","🇮🇳 Marathi":"mr-IN","🇮🇳 Tamil":"ta-IN","🇮🇳 Telugu":"te-IN","🇮🇳 Bengali":"bn-IN","🇮🇳 Gujarati":"gu-IN","🇮🇳 Kannada":"kn-IN","🇮🇳 Malayalam":"ml-IN","🇮🇳 Punjabi":"pa-IN","🇺🇸 English":"en-IN"}

# ══════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown('<div class="sidebar-logo"><div class="logo-orb">🔮</div><div class="logo-text"><h2>SOUL</h2><span>AI · Sarvam · Voice · Multilingual</span></div></div>', unsafe_allow_html=True)

    st.markdown('<div class="section-label">🌐 Language</div>', unsafe_allow_html=True)
    selected_lang = st.selectbox("", list(LANGUAGES.keys()), label_visibility="collapsed")
    st.divider()

    st.markdown('<div class="section-label">📡 Mood Tracker</div>', unsafe_allow_html=True)
    mood_score = st.slider("", 1, 10, 5, key="mood_slider")
    mood_label = MOOD_LABELS[mood_score]
    mood_emoji = MOOD_EMOJIS[mood_score]
    st.markdown(f'<div class="mood-card"><div class="mood-row"><div class="mood-emoji-big">{mood_emoji}</div><div class="mood-info-text"><h4>{mood_label}</h4><p>{mood_score}/10 · {len(st.session_state.mood_log)} logs</p></div></div><div class="mood-bar-wrap"><div class="mood-bar-fill" style="width:{mood_score*10}%"></div></div><div class="mood-scale-row"><span>Low</span><span>High</span></div></div>', unsafe_allow_html=True)
    note = st.text_input("", placeholder="Add a note...", label_visibility="collapsed", key="mood_note")
    if st.button("📌 Log Mood"):
        st.session_state.mood_log.append({"time": datetime.now().strftime("%I:%M %p"), "score": mood_score, "emoji": mood_emoji, "note": note or "—"})
        st.success(f"Logged {mood_emoji} {mood_score}/10")
    if st.session_state.mood_log:
        for entry in reversed(st.session_state.mood_log[-3:]):
            st.markdown(f'<div class="mood-log-entry"><div class="mood-log-dot"></div><span style="color:#64748b">{entry["time"]}</span><span>{entry["emoji"]} <strong>{entry["score"]}/10</strong></span></div>', unsafe_allow_html=True)
    st.divider()

    st.markdown('<div class="section-label">📄 Knowledge Doc</div>', unsafe_allow_html=True)
    doc_file = st.file_uploader("Upload PDF or TXT", type=["pdf","txt","md"], key="doc_upload")
    if doc_file and st.button("📚 Load Document"):
        with st.spinner("Reading..."):
            st.session_state.doc_context = extract_text_from_file(doc_file)
            st.session_state.doc_name = doc_file.name
            st.success(f"✅ {doc_file.name}")
    if st.session_state.doc_name:
        st.markdown(f'<div class="doc-status">📄 {st.session_state.doc_name}<br><span style="opacity:0.6;font-size:0.62rem">{len(st.session_state.doc_context)} chars</span></div>', unsafe_allow_html=True)
        if st.button("❌ Remove Doc"):
            st.session_state.doc_context = ""; st.session_state.doc_name = ""; st.rerun()
    st.divider()

    st.markdown('<div class="section-label">⚡ Techniques</div>', unsafe_allow_html=True)
    with st.expander("🌬️ Box Breathing"):
        st.markdown("① Inhale **4s** → ② Hold **4s** → ③ Exhale **4s** → ④ Hold **4s** · *Repeat 4×*")
    with st.expander("🧘 5-4-3-2-1 Grounding"):
        st.markdown("👀5 see · ✋4 touch · 👂3 hear · 👃2 smell · 👅1 taste")
    with st.expander("📝 Journal Prompt"):
        if st.button("🎲 New"): st.session_state.journal_prompt = random.choice(JOURNAL_PROMPTS)
        st.info(f"*\"{st.session_state.journal_prompt or JOURNAL_PROMPTS[0]}\"*")
    with st.expander("💭 CBT Check"):
        st.markdown("① Thought → ② Evidence for → ③ Evidence against → ④ Balanced view")
    st.divider()
    st.markdown('<div style="display:flex;flex-wrap:wrap;gap:4px;"><span class="tag tag-cyan">CBT</span><span class="tag tag-purple">Mindfulness</span><span class="tag tag-pink">Validation</span><span class="tag tag-green">Multilingual</span></div>', unsafe_allow_html=True)
    st.divider()
    st.markdown('<div class="crisis-card"><div class="crisis-title">🆘 Crisis · India 24/7</div><div class="crisis-line"><span>iCall</span><strong>9152987821</strong></div><div class="crisis-line"><span>Vandrevala</span><strong>1860-266-2345</strong></div><div class="crisis-line"><span>AASRA</span><strong>9820466627</strong></div></div>', unsafe_allow_html=True)
    st.divider()
    c1, c2 = st.columns(2)
    with c1:
        if st.button("🗑️ Clear"):
            st.session_state.messages = []; st.session_state.chat_history = []
            st.session_state.greeted = False; st.session_state.last_mic_id = None; st.rerun()
    with c2:
        if st.button("🚪 Logout"):
            for k in list(st.session_state.keys()): del st.session_state[k]
            st.rerun()

# ══════════════════════════════════════════════════════════════
# MAIN CHAT
# ══════════════════════════════════════════════════════════════
st.markdown("""
<div class="soul-header">
    <div class="soul-title">✦ SOUL ✦</div>
    <div class="soul-sub">Your Psychological AI Companion</div>
    <div><span class="online-badge"><span class="online-dot"></span>Online · Sarvam AI · Real-Time Voice · Multilingual</span></div>
</div>
""", unsafe_allow_html=True)
st.markdown("---")

# ══════════════════════════════════════════════════════════════
# 🎙️ REAL-TIME VOICE SECTION
# ══════════════════════════════════════════════════════════════
st.markdown("""
<div class="voice-panel">
    <div class="voice-panel-title">🎙️ REAL-TIME VOICE CHAT</div>
""", unsafe_allow_html=True)

col_mic, col_info = st.columns([1, 2])

with col_mic:
    # ✅ THE WORKING SOLUTION: streamlit-mic-recorder
    # Click once = start recording, click again = stop & return audio bytes to Python
    audio = mic_recorder(
        start_prompt="🎙️  SPEAK TO SOUL",
        stop_prompt="⏹️  STOP & SEND",
        just_once=True,         # Returns audio only once per recording
        use_container_width=True,
        key="mic_input"
    )

with col_info:
    st.markdown(f"""
    <div style="padding:8px 0;">
        <div style="font-size:0.72rem;color:#a855f7;font-weight:600;margin-bottom:6px;letter-spacing:0.06em;">HOW TO USE</div>
        <div style="font-size:0.78rem;color:#94a3b8;line-height:1.8;">
            1️⃣ Click <strong style="color:#00d4ff">🎙️ SPEAK TO SOUL</strong><br>
            2️⃣ Allow microphone permission<br>
            3️⃣ Speak in <strong style="color:#a855f7">{selected_lang}</strong><br>
            4️⃣ Click <strong style="color:#ec4899">⏹️ STOP & SEND</strong><br>
            5️⃣ Soul replies automatically ✨
        </div>
        <div style="font-size:0.65rem;color:#475569;margin-top:8px;">
            Works on Chrome, Edge, Firefox · Any language
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

# ✅ PROCESS VOICE: audio bytes → Sarvam STT → Soul reply (FULLY AUTOMATIC)
if audio is not None:
    audio_id = audio.get("id")
    audio_bytes = audio.get("bytes")

    # Only process new recordings (not reruns of same audio)
    if audio_bytes and audio_id != st.session_state.last_mic_id:
        st.session_state.last_mic_id = audio_id

        # Show audio playback
        st.audio(audio_bytes, format="audio/wav")

        # Step 1: Transcribe with Sarvam STT
        with st.status("🧠 Sarvam AI is transcribing your voice...", expanded=True) as status:
            st.write("📡 Sending audio to Sarvam saaras:v3...")
            success, transcript = transcribe_wav_bytes(audio_bytes)

            if success and transcript:
                st.write(f"✅ Transcribed: *\"{transcript}\"*")
                status.update(label="✅ Transcription complete!", state="complete")

                # Step 2: Show user message
                st.session_state.messages.append({"role": "user", "content": f"🎙️ {transcript}"})

                # Step 3: Get Soul's reply
                with st.spinner("🔮 Soul is thinking..."):
                    reply = get_ai_reply(transcript, st.session_state.doc_context)
                st.session_state.messages.append({"role": "assistant", "content": reply})
                st.rerun()

            else:
                status.update(label="❌ Transcription failed", state="error")
                st.error(transcript)
                st.info("💡 Tip: Speak clearly for 2-5 seconds. Make sure mic is allowed in browser.")

st.markdown("---")

# ══════════════════════════════════════════════════════════════
# AUTO GREETING
# ══════════════════════════════════════════════════════════════
if not st.session_state.greeted:
    with st.spinner("✨ Soul is awakening..."):
        greeting = get_ai_reply(
            "Introduce yourself as Soul and warmly greet the user. Ask how they're feeling today. Keep it to 3-4 sentences.",
            st.session_state.doc_context
        )
        st.session_state.messages.append({"role": "assistant", "content": greeting})
        st.session_state.greeted = True

# ══════════════════════════════════════════════════════════════
# CHAT MESSAGES
# ══════════════════════════════════════════════════════════════
for msg in st.session_state.messages:
    with st.chat_message(msg["role"], avatar="🔮" if msg["role"] == "assistant" else "🙂"):
        st.markdown(msg["content"])

# Quick starters
if len(st.session_state.messages) <= 2:
    st.markdown('<div class="suggestion-label">✦ Quick Starters — or just speak above!</div>', unsafe_allow_html=True)
    cols = st.columns(3)
    for i, (label, message) in enumerate(SUGGESTIONS):
        with cols[i % 3]:
            if st.button(label, key=f"sug_{i}"):
                st.session_state.messages.append({"role": "user", "content": message})
                with st.chat_message("user", avatar="🙂"): st.markdown(message)
                with st.chat_message("assistant", avatar="🔮"):
                    with st.spinner(""):
                        reply = get_ai_reply(message, st.session_state.doc_context)
                        st.markdown(reply)
                st.session_state.messages.append({"role": "assistant", "content": reply})
                st.rerun()

# ── Text input ──
if user_input := st.chat_input("Or type here... हिंदी, मराठी, English, தமிழ்..."):
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user", avatar="🙂"): st.markdown(user_input)
    with st.chat_message("assistant", avatar="🔮"):
        with st.spinner(""):
            reply = get_ai_reply(user_input, st.session_state.doc_context)
            st.markdown(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})
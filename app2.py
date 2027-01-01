import streamlit as st
import streamlit.components.v1 as components
import smtplib
import time
import json
import html
import random

from pathlib import Path
from email.message import EmailMessage
from datetime import datetime, timezone

st.set_page_config(page_title="The Honest Box", page_icon="🙏", layout="centered")

# ---------- Your existing backend (unchanged) ----------
SENDER_EMAIL = st.secrets["EMAIL_ADDRESS"]
EMAIL_PASSWORD = st.secrets["EMAIL_PASSWORD"]
RECEIVER_EMAIL = SENDER_EMAIL  # feedback comes to your own Gmail


def send_feedback(name, feedback, subject="NEW FEEDBACK RECEIVED!"):
    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = SENDER_EMAIL
    msg["To"] = RECEIVER_EMAIL
    date = datetime.now(timezone.utc).strftime("%d-%m-%Y %H:%M UTC")
    msg.set_content(
        f"NEW FEEDBACK RECEIVED!\n\nDate: {date}\n\nMESSAGE:\n\n{feedback}\n\n"
        f"This feedback was sent by: {name}\n"
    )
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=20) as server:
        server.login(SENDER_EMAIL, EMAIL_PASSWORD)
        server.send_message(msg)


# ---------- Look ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:wght@600&family=Nunito:wght@400;700&display=swap');
.stApp{background:linear-gradient(160deg,#0d1030,#24184a 55%,#0f2f45);color:#f6f1ff;font-family:Nunito,sans-serif}
.stApp p,.stApp label{color:#f6f1ff}
h1,h2{font-family:Fraunces,serif!important;color:#fff!important;text-align:center}
[data-testid="stForm"],.glass{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.18);
 border-radius:22px;padding:1.4rem;backdrop-filter:blur(14px);animation:rise .7s ease both}
.glass{margin-bottom:1rem}
.stButton button,[data-testid="stFormSubmitButton"] button{background:#ffcf6e;border:0;border-radius:99px;
 padding:.6rem 2rem;transition:.25s}
.stButton button p,[data-testid="stFormSubmitButton"] button p{color:#221a3d;font-weight:700}
.stButton button:hover,[data-testid="stFormSubmitButton"] button:hover{transform:translateY(-3px);box-shadow:0 8px 28px #ffcf6e77}
.stTextInput input,.stTextArea textarea{background:#14163a!important;color:#fff!important}
[data-baseweb="input"]:focus-within,[data-baseweb="textarea"]:focus-within{box-shadow:0 0 0 2px #ff9ecb,0 0 24px #8f7bff}
.orb{position:fixed;bottom:-20px;width:8px;height:8px;border-radius:50%;background:#ffe2a8;
 box-shadow:0 0 14px #ffcf6e;animation:float 14s linear infinite;pointer-events:none}
@keyframes float{to{transform:translateY(-105vh) translateX(40px);opacity:0}}
@keyframes rise{from{opacity:0;transform:translateY(18px)}to{opacity:1;transform:none}}
.stApp{background:radial-gradient(circle at 82% 14%,#ffe9bd 0 26px,#ffcf6e33 27px,transparent 130px),
 radial-gradient(ellipse at 15% 25%,#7b4fd088,transparent 55%),radial-gradient(ellipse at 85% 60%,#1f8f9a66,transparent 55%),
 radial-gradient(ellipse at 50% 108%,#ff8a6a77,transparent 55%),linear-gradient(180deg,#080b24,#1d1747 55%,#3a2357);
 background-attachment:fixed}
.stApp::before{content:"";position:fixed;inset:0;pointer-events:none;background:
 radial-gradient(1.5px 1.5px at 20px 30px,#fff,transparent) 0 0/190px 170px,
 radial-gradient(1px 1px at 90px 100px,#cfe0ff,transparent) 0 0/130px 150px;animation:twinkle 4s ease-in-out infinite alternate}
.stApp::after{content:"";position:fixed;left:0;right:0;bottom:0;height:24vh;pointer-events:none;background:#0b0d2acc;
 clip-path:polygon(0 70%,12% 35%,24% 62%,38% 20%,52% 66%,66% 38%,80% 64%,91% 28%,100% 55%,100% 100%,0 100%)}
[data-testid="stHeader"]{background:transparent}
@keyframes twinkle{from{opacity:.35}to{opacity:1}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>
""" + "".join(
    f'<span class="orb" style="left:{(i * 37) % 100}%;animation-delay:-{i * 1.3}s"></span>'
    for i in range(12)
), unsafe_allow_html=True)


FOLD = """<!DOCTYPE html><meta charset="utf-8"><style>
body{margin:0;height:100vh;overflow:hidden;background:radial-gradient(circle at 50% 30%,#4a2f78,#141a45 55%,#070920);font-family:Georgia,serif}
div,svg{position:absolute}
#win{left:0;top:0;width:100vw;height:100vh;transform-origin:50% 50%;color:#fff;text-align:center;
 background:radial-gradient(ellipse at 15% 25%,#7b4fd088,transparent 55%),radial-gradient(ellipse at 85% 60%,#1f8f9a66,transparent 55%),linear-gradient(180deg,#080b24,#1d1747 55%,#3a2357)}
#page{left:50%;top:18%;width:min(88vw,700px);transform:translateX(-50%)}
#page h2{font-size:clamp(24px,4vw,40px)}
.form{border:1px solid #fff3;background:#ffffff14;border-radius:22px;padding:22px;text-align:left}
.form p{background:#14163a;border-radius:8px;padding:12px}
.form b{background:#ffcf6e;color:#221a3d;border-radius:99px;padding:9px 30px;display:inline-block}
#crease{inset:0;opacity:0;background:linear-gradient(115deg,#fffaf0,#d8c7a8 22%,#fbf2df 23%,#e6d8bd 47%,#bfae90 48%,#fff8ea 70%,#cdbb9b 71%,#f4e9d2)}
#front{left:-10%;width:120%;bottom:-75vh;height:65vh;border-radius:55% 45% 0 0/9% 13% 0 0;background:#2f8fbb99;z-index:2}
svg{left:50%;top:50%;width:260px;height:260px;margin:-130px;opacity:0;filter:drop-shadow(0 16px 18px #0008);overflow:visible}
#sea{left:-10%;width:120%;bottom:-70vh;height:65vh;border-radius:45% 55% 0 0/12% 16% 0 0;background:linear-gradient(#3fa7c9dd,#0b2f5c)}
</style><div id="sea"></div><div id="win"><div id="page"><h2>First things first... what's your name?</h2><div class="form">Your name<p>__WHO__</p><b>Continue</b></div></div><div id="crease"></div></div>
<svg id="plane" viewBox="0 0 200 200"><path fill="#fffaf0" d="M10 90L195 30L80 118Z"/><path fill="#d9c9aa" d="M80 118L195 30L130 165Z"/><path fill="#b6a382" d="M80 118L92 160L108 138Z"/></svg>
<svg id="rose" viewBox="0 0 200 200"><path stroke="#3f8f55" stroke-width="7" fill="none" d="M100 115Q90 160 104 198"/><path fill="#4faa66" d="M97 160Q55 130 50 165Q75 185 97 160"/>
<g fill="#d8436a" stroke="#ffb3c4" stroke-width="2"><path d="M100 20L140 45L150 90L100 125L50 90L60 45Z"/><path fill="#c22f59" d="M60 55L100 40L140 55L130 100L100 112L70 100Z"/><path fill="#e75a80" d="M75 58L115 50L128 80L100 100L72 82Z"/><path fill="#a91f47" d="M90 62L112 66L108 84L90 82Z"/></g></svg>
<svg id="boat" viewBox="0 0 200 200"><path fill="#fffaf0" d="M100 30L100 125L45 125Z"/><path fill="#ded0b2" d="M100 30L155 125L100 125Z"/><path fill="#f3e8d0" d="M10 118L190 118L150 165L50 165Z"/><path fill="#c3b08d" d="M10 118L100 140L190 118L150 165L50 165Z"/></svg>
<div id="front"></div>
<script>
const kind="__KIND__", $=id=>document.getElementById(id), o=(d,dur,more)=>Object.assign({duration:dur,delay:d,fill:"forwards",easing:"ease-in-out"},more);
const poly=p=>({clipPath:"polygon("+p+")"});
$("crease").animate([{opacity:0},{opacity:.93}],o(500,900));
$("win").animate([
 {...poly("0% 0%,50% 0%,100% 0%,100% 50%,100% 100%,50% 100%,0% 100%,0% 50%"),transform:"none",opacity:1},
 {...poly("6% 9%,47% 2%,91% 11%,84% 49%,96% 89%,52% 93%,7% 86%,16% 51%"),transform:"perspective(900px) rotateX(18deg) rotate(-6deg) scale(.85)",offset:.3},
 {...poly("22% 20%,54% 12%,79% 26%,68% 50%,81% 78%,46% 84%,19% 72%,33% 47%"),transform:"perspective(900px) rotateY(48deg) rotate(12deg) scale(.6)",offset:.65},
 {...poly("38% 35%,52% 30%,65% 40%,60% 51%,66% 65%,49% 68%,35% 60%,41% 48%"),transform:"perspective(900px) rotate(170deg) scale(.45)",opacity:1,offset:.9},
 {...poly("47% 47%,50% 45%,53% 47%,54% 50%,53% 53%,50% 55%,47% 53%,46% 50%"),transform:"rotate(300deg) scale(.3)",opacity:0}],o(800,2100));
const el=$(kind);
el.animate([{opacity:0,transform:"scale(.1) rotateY(180deg)"},{opacity:1,transform:"scale(1) rotateY(0)"}],o(2650,750));
if(kind==="plane") el.animate([{transform:"none",opacity:1},{transform:"translate(-18vw,8vh) rotate(8deg)",offset:.25},{transform:"translate(5vw,-18vh) rotate(-14deg) scale(.9)",offset:.55},{transform:"translate(75vw,-65vh) rotate(-8deg) scale(.25)",opacity:1}],o(3500,2300,{composite:"replace"}));
if(kind==="rose"){ el.animate([{transform:"none",opacity:1},{transform:"scale(1.7) rotate(8deg)"}],o(3500,2400));
 for(let i=0;i<40;i++){ const q=document.createElement("div"); q.style.cssText="width:16px;height:12px;border-radius:80% 0;background:#e75a80;top:-20px;left:"+Math.random()*100+"vw"; document.body.append(q);
  q.animate([{transform:"none"},{transform:"translate("+(Math.random()*160-80)+"px,110vh) rotate(720deg)"}],o(3000+Math.random()*900,2200)); } }
if(kind==="boat"){
 const level=px=>({bottom:"calc(-15vh - "+px+"px)"});
 ["sea","front"].forEach((id,i)=>$(id).animate([{bottom:"-75vh"},level(75+i*18)],o(3500,1300)).finished.then(()=>$(id).animate([level(75+i*18),level(35+i*18)],o(0,600))));
 el.animate([{transform:"none",opacity:1},{transform:"translateY(-40px) rotate(3deg)",opacity:1}],o(4800,600));
 el.animate([{transform:"translateY(-40px) rotate(3deg)",opacity:1},{transform:"translate(14vw,-30px) rotate(-7deg)",offset:.3},{transform:"translate(34vw,-44px) rotate(6deg)",offset:.65},{transform:"translate(80vw,-34px) rotate(-4deg)",opacity:1}],o(5400,2200)); }
else $("front").remove();
</script>"""

FULL_WINDOW = """<style>iframe{position:fixed!important;top:0;left:0;width:100vw!important;height:100vh!important;height:100dvh!important;z-index:999995;border:0}
.stButton{position:fixed;top:12px;right:12px;z-index:1000000;width:auto!important}</style>"""


# A tiny player that tells Python when the film has finished
PLAYER = """<!DOCTYPE html><meta charset="utf-8">
<style>html,body{margin:0;height:100%;overflow:hidden;background:#050817}iframe{width:100%;height:100%;border:0}</style>
<iframe id="film" allow="autoplay"></iframe>
<script>
const film = document.getElementById("film");
const send = (type, data) => parent.postMessage(Object.assign({isStreamlitMessage:true, type}, data), "*");
addEventListener("message", e => {
  if (e.data.type === "streamlit:render" && !film.srcdoc) film.srcdoc = e.data.args.page;
  if (e.data === "film-done" && e.source === film.contentWindow) send("streamlit:setComponentValue", {value:true, dataType:"json"});
});
send("streamlit:componentReady", {apiVersion:1});
send("streamlit:setFrameHeight", {height:620});
</script>"""

# added to the film: report the end of the timeline (or report at once if the film could not load)
DONE_SIGNAL = """<script>
const done = () => parent.postMessage("film-done", "*");
if (typeof tl === "undefined") done(); else tl.call(done, null, tl.duration());
</script></body>"""

PLAYER_DIR = Path(__file__).parent / "film_player"
PLAYER_DIR.mkdir(exist_ok=True)
(PLAYER_DIR / "index.html").write_text(PLAYER, encoding="utf-8")
film_player = components.declare_component("film_player", path=str(PLAYER_DIR))


def show_page(page):
    st.markdown(FULL_WINDOW, unsafe_allow_html=True)
    if hasattr(st, "iframe"):  # newer Streamlit
        st.iframe(page, height=620)
    else:
        components.html(page, height=620)


PROMISE_LOOK = """<style>
.sky{position:fixed;inset:0;pointer-events:none;overflow:hidden;z-index:0}
.lan{position:absolute;bottom:-70px;width:30px;height:40px;border-radius:45% 45% 30% 30%;
 background:radial-gradient(circle at 50% 75%,#fff3c4,#ffad42 55%,#d9542f);box-shadow:0 0 26px 8px #ff9a3c66;animation:up linear infinite}
@keyframes up{50%{transform:translate(35px,-60vh) rotate(8deg)}to{transform:translate(-20px,-118vh) rotate(-6deg)}}
.ring{width:110px;height:110px;margin:0 auto 8px;border-radius:50%;display:grid;place-items:center;font-size:52px;position:relative;animation:beat 2.4s ease-in-out infinite}
.ring::before{content:"";position:absolute;inset:0;border-radius:50%;background:conic-gradient(#ffcf6e,#ff9ecb,#8f7bff,#6ee7e0,#ffcf6e);
 -webkit-mask:radial-gradient(#0000 60%,#000 62%);mask:radial-gradient(#0000 60%,#000 62%);animation:spin 5s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes beat{50%{transform:scale(1.08);filter:drop-shadow(0 0 22px #ff9ecb)}}
.scroll{position:relative;margin:18px 0 28px;padding:30px 24px 38px;border-radius:14px;text-align:center;
 background:linear-gradient(110deg,#fff8e7,#ecd9ae 50%,#fff3d6);box-shadow:0 14px 40px #0008;animation:unroll 1.6s .3s cubic-bezier(.2,.8,.2,1) both}
.stApp .scroll p{color:#3a2418;font-family:Fraunces,serif;margin:6px 0}
.stApp .scroll .big{font-size:1.45rem}
.seal{position:absolute;bottom:-24px;left:calc(50% - 26px);width:52px;height:52px;border-radius:50%;display:grid;place-items:center;
 background:radial-gradient(circle at 35% 30%,#d8485a,#7d1424);box-shadow:0 5px 12px #0007;animation:stamp .7s 1.7s both}
@keyframes unroll{from{opacity:0;clip-path:inset(0 0 100% 0);transform:rotate(-2deg)}to{opacity:1;clip-path:inset(-10% -10% -20% -10%)}}
@keyframes stamp{from{opacity:0;transform:scale(2.6) rotate(-40deg)}70%{transform:scale(.9)}to{opacity:1;transform:none}}
.rise{text-align:center;font-size:70px;animation:away 4s ease-in-out both}
@keyframes away{0%{transform:translateY(120px) scale(.6);opacity:0}30%{opacity:1}100%{transform:translateY(-30px) scale(1.15);opacity:1}}
</style>"""


def lanterns():
    st.markdown('<div class="sky">' + "".join(
        f'<span class="lan" style="left:{(i * 29 + 5) % 96}%;animation-duration:{11 + i % 5 * 2}s;animation-delay:-{i * 1.7}s"></span>'
        for i in range(11)) + '</div>', unsafe_allow_html=True)


def use_idea(text):
    st.session_state.promise_text = text


def go(screen):
    st.session_state.screen = screen
    st.rerun()


def card(text):
    st.markdown(f'<div class="glass">{html.escape(text)}</div>', unsafe_allow_html=True)


state = st.session_state
state.setdefault("screen", "welcome")
state.setdefault("draft", "")

# ---------- 1. Welcome ----------
if state.screen == "welcome":
    st.title("Welcome to the Honest Zone!")
    card("A little space for honest thoughts, unexpected compliments and constructive criticism.")
    card("Make sure INTERNET is present")
    if st.button("Start ✨", use_container_width=True):
        go("name")

# ---------- 2. Name check ----------
elif state.screen == "name":
    st.header("First things first... what's your name?")
    with st.form("name_form"):
        entered = st.text_input("Your name", placeholder="Your name here...")
        submitted = st.form_submit_button("Continue")
    if submitted:
        name = entered.strip().lower()
        key = name.casefold()

        # Set SPECIAL_FRIEND in secrets.toml
        SPECIAL_FRIEND = st.secrets.get("SPECIAL_FRIEND", "")

        if not name:
            st.warning("Please enter your name!")
        else:
            state.name = name
            special = " ".join(SPECIAL_FRIEND.split()).casefold()
            state.story = "abs.html" if " ".join(key.split()) == special else "fs.html"
            go("fold")

# ---------- Paper transition ----------
elif state.screen == "fold":
    options = ("rose", "boat") if state.story == "abs.html" else ("plane", "rose", "boat")
    kind = random.choice([k for k in options if k != state.get("last_fold")])
    state.last_fold = kind
    show_page(FOLD.replace("__KIND__", kind).replace("__WHO__", html.escape(state.name)))
    time.sleep(8 if kind == "boat" else 6.3)
    go("story")

# ---------- Special story ----------
elif state.screen == "story":
    page = (Path(__file__).parent / state.story).read_text(encoding="utf-8")
    safe_name = json.dumps(state.name).replace("<", "\\u003c")
    page = page.replace('"__NAME__"', safe_name).replace("</body>", DONE_SIGNAL)
    st.markdown(FULL_WINDOW, unsafe_allow_html=True)
    finished = film_player(page=page, key="film", default=False)
    if finished and st.button("Continue to feedback"):
        go("feedback")

# ---------- 3. Feedback ----------
elif state.screen == "feedback":
    st.header(f"Hey, {state.name}! Welcome!")
    st.subheader("Now, tell me what you really think!")
    st.write("Be honest. Say what you genuinely think of me..or anything you want to say to me")
    if "error" in state:
        st.error(state.pop("error"))
    with st.form("feedback_form"):
        feedback = st.text_area("Your honest thoughts", value=state.draft,
                                placeholder="Write whatever is on your mind...anything untold,anything you want to say", max_chars=5000)
        submit = st.form_submit_button("Submit Feedback 💌")
    if submit:
        state.draft = feedback
        if not feedback.strip():
            st.warning("PLZ don't leave without saying😔")
        elif time.time() - state.get("last_sent_at", 0) < 30:
            st.warning("Please wait before submitting again.")
        else:
            go("sending")

# ---------- 4. Sending (form is hidden, so no double clicks) ----------
elif state.screen == "sending":
    try:
        with st.spinner("Appending feedback..."):
            send_feedback(state.name, state.draft.strip())
    except Exception:
        state.error = "Email delivery failed. Please try again later."
        go("feedback")
    state.last_sent_at = time.time()
    state.draft = ""
    go("promise")

# ---------- Promise ----------
elif state.screen == "promise":
    st.markdown(PROMISE_LOOK, unsafe_allow_html=True)
    lanterns()
    st.markdown('<div class="ring">🤞</div>', unsafe_allow_html=True)
    st.title("The Promise Corner")
    st.success("Your feedback has been delivered.")

    if state.story == "abs.html":
        st.markdown("""<div class="scroll"><p>A promise I remember</p>
<p class="big">"When anyone of us leaves the school, we would just tell once."</p>
<p><i>This may be a lame promise but meant a lot to me</i></p><span class="seal">💌</span></div>""",
                    unsafe_allow_html=True)

    card("Before the new year begins, would you like to leave a promise? Big, small or silly. Only if you want to.")
    ideas = ["I promise to stay in touch.", "I promise to be honest with you.", "I promise to cheer for you."]
    for column, idea in zip(st.columns(3), ideas):
        column.button(idea, on_click=use_idea, args=(idea,), use_container_width=True)

    with st.form("promise_form"):
        promise = st.text_area("Your promise", key="promise_text", max_chars=500,
                               placeholder="This year, I promise...")
        seal = st.form_submit_button("Seal my promise ✨")

    if seal:
        if not promise.strip():
            st.warning("Write a promise first, or skip.")
        else:
            try:
                with st.spinner("Sealing your promise..."):
                    send_feedback(state.name, "A PROMISE FOR THE NEW YEAR:\n" + promise.strip(),
                                  subject= f"Promise from {state.name}")
                state.sealed = promise.strip()
                go("success")
            except Exception:
                st.error("Your promise could not be sent. Please try again.")
    

# ---------- 5. Success ----------
elif state.screen == "success":
    st.balloons()
    st.title("Feedback Received!")
    if state.get("sealed"):
        st.markdown(PROMISE_LOOK, unsafe_allow_html=True)
        lanterns()
        st.markdown(f'<div class="rise">🏮</div><div class="scroll"><p>Your promise is sealed</p>'
                    f'<p class="big">{html.escape(state.sealed)}</p><span class="seal">✨</span></div>',
                    unsafe_allow_html=True)
    card("Thank you for taking the time to share your thoughts. Your words have reached the right place!")
    card("I MADE THIS WITH AI-ASSISTANCE AS I AM STILL LEARNING SOME STUFF BUT THE BACKEND IS DONE BY ME")
    if st.button("Back to start"):
        last = state.get("last_fold")
        state.clear()
        state.last_fold = last
        st.rerun()

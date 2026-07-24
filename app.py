import base64
import io

import streamlit as st
from PIL import Image

from db import (
    get_meta, set_her_birthday, add_wish, get_wishes,
    add_essay_line, get_essay_lines, add_photo, get_photos,
)
from theme import CSS

st.set_page_config(page_title="For Savita", page_icon="🎉", layout="centered")
st.markdown(CSS, unsafe_allow_html=True)

PASSWORD = "balance"
MAX_PHOTO_WIDTH = 1200

# ---------------- session defaults ----------------
for key, default in {
    "role": None,
    "authenticated": False,
    "just_answered": False,
    "revealed_card": None,
}.items():
    if key not in st.session_state:
        st.session_state[key] = default


# ---------------- birthday messages ----------------
def coax_message():
    st.markdown("### 😅 Okay, confession time...")
    st.write(
        "Feeling like that terrible boyfriend who fails to make efforts on "
        "his part and defends himself saying *'I'm no good with remembering "
        "dates'* — which makes it funny, because neither am I a guy, nor are "
        "we dating! 😅"
    )
    st.write(
        "**Anyway... happy belated birthday, Savita!** 🎉 May you grow up to "
        "become everything you want to become. May you take all the right "
        "steps, and may all the wrong ones simply become part of the learning."
    )
    st.write(
        "*May people respect you, may troubles neglect you, "
        "may angels protect you, may heavens accept you.*"
    )
    st.caption("(not original — I suck at poetry — borrowed from Ben Stokes' tattoo)")


def wish_message():
    st.markdown("### 🎂 Happy Birthday, Savita!")
    st.write(
        "*May people respect you,*  \n"
        "*may troubles neglect you,*  \n"
        "*may angels protect you,*  \n"
        "*may heavens accept you!*"
    )
    st.write(
        "Wishing you a very happy birthday, Savita — may you grow up to "
        "become everything you want to become. May you take all the right "
        "steps, and may all the wrong ones simply become part of the learning."
    )


# ---------------- screens ----------------
def role_picker():
    st.title("🎉 A little something for someone special")
    st.write("Before we begin — who's this?")
    c1, c2 = st.columns(2)
    with c1:
        if st.button("👑 I'm Savita", use_container_width=True):
            st.session_state.role = "savita"
            st.rerun()
    with c2:
        if st.button("🎈 I'm one of her friends", use_container_width=True):
            st.session_state.role = "friend"
            st.rerun()


def savita_gate():
    st.title("👑 Hi Savita")
    st.write("Prove it — what's the password?")
    with st.form("password_form"):
        pw = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Enter")
    if submitted:
        if pw.strip().lower() == PASSWORD:
            st.session_state.authenticated = True
            st.rerun()
        else:
            st.error("Nope, try again.")
    if st.button("⬅ back"):
        st.session_state.role = None
        st.rerun()


def ask_birthday():
    st.title("One question first...")
    st.write("When's your birthday? (be honest 👀)")
    c1, c2 = st.columns(2)
    if c1.button("The 23rd", use_container_width=True):
        set_her_birthday(23)
        st.session_state.just_answered = "coax"
        st.rerun()
    if c2.button("The 24th", use_container_width=True):
        set_her_birthday(24)
        st.session_state.just_answered = "wish"
        st.rerun()


def _resize_and_encode(uploaded_file) -> str:
    """Resizes an uploaded image down to a sane width and returns base64 JPEG."""
    img = Image.open(uploaded_file).convert("RGB")
    if img.width > MAX_PHOTO_WIDTH:
        ratio = MAX_PHOTO_WIDTH / img.width
        img = img.resize((MAX_PHOTO_WIDTH, int(img.height * ratio)))
    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=85)
    return base64.b64encode(buf.getvalue()).decode()


def render_memories():
    photos = get_photos()
    if not photos:
        st.info("No photos yet — friends can add some from the 'Add a memory' tab!")
        return
    cols = st.columns(2)
    for i, p in enumerate(photos):
        rot = "rot-l" if i % 2 == 0 else "rot-r"
        with cols[i % 2]:
            st.markdown(
                f'<div class="polaroid-wrap"><div class="polaroid {rot}">'
                f'<img src="data:{p["content_type"]};base64,{p["data_b64"]}"/></div></div>',
                unsafe_allow_html=True,
            )
            if p.get("caption"):
                st.caption(p["caption"])


def savita_dashboard():
    if st.session_state.just_answered == "coax":
        coax_message()
        st.divider()
        if st.button("Continue →"):
            st.session_state.just_answered = False
            st.rerun()
        return
    if st.session_state.just_answered == "wish":
        wish_message()
        st.divider()
        if st.button("Continue →"):
            st.session_state.just_answered = False
            st.rerun()
        return

    st.title("👑 Savita's Corner")
    tab1, tab2, tab3 = st.tabs(["✨ What makes you awesome", "💌 Wishes", "📸 Memories"])

    with tab1:
        lines = get_essay_lines()
        if not lines:
            st.info("No one's written anything yet — check back soon!")
        else:
            for item in lines:
                st.markdown(
                    f'<div class="essay-line">{item["line"]} '
                    f'<span class="author">— {item["author"]}</span></div>',
                    unsafe_allow_html=True,
                )

    with tab2:
        wishes = get_wishes()
        if not wishes:
            st.info("No wishes yet — your friends are probably still typing 😄")
        else:
            cols = st.columns(3)
            for i, w in enumerate(wishes):
                with cols[i % 3]:
                    if st.button(f"💌 {w['name']}", key=f"card_{i}", use_container_width=True):
                        st.session_state.revealed_card = i
            if st.session_state.revealed_card is not None:
                w = wishes[st.session_state.revealed_card]
                st.divider()
                st.markdown(
                    f'<div class="wish-card"><b>From {w["name"]}:</b><br>{w["message"]}</div>',
                    unsafe_allow_html=True,
                )

    with tab3:
        render_memories()


def friends_page():
    st.title("🎈 Hey there, friend!")
    st.write("Leave a wish for Savita, and/or add a line to her 'awesome' essay.")

    tab1, tab2, tab3 = st.tabs(["💌 Leave a wish", "✨ Add to her essay", "📸 Add a memory"])

    with tab1:
        with st.form("wish_form", clear_on_submit=True):
            name = st.text_input("Your name")
            msg = st.text_area("Your wish for Savita")
            submitted = st.form_submit_button("Save my wish")
        if submitted:
            if name.strip() and msg.strip():
                add_wish(name, msg)
                st.success("Saved! Savita will see this on her page 🎉")
            else:
                st.warning("Please fill in both your name and your wish.")

    with tab2:
        st.caption("What makes Savita awesome? Add a line — you can add to this, but you can't remove anyone else's line!")
        lines = get_essay_lines()
        if lines:
            for item in lines:
                st.markdown(
                    f'<div class="essay-line">{item["line"]} '
                    f'<span class="author">— {item["author"]}</span></div>',
                    unsafe_allow_html=True,
                )
        with st.form("essay_form", clear_on_submit=True):
            author = st.text_input("Your name", key="essay_author")
            line = st.text_input("Your line")
            submitted2 = st.form_submit_button("Add my line")
        if submitted2:
            if author.strip() and line.strip():
                add_essay_line(author, line)
                st.success("Added!")
                st.rerun()
            else:
                st.warning("Please fill in both your name and your line.")

    with tab3:
        st.caption("Add a photo memory of Savita — it'll show up on her Memories tab.")
        with st.form("photo_form", clear_on_submit=True):
            uploaded = st.file_uploader("Choose a photo", type=["jpg", "jpeg", "png"])
            caption = st.text_input("Caption (optional)")
            submitted3 = st.form_submit_button("Upload")
        if submitted3:
            if uploaded is not None:
                data_b64 = _resize_and_encode(uploaded)
                add_photo(uploaded.name, "image/jpeg", data_b64, caption)
                st.success("Photo added!")
            else:
                st.warning("Please choose a photo first.")

    st.divider()
    if st.button("⬅ back"):
        st.session_state.role = None
        st.rerun()


# ---------------- routing ----------------
if st.session_state.role is None:
    role_picker()
elif st.session_state.role == "friend":
    friends_page()
elif st.session_state.role == "savita":
    if not st.session_state.authenticated:
        savita_gate()
    else:
        meta = get_meta()
        if not meta.get("her_birthday"):
            ask_birthday()
        else:
            savita_dashboard()
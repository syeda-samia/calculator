
import streamlit as st

st.set_page_config(page_title="iPhone Calculator", layout="centered")

# ---------- CSS ----------
st.markdown("""
<style>
body { background-color: #000000; }

.calc-container {
    width: 100%;
    max-width: 320px;
    margin: 40px auto;
}

.display {
    background-color: black;
    color: white;
    font-size: 44px;
    display: flex;
    justify-content: flex-end;
    align-items: center;
    height: 70px;
    border-radius: 12px;
    margin-bottom: 12px;
    padding: 0 12px;
    overflow-x: auto;
    white-space: nowrap;
}
.display::-webkit-scrollbar { display: none; }

button {
    background-color: #333333 !important;
    color: white !important;
    border-radius: 50% !important;
    height: 65px !important;
    width: 65px !important;
    font-size: 20px !important;
    margin: 6px !important;
}
button[kind="primary"] {
    background-color: #ff9500 !important;
}

/* ---- FORCE 4 COLUMNS ON MOBILE ---- */
div[data-testid="stHorizontalBlock"] {
    display: flex !important;
    flex-wrap: nowrap !important;
    justify-content: center !important;
    gap: 8px !important;
}

div[data-testid="column"] {
    flex: 1 1 25% !important;
    min-width: 25% !important;
    max-width: 25% !important;
}
</style>
""", unsafe_allow_html=True)

# ---------- Session State ----------
if "expression" not in st.session_state:
    st.session_state.expression = ""
if "display" not in st.session_state:
    st.session_state.display = ""
if "result_shown" not in st.session_state:
    st.session_state.result_shown = False

# ---------- Functions ----------
def add(value, show=None):
    if st.session_state.result_shown:
        st.session_state.expression = ""
        st.session_state.display = ""
        st.session_state.result_shown = False

    show = show if show else value
    st.session_state.expression += str(value)
    st.session_state.display += str(show)

def clear():
    st.session_state.expression = ""
    st.session_state.display = ""
    st.session_state.result_shown = False

def delete():
    st.session_state.expression = st.session_state.expression[:-1]
    st.session_state.display = st.session_state.display[:-1]

def calculate():
    try:
        result = str(eval(st.session_state.expression))
        st.session_state.expression = result
        st.session_state.display = result
        st.session_state.result_shown = True
    except:
        st.session_state.expression = ""
        st.session_state.display = "Error"
        st.session_state.result_shown = True

# ---------- UI ----------
st.markdown('<div class="calc-container">', unsafe_allow_html=True)

st.markdown(
    f'<div class="display">{st.session_state.display or "0"}</div>',
    unsafe_allow_html=True
)

# Row 1
r1 = st.columns(4)
if st.session_state.expression == "" or st.session_state.result_shown:
    r1[0].button("AC", on_click=clear, key="ac")
else:
    r1[0].button("⌫", on_click=delete, key="del")

r1[1].button("+/-", on_click=lambda: add("*-1"), key="neg")
r1[2].button("%", on_click=lambda: add("/100"), key="percent")
r1[3].button("÷", on_click=lambda: add("/", "÷"), key="div", type="primary")

# Row 2
r2 = st.columns(4)
r2[0].button("7", on_click=lambda: add("7"), key="7")
r2[1].button("8", on_click=lambda: add("8"), key="8")
r2[2].button("9", on_click=lambda: add("9"), key="9")
r2[3].button("×", on_click=lambda: add("*", "×"), key="mul", type="primary")

# Row 3
r3 = st.columns(4)
r3[0].button("4", on_click=lambda: add("4"), key="4")
r3[1].button("5", on_click=lambda: add("5"), key="5")
r3[2].button("6", on_click=lambda: add("6"), key="6")
r3[3].button("−", on_click=lambda: add("-"), key="sub", type="primary")

# Row 4
r4 = st.columns(4)
r4[0].button("1", on_click=lambda: add("1"), key="1")
r4[1].button("2", on_click=lambda: add("2"), key="2")
r4[2].button("3", on_click=lambda: add("3"), key="3")
r4[3].button("+", on_click=lambda: add("+"), key="add", type="primary")

# Row 5
r5 = st.columns(4)
r5[1].button("0", on_click=lambda: add("0"), key="0")
r5[2].button(".", on_click=lambda: add("."), key="dot")
r5[3].button("=", on_click=calculate, key="eq", type="primary")

st.markdown('</div>', unsafe_allow_html=True)
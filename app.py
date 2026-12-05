import streamlit as st
import streamlit.components.v1 as components
from formuls import (
    square,
    v_cone,
    circle,
    trapezoid,
    cylinder,
    tricutnik,
    parallelogram,
    diamond,
)

st.set_page_config(page_title="Калькулятор фігур", page_icon="🌸", layout="centered")

st.markdown(
    """
    <style>
    .stApp {
        background: radial-gradient(circle at center, #1e1b24 0%, #0b0910 100%);
        color: #f1eef5;
        font-family: 'Helvetica Neue', sans-serif;
    }

    .stApp::before {
        content: '';
        position: fixed;
        top: 0;
        left: 0;
        width: 350px;
        height: 100%;
        background-image:
            url('https://raw.githubusercontent.com/DiminishOnMe/SAKURA/master/sakura.png'),
            radial-gradient(circle at 10% 20%, rgba(236, 72, 153, 0.06) 0%, rgba(139, 92, 246, 0.03) 40%);
        background-size: contain;
        background-repeat: no-repeat;
        background-position: left center;
        pointer-events: none;
        z-index: 1;
    }

    .block-container {
        max-width: 650px;
        margin-top: 2rem;
        background: rgba(46, 37, 57, 0.55);
        border: 1px solid rgba(236, 72, 153, 0.15);
        border-radius: 24px;
        padding: 2.5rem 3rem;
        box-shadow: 0 15px 35px rgba(0, 0, 0, 0.4), inset 0 1px 1px rgba(255, 255, 255, 0.05);
        z-index: 2;
        position: relative;
    }

    h1 {
        text-align: center;
        font-weight: 800 !important;
        letter-spacing: -0.5px;
        color: #f9a8d4;
        margin-bottom: 1.5rem !important;
    }

    [data-testid="stSelectbox"] label,
    [data-testid="stNumberInput"] label {
        color: #d8b4fe;
        font-weight: 600;
    }

    [data-testid="stSelectbox"] > div,
    [data-testid="stNumberInput"] > div {
        background: rgba(30, 27, 36, 0.8);
        border: 1px solid rgba(236, 72, 153, 0.3);
        border-radius: 10px;
        color: #f1eef5;
    }

    .stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #ec4899 0%, #8b5cf6 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 1.2rem;
        font-size: 1.1rem;
        font-weight: 700;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(236, 72, 153, 0.3);
        margin-top: 1rem;
    }

    .stButton > button:hover {
        filter: brightness(1.15);
        box-shadow: 0 6px 20px rgba(236, 72, 153, 0.5);
        transform: translateY(-1px);
    }

    [data-testid="stSuccessMessage"] {
        background-color: rgba(167, 243, 208, 0.1);
        border: 1px solid rgba(167, 243, 208, 0.3);
        color: #a7f3d0;
        border-radius: 12px;
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

components.html(
    """
    <script>
    (function() {
        const doc = window.parent.document;
        if (doc.getElementById('sakura-petals-layer')) return;

        const style = doc.createElement('style');
        style.id = 'sakura-petals-style';
        style.textContent = `
            #sakura-petals-layer {
                position: fixed;
                inset: 0;
                pointer-events: none;
                overflow: hidden;
                z-index: 1;
            }
            .sakura-petal {
                position: fixed;
                top: -24px;
                border-radius: 14px 2px 14px 2px;
                background: linear-gradient(135deg, #fbcfe8 0%, #f472b6 75%, #ec4899 100%);
                opacity: 0.85;
                box-shadow: 0 0 8px rgba(244, 114, 182, 0.35);
                animation-name: petal-fall;
                animation-timing-function: linear;
                animation-iteration-count: infinite;
            }
            @keyframes petal-fall {
                0% {
                    transform: translate3d(0, -20px, 0) rotate(0deg);
                    opacity: 0;
                }
                10% {
                    opacity: 0.9;
                }
                50% {
                    transform: translate3d(45px, 50vh, 0) rotate(180deg);
                }
                100% {
                    transform: translate3d(90px, 105vh, 0) rotate(360deg);
                    opacity: 0;
                }
            }
        `;
        doc.head.appendChild(style);

        const layer = doc.createElement('div');
        layer.id = 'sakura-petals-layer';

        const count = 24;
        for (let i = 0; i < count; i++) {
            const petal = doc.createElement('div');
            petal.className = 'sakura-petal';
            const size = 9 + Math.random() * 8;
            petal.style.width = `${size}px`;
            petal.style.height = `${size * 0.72}px`;
            petal.style.left = `${Math.random() * 95}%`;
            petal.style.animationDuration = `${7 + Math.random() * 7}s`;
            petal.style.animationDelay = `${-Math.random() * 10}s`;
            layer.appendChild(petal);
        }

        doc.body.appendChild(layer);
    })();
    </script>
    """,
    height=0,
    width=0,
)

st.title("🌸 Калькулятор фігур")

fig = st.selectbox(
    "Оберіть фігуру:",
    [
        "Площа прямокутника",
        "Об'єм конуса",
        "Площа кола",
        "Площа трапеції",
        "Об'єм циліндра",
        "Площа трикутника",
        "Площа паралелограма",
        "Площа ромба",
    ],
)

if fig == "Площа прямокутника":
    a = st.number_input("Сторона a", value=1.0)
    b = st.number_input("Сторона b", value=1.0)
    if st.button("Порахувати"):
        st.success(f"Площа: {square(a, b)} см2")

elif fig == "Об'єм конуса":
    r = st.number_input("Радіус r", value=1.0)
    h = st.number_input("Висота h", value=1.0)
    if st.button("Порахувати"):
        st.success(f"Об'єм: {v_cone(r, h)} см3")

elif fig == "Площа кола":
    r = st.number_input("Радіус r", value=1.0)
    if st.button("Порахувати"):
        st.success(f"Площа: {circle(r)} см2")

elif fig == "Площа трапеції":
    a = st.number_input("Основа a", value=1.0)
    b = st.number_input("Основа b", value=1.0)
    h = st.number_input("Висота h", value=1.0)
    if st.button("Порахувати"):
        st.success(f"Площа: {trapezoid(a, b, h)} см2")

elif fig == "Об'єм циліндра":
    r = st.number_input("Радіус r", value=1.0)
    h = st.number_input("Висота h", value=1.0)
    if st.button("Порахувати"):
        st.success(f"Об'єм: {cylinder(r, h)} см3")

elif fig == "Площа трикутника":
    a = st.number_input("Основа a", value=1.0)
    b = st.number_input("Висота b", value=1.0)
    if st.button("Порахувати"):
        st.success(f"Площа: {tricutnik(a, b)} см2")

elif fig == "Площа паралелограма":
    a = st.number_input("Сторона a", value=1.0)
    h = st.number_input("Висота h", value=1.0)
    if st.button("Порахувати"):
        st.success(f"Площа: {parallelogram(a, h)} см2")

elif fig == "Площа ромба":
    a = st.number_input("Діагональ / сторона a", value=1.0)
    h = st.number_input("Діагональ / висота h", value=1.0)
    if st.button("Порахувати"):
        st.success(f"Площа: {diamond(a, h)} см2")
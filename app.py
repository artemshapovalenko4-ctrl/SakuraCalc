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
        if (doc.getElementById('sakura-scene-layer')) return;

        const style = doc.createElement('style');
        style.id = 'sakura-scene-style';
        style.textContent = `
            #sakura-scene-layer {
                position: fixed;
                inset: 0;
                pointer-events: none;
                overflow: hidden;
                z-index: 1;
            }
            #sakura-tree-wrap {
                position: fixed;
                left: -25px;
                bottom: -15px;
                width: min(44vw, 500px);
                height: min(82vh, 720px);
                opacity: 0.92;
                filter: drop-shadow(0 0 24px rgba(244, 114, 182, 0.16));
            }
            .sakura-petal {
                position: fixed;
                top: -24px;
                border-radius: 14px 2px 14px 2px;
                background: linear-gradient(135deg, #fce7f3 0%, #f472b6 70%, #db2777 100%);
                opacity: 0.88;
                box-shadow: 0 0 8px rgba(244, 114, 182, 0.35);
                animation-name: petal-fall;
                animation-timing-function: linear;
                animation-iteration-count: infinite;
            }
            @keyframes petal-fall {
                0% {
                    transform: translate3d(0, -10px, 0) rotate(0deg);
                    opacity: 0;
                }
                12% {
                    opacity: 0.92;
                }
                50% {
                    transform: translate3d(65px, 48vh, 0) rotate(180deg);
                }
                100% {
                    transform: translate3d(135px, 104vh, 0) rotate(360deg);
                    opacity: 0;
                }
            }
            @media (max-width: 768px) {
                #sakura-tree-wrap {
                    width: 240px;
                    height: 360px;
                    opacity: 0.55;
                }
            }
        `;
        doc.head.appendChild(style);

        const layer = doc.createElement('div');
        layer.id = 'sakura-scene-layer';

        const treeWrap = doc.createElement('div');
        treeWrap.id = 'sakura-tree-wrap';
        treeWrap.innerHTML = `
            <svg viewBox="0 0 420 620" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
                <defs>
                    <linearGradient id="trunkGrad" x1="0%" y1="0%" x2="100%" y2="0%">
                        <stop offset="0%" stop-color="#2a1921"/>
                        <stop offset="55%" stop-color="#472836"/>
                        <stop offset="100%" stop-color="#1e1118"/>
                    </linearGradient>
                    <radialGradient id="blossomPink" cx="40%" cy="35%" r="65%">
                        <stop offset="0%" stop-color="#fbcfe8"/>
                        <stop offset="55%" stop-color="#f472b6"/>
                        <stop offset="100%" stop-color="#be185d"/>
                    </radialGradient>
                    <radialGradient id="blossomSoft" cx="45%" cy="35%" r="65%">
                        <stop offset="0%" stop-color="#fdf2f8"/>
                        <stop offset="60%" stop-color="#f9a8d4"/>
                        <stop offset="100%" stop-color="#db2777"/>
                    </radialGradient>
                </defs>

                <!-- Ствол и ветки -->
                <path d="M45 620 C75 510, 108 420, 122 300 C130 230, 110 175, 70 135 L86 124 C122 162, 138 202, 145 245 C185 195, 235 162, 295 142 L303 160 C244 180, 196 214, 158 268 C195 256, 238 255, 282 266 L276 285 C232 275, 190 278, 152 294 C142 395, 122 505, 105 620 Z" fill="url(#trunkGrad)"/>
                <path d="M124 275 C95 245, 55 232, 18 232 L22 215 C60 215, 98 228, 132 256 Z" fill="url(#trunkGrad)"/>

                <!-- Крона сакуры -->
                <circle cx="80" cy="128" r="56" fill="url(#blossomPink)"/>
                <circle cx="135" cy="95" r="68" fill="url(#blossomSoft)"/>
                <circle cx="205" cy="88" r="74" fill="url(#blossomPink)"/>
                <circle cx="278" cy="118" r="64" fill="url(#blossomSoft)"/>
                <circle cx="322" cy="158" r="52" fill="url(#blossomPink)"/>
                <circle cx="42" cy="218" r="48" fill="url(#blossomSoft)"/>
                <circle cx="105" cy="175" r="62" fill="url(#blossomSoft)"/>
                <circle cx="178" cy="155" r="66" fill="url(#blossomPink)"/>
                <circle cx="248" cy="172" r="58" fill="url(#blossomSoft)"/>
                <circle cx="295" cy="268" r="46" fill="url(#blossomSoft)"/>
                <circle cx="242" cy="252" r="42" fill="url(#blossomPink)"/>

                <!-- Небольшие цветочки-акценты -->
                <circle cx="155" cy="70" r="7" fill="#fff1f2" opacity="0.85"/>
                <circle cx="225" cy="112" r="6" fill="#fff1f2" opacity="0.8"/>
                <circle cx="95" cy="145" r="6" fill="#fff1f2" opacity="0.75"/>
                <circle cx="275" cy="145" r="7" fill="#fff1f2" opacity="0.85"/>
                <circle cx="195" cy="195" r="5" fill="#fff1f2" opacity="0.75"/>
            </svg>
        `;
        layer.appendChild(treeWrap);

        const count = 28;
        for (let i = 0; i < count; i++) {
            const petal = doc.createElement('div');
            petal.className = 'sakura-petal';
            const size = 9 + Math.random() * 8;
            petal.style.width = `${size}px`;
            petal.style.height = `${size * 0.72}px`;
            petal.style.left = `${4 + Math.random() * 78}%`;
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
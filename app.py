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
        const oldLayer = doc.getElementById('sakura-realistic-layer');
        if (oldLayer) oldLayer.remove();
        const oldStyle = doc.getElementById('sakura-realistic-style');
        if (oldStyle) oldStyle.remove();

        const style = doc.createElement('style');
        style.id = 'sakura-realistic-style';
        style.textContent = `
            #sakura-realistic-layer {
                position: fixed;
                inset: 0;
                pointer-events: none;
                overflow: hidden;
                z-index: 1;
            }
            #sakura-canvas {
                width: 100%;
                height: 100%;
                display: block;
            }
        `;
        doc.head.appendChild(style);

        const layer = doc.createElement('div');
        layer.id = 'sakura-realistic-layer';

        const canvas = doc.createElement('canvas');
        canvas.id = 'sakura-canvas';
        layer.appendChild(canvas);
        doc.body.appendChild(layer);

        const ctx = canvas.getContext('2d');

        function mulberry32(seed) {
            return function() {
                let t = seed += 0x6D2B79F5;
                t = Math.imul(t ^ (t >>> 15), t | 1);
                t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
                return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
            };
        }

        let width = 0;
        let height = 0;
        let dpr = 1;
        let treeBuffer = document.createElement('canvas');
        let canopyPoints = [];
        let fallingPetals = [];

        function drawBarkStroke(bctx, x1, y1, cx, cy, x2, y2, w1, w2) {
            const steps = 18;
            for (let i = 0; i < steps; i++) {
                const t0 = i / steps;
                const t1 = (i + 1) / steps;
                const mt0 = 1 - t0;
                const mt1 = 1 - t1;

                const px0 = mt0 * mt0 * x1 + 2 * mt0 * t0 * cx + t0 * t0 * x2;
                const py0 = mt0 * mt0 * y1 + 2 * mt0 * t0 * cy + t0 * t0 * y2;
                const px1 = mt1 * mt1 * x1 + 2 * mt1 * t1 * cx + t1 * t1 * x2;
                const py1 = mt1 * mt1 * y1 + 2 * mt1 * t1 * cy + t1 * t1 * y2;

                const w = w1 + (w2 - w1) * t0;
                const grad = bctx.createLinearGradient(px0 - w * 0.6, py0, px1 + w * 0.6, py1);
                grad.addColorStop(0, '#271915');
                grad.addColorStop(0.45, '#4b3329');
                grad.addColorStop(0.75, '#644639');
                grad.addColorStop(1, '#211411');

                bctx.strokeStyle = grad;
                bctx.lineWidth = Math.max(0.8, w);
                bctx.lineCap = 'round';
                bctx.beginPath();
                bctx.moveTo(px0, py0);
                bctx.lineTo(px1, py1);
                bctx.stroke();

                if (w > 5 && i % 2 === 0) {
                    bctx.strokeStyle = 'rgba(22, 12, 10, 0.35)';
                    bctx.lineWidth = Math.max(0.7, w * 0.12);
                    bctx.beginPath();
                    bctx.moveTo(px0 - w * 0.14, py0);
                    bctx.lineTo(px1 - w * 0.08, py1 + 2);
                    bctx.stroke();
                }
            }
        }

        function drawBlossom(bctx, x, y, r, rot, palette) {
            bctx.save();
            bctx.
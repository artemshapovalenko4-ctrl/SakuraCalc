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

st.set_page_config(page_title="SakuraCalc", page_icon="🌸", layout="centered")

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
            bctx.translate(x, y);
            bctx.rotate(rot);

            for (let p = 0; p < 5; p++) {
                bctx.save();
                bctx.rotate((p * Math.PI * 2) / 5);
                bctx.beginPath();
                bctx.moveTo(0, 0);
                bctx.bezierCurveTo(-r * 0.42, -r * 0.35, -r * 0.44, -r * 0.92, -r * 0.08, -r);
                bctx.lineTo(0, -r * 0.84);
                bctx.lineTo(r * 0.08, -r);
                bctx.bezierCurveTo(r * 0.44, -r * 0.92, r * 0.42, -r * 0.35, 0, 0);
                bctx.closePath();

                const g = bctx.createRadialGradient(0, -r * 0.2, r * 0.05, 0, -r * 0.55, r);
                g.addColorStop(0, palette[0]);
                g.addColorStop(0.6, palette[1]);
                g.addColorStop(1, palette[2]);
                bctx.fillStyle = g;
                bctx.fill();
                bctx.restore();
            }

            bctx.fillStyle = '#881337';
            bctx.beginPath();
            bctx.arc(0, 0, Math.max(0.9, r * 0.14), 0, Math.PI * 2);
            bctx.fill();

            bctx.fillStyle = '#fde68a';
            for (let s = 0; s < 5; s++) {
                const a = (s * Math.PI * 2) / 5 + 0.3;
                bctx.beginPath();
                bctx.arc(Math.cos(a) * r * 0.22, Math.sin(a) * r * 0.22, Math.max(0.5, r * 0.06), 0, Math.PI * 2);
                bctx.fill();
            }
            bctx.restore();
        }

        function drawSinglePetal(pctx, x, y, size, rot, flip, alpha, tone) {
            pctx.save();
            pctx.globalAlpha = alpha;
            pctx.translate(x, y);
            pctx.rotate(rot);
            pctx.scale(1, flip);

            pctx.beginPath();
            pctx.moveTo(0, size * 0.5);
            pctx.bezierCurveTo(-size * 0.58, size * 0.15, -size * 0.52, -size * 0.48, -size * 0.1, -size * 0.55);
            pctx.lineTo(0, -size * 0.38);
            pctx.lineTo(size * 0.1, -size * 0.55);
            pctx.bezierCurveTo(size * 0.52, -size * 0.48, size * 0.58, size * 0.15, 0, size * 0.5);
            pctx.closePath();

            const grad = pctx.createLinearGradient(0, size * 0.5, 0, -size * 0.55);
            grad.addColorStop(0, tone[0]);
            grad.addColorStop(0.65, tone[1]);
            grad.addColorStop(1, tone[2]);
            pctx.fillStyle = grad;
            pctx.fill();
            pctx.restore();
        }

        function buildTree() {
            treeBuffer.width = Math.max(1, Math.floor(width * dpr));
            treeBuffer.height = Math.max(1, Math.floor(height * dpr));
            const bctx = treeBuffer.getContext('2d');
            bctx.setTransform(dpr, 0, 0, dpr, 0, 0);
            bctx.clearRect(0, 0, width, height);

            const rand = mulberry32(20261205);
            canopyPoints = [];

            const mobile = width < 768;
            const scale = mobile ? Math.min(width / 520, 0.62) : Math.min(width / 1380, height / 780, 1.05);
            const baseX = mobile ? width * 0.22 : Math.max(165 * scale, width * 0.16);
            const baseY = height - 8;

            const groundGlow = bctx.createRadialGradient(baseX, baseY, 10 * scale, baseX, baseY, 210 * scale);
            groundGlow.addColorStop(0, 'rgba(244, 114, 182, 0.24)');
            groundGlow.addColorStop(0.55, 'rgba(190, 24, 93, 0.08)');
            groundGlow.addColorStop(1, 'rgba(11, 9, 16, 0)');
            bctx.fillStyle = groundGlow;
            bctx.beginPath();
            bctx.ellipse(baseX, baseY - 4, 210 * scale, 34 * scale, 0, 0, Math.PI * 2);
            bctx.fill();

            drawBarkStroke(bctx, baseX - 6 * scale, baseY - 12 * scale, baseX - 36 * scale, baseY - 2 * scale, baseX - 68 * scale, baseY + 4, 15 * scale, 3 * scale);
            drawBarkStroke(bctx, baseX + 6 * scale, baseY - 12 * scale, baseX + 34 * scale, baseY - 1 * scale, baseX + 66 * scale, baseY + 4, 14 * scale, 3 * scale);
            drawBarkStroke(bctx, baseX, baseY - 10 * scale, baseX - 10 * scale, baseY, baseX - 24 * scale, baseY + 5, 11 * scale, 2.5 * scale);

            const midX = baseX + 24 * scale;
            const midY = baseY - 120 * scale;
            const forkX = baseX - 4 * scale;
            const forkY = baseY - 245 * scale;

            drawBarkStroke(bctx, baseX, baseY - 6 * scale, midX, midY, forkX, forkY, 32 * scale, 18 * scale);

            const tips = [];
            function branch(x, y, len, angle, thick, depth) {
                const bend = (rand() - 0.5) * 0.36;
                const cx = x + Math.cos(angle + bend) * (len * 0.52);
                const cy = y + Math.sin(angle + bend) * (len * 0.52);
                const ex = x + Math.cos(angle) * len;
                const ey = y + Math.sin(angle) * len;

                drawBarkStroke(bctx, x, y, cx, cy, ex, ey, thick, thick * 0.64);

                if (depth <= 2) {
                    tips.push({ x: ex, y: ey, depth });
                    tips.push({ x: cx, y: cy, depth });
                }
                if (depth <= 0) return;

                const spread = 0.34 + rand() * 0.24;
                branch(ex, ey, len * (0.72 + rand() * 0.08), angle - spread, thick * 0.64, depth - 1);
                branch(ex, ey, len * (0.7 + rand() * 0.08), angle + spread * 0.92, thick * 0.62, depth - 1);

                if (depth >= 2 && rand() > 0.35) {
                    branch(cx, cy, len * 0.62, angle + (rand() > 0.5 ? 0.52 : -0.52), thick * 0.52, depth - 2);
                }
            }

            branch(forkX, forkY, 118 * scale, -Math.PI * 0.78, 15 * scale, 4);
            branch(forkX, forkY, 132 * scale, -Math.PI * 0.52, 16 * scale, 4);
            branch(forkX, forkY, 122 * scale, -Math.PI * 0.24, 15 * scale, 4);
            branch(forkX + 8 * scale, forkY + 18 * scale, 96 * scale, -Math.PI * 0.1, 11 * scale, 3);
            branch(forkX - 10 * scale, forkY + 20 * scale, 92 * scale, -Math.PI * 0.9, 11 * scale, 3);

            tips.forEach((pt) => {
                const lower = pt.y > forkY - 125 * scale;
                const rad = (24 + rand() * 24) * scale;
                const g = bctx.createRadialGradient(pt.x, pt.y, 2, pt.x, pt.y, rad);
                if (lower) {
                    g.addColorStop(0, 'rgba(190, 24, 93, 0.36)');
                    g.addColorStop(1, 'rgba(131, 24, 67, 0)');
                } else {
                    g.addColorStop(0, 'rgba(249, 168, 212, 0.34)');
                    g.addColorStop(1, 'rgba(244, 114, 182, 0)');
                }
                bctx.fillStyle = g;
                bctx.beginPath();
                bctx.arc(pt.x, pt.y, rad, 0, Math.PI * 2);
                bctx.fill();
            });

            const deepPalettes = [
                ['#f472b6', '#db2777', '#831843'],
                ['#f9a8d4', '#ec4899', '#9d174d'],
            ];
            const lightPalettes = [
                ['#fff1f2', '#fbcfe8', '#f472b6'],
                ['#fdf2f8', '#f9a8d4', '#ec4899'],
                ['#ffffff', '#fce7f3', '#f472b6'],
            ];

            tips.forEach((pt) => {
                const count = pt.depth === 0 ? 11 : 7;
                for (let i = 0; i < count; i++) {
                    const a = rand() * Math.PI * 2;
                    const dist = rand() * 34 * scale;
                    const fx = pt.x + Math.cos(a) * dist;
                    const fy = pt.y + Math.sin(a) * dist * 0.78;
                    const lower = fy > forkY - 125 * scale;
                    const palette = lower
                        ? deepPalettes[Math.floor(rand() * deepPalettes.length)]
                        : lightPalettes[Math.floor(rand() * lightPalettes.length)];
                    const r = (5.2 + rand() * 6.5) * scale;

                    drawBlossom(bctx, fx, fy, r, rand() * Math.PI * 2, palette);
                    if (rand() > 0.45) {
                        canopyPoints.push({ x: fx, y: fy });
                    }
                }
            });

            const groundTones = [
                ['#fff1f2', '#fbcfe8', '#f472b6'],
                ['#fce7f3', '#f472b6', '#db2777'],
                ['#f9a8d4', '#ec4899', '#9d174d'],
            ];
            for (let i = 0; i < 95; i++) {
                const side = rand() > 0.5 ? 1 : -1;
                const px = baseX + side * (22 + rand() * 175) * scale;
                const py = baseY - 2 - rand() * 20 * scale;
                const tone = groundTones[Math.floor(rand() * groundTones.length)];
                drawSinglePetal(
                    bctx,
                    px,
                    py,
                    (6 + rand() * 7) * scale,
                    (rand() - 0.5) * 1.4,
                    0.45 + rand() * 0.35,
                    0.5 + rand() * 0.4,
                    tone
                );
            }
        }

        const petalTones = [
            ['#fff1f2', '#fbcfe8', '#f472b6'],
            ['#fdf2f8', '#f9a8d4', '#ec4899'],
            ['#fce7f3', '#f472b6', '#be185d'],
        ];

        function spawnPetal(randomProgress) {
            const origin = canopyPoints.length
                ? canopyPoints[Math.floor(Math.random() * canopyPoints.length)]
                : { x: width * 0.16, y: height * 0.35 };

            const p = {
                x: origin.x + (Math.random() - 0.5) * 30,
                y: origin.y + (Math.random() - 0.5) * 20,
                vx: 0.45 + Math.random() * 0.95,
                vy: 0.7 + Math.random() * 1.1,
                size: 6.5 + Math.random() * 7.5,
                rot: Math.random() * Math.PI * 2,
                vrot: (Math.random() - 0.5) * 0.045,
                phase: Math.random() * Math.PI * 2,
                sway: 0.35 + Math.random() * 0.7,
                alpha: 0.65 + Math.random() * 0.3,
                tone: petalTones[Math.floor(Math.random() * petalTones.length)],
            };

            if (randomProgress) {
                const steps = Math.random() * 260;
                p.x += p.vx * steps;
                p.y += p.vy * steps;
                p.rot += p.vrot * steps;
            }
            return p;
        }

        function resize() {
            width = window.parent.innerWidth;
            height = window.parent.innerHeight;
            dpr = Math.min(window.parent.devicePixelRatio || 1, 2);

            canvas.width = Math.max(1, Math.floor(width * dpr));
            canvas.height = Math.max(1, Math.floor(height * dpr));
            ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

            buildTree();
            fallingPetals = Array.from({ length: 42 }, () => spawnPetal(true));
        }

        let rafId = null;
        function animate(time) {
            if (!doc.getElementById('sakura-realistic-layer')) {
                if (rafId) cancelAnimationFrame(rafId);
                return;
            }

            ctx.clearRect(0, 0, width, height);
            ctx.drawImage(treeBuffer, 0, 0, width, height);

            const t = time * 0.0014;
            for (let i = 0; i < fallingPetals.length; i++) {
                const p = fallingPetals[i];
                p.x += p.vx + Math.sin(t + p.phase) * p.sway;
                p.y += p.vy;
                p.rot += p.vrot;

                const flip = 0.35 + 0.65 * Math.abs(Math.cos(t * 1.6 + p.phase));
                drawSinglePetal(ctx, p.x, p.y, p.size, p.rot, flip, p.alpha, p.tone);

                if (p.y > height + 24 || p.x > width + 30) {
                    fallingPetals[i] = spawnPetal(false);
                }
            }

            rafId = requestAnimationFrame(animate);
        }

        window.parent.addEventListener('resize', resize);
        resize();
        rafId = requestAnimationFrame(animate);
    })();
    </script>
    """,
    height=0,
    width=0,
)

st.title("🌸 SakuraCalc")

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
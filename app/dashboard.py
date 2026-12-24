
import streamlit as st
from ultralytics import YOLO
import cv2
import tempfile
import os
from datetime import datetime

from alert_system import generate_alert
from temporal_filter import TemporalFireSmokeFilter

st.set_page_config(
    page_title="FIREWATCH | AI Monitoring",
    page_icon="🔥",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.stApp {
    background: #09111d;
    color: #e5edf5;
}

header[data-testid="stHeader"] {
    background: transparent;
}

section[data-testid="stSidebar"] {
    background: #101d2c;
    border-right: 1px solid #25384d;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

h1, h2, h3 {
    color: #f1f5f9 !important;
}

p, label {
    color: #aebed0;
}

.topbar {
    background: #142438;
    border: 1px solid #29415a;
    border-radius: 12px;
    padding: 20px 24px;
    margin-bottom: 20px;
}

.brand {
    color: #ffffff;
    font-size: 27px;
    font-weight: 800;
    letter-spacing: 1px;
}

.subtitle {
    color: #91a9c0;
    font-size: 13px;
}

.panel {
    background: #122238;
    border: 1px solid #2a4058;
    border-radius: 13px;
    padding: 18px;
    margin-bottom: 15px;
}

.panel-heading {
    font-size: 17px;
    font-weight: 700;
    color: #f1f5f9;
    margin-bottom: 12px;
}

.metric-card {
    background: #152940;
    border: 1px solid #2b435c;
    border-radius: 12px;
    padding: 17px;
    min-height: 105px;
}

.metric-title {
    font-size: 12px;
    color: #91a9c0;
}

.metric-number {
    font-size: 28px;
    color: #ffffff;
    font-weight: 800;
    margin-top: 7px;
}

.live {
    color: #36d399;
    font-weight: bold;
}

div.stButton > button {
    background: #087eaa;
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: bold;
    min-height: 43px;
}

div.stButton > button:hover {
    background: #06a6b5;
    color: white;
}

[data-testid="stFileUploader"] {
    background: #14263c;
    border: 1px dashed #3b5875;
    border-radius: 12px;
    padding: 12px;
}

hr {
    border-color: #263b50;
}
</style>
""", unsafe_allow_html=True)


# ---------------- MODEL ----------------

@st.cache_resource
def load_model():
    return YOLO("models/best.pt")

model = load_model()


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("## 🔥 FIREWATCH AI")
    st.caption("INDUSTRIAL SAFETY MONITORING")

    st.divider()

    st.markdown("### 🖥️ CONTROL PANEL")

    st.markdown("📹 Video Monitoring")
    st.markdown("🔥 Fire Detection")
    st.markdown("🌫️ Smoke Detection")
    st.markdown("📊 Analytics")

    st.divider()

    st.markdown("### ⚙️ MODEL SETTINGS")

    confidence = st.slider(
        "Detection Confidence",
        0.10, 1.00, 0.25, 0.05
    )

    frame_skip = st.selectbox(
        "Frame Sampling",
        [2, 3, 5],
        index=1,
        format_func=lambda x: f"Every {x} frames"
    )

    st.divider()

    st.markdown("### 🧠 AI ENGINE")
    st.success("YOLO11 Loaded")
    st.caption("Classes: Fire | Smoke")

    st.divider()

    st.caption("FIREWATCH AI SYSTEM")
    st.caption("Video analysis mode")


# ---------------- HEADER ----------------

st.markdown("""
<div class="topbar">
    <div class="brand">🔥 FIREWATCH AI</div>
    <div class="subtitle">
        INDUSTRIAL FIRE & SMOKE EARLY WARNING MONITORING SYSTEM
    </div>
</div>
""", unsafe_allow_html=True)

left, right = st.columns([3, 1])

with left:
    st.markdown("### LIVE SURVEILLANCE")

with right:
    st.markdown(
        '<p class="live">● SYSTEM READY</p>',
        unsafe_allow_html=True
    )

st.divider()


# ---------------- TOP METRICS ----------------

m1, m2, m3, m4 = st.columns(4)

fire_metric = m1.empty()
smoke_metric = m2.empty()
frame_metric = m3.empty()
status_metric = m4.empty()

fire_metric.metric("🔥 FIRE DETECTIONS", 0)
smoke_metric.metric("🌫️ SMOKE DETECTIONS", 0)
frame_metric.metric("🎞️ PROCESSED FRAMES", 0)
status_metric.metric("🖥️ SYSTEM", "READY")


# ---------------- MAIN MONITORING AREA ----------------

video_col, alert_col = st.columns([2.3, 1])

with video_col:

    st.markdown("""
    <div class="panel">
        <div class="panel-heading">📹 VIDEO MONITORING SCREEN</div>
    </div>
    """, unsafe_allow_html=True)

    uploaded_video = st.file_uploader(
        "Upload surveillance footage",
        type=["mp4", "avi", "mov"],
        label_visibility="collapsed"
    )

    video_display = st.empty()

    if uploaded_video is not None:
        video_display.video(uploaded_video)
    else:
        st.info("Upload a video to begin AI surveillance.")

    start_detection = st.button(
        "▶ START AI MONITORING",
        type="primary",
        use_container_width=True
    )


with alert_col:

    st.markdown("""
    <div class="panel">
        <div class="panel-heading">🚨 SECURITY ALERT CENTER</div>
    </div>
    """, unsafe_allow_html=True)

    alert_status = st.empty()
    alert_history = st.empty()

    alert_status.info("System waiting for video input.")

    st.markdown("""
    <div class="panel">
        <div class="panel-heading">🧠 DETECTION ENGINE</div>
        <p>Model: YOLO11</p>
        <p>Class 01: 🔥 Fire</p>
        <p>Class 02: 🌫️ Smoke</p>
        <p>Mode: Video analysis</p>
    </div>
    """, unsafe_allow_html=True)


# ---------------- DETECTION PROCESS ----------------

if uploaded_video is not None and start_detection:

    suffix = os.path.splitext(uploaded_video.name)[1]

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=suffix
    ) as temp:
        temp.write(uploaded_video.getvalue())
        video_path = temp.name

    cap = cv2.VideoCapture(video_path)

    fire_count = 0
    smoke_count = 0
    frame_count = 0
    processed_count = 0
    events = []

    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    # Initialize temporal filter for this video
    temporal_filter = TemporalFireSmokeFilter(
        persistence_frames=3,
        growth_threshold=1.10
    )

    st.markdown("### 📈 MONITORING PROGRESS")

    progress = st.progress(0)
    current_frame = st.empty()
    detection_display = st.empty()

    try:

        while cap.isOpened():

            success, frame = cap.read()

            if not success:
                break

            frame_count += 1

            if frame_count % frame_skip != 0:
                continue

            height, width = frame.shape[:2]

            scale = min(640 / width, 640 / height, 1)

            if scale < 1:
                frame = cv2.resize(
                    frame,
                    (int(width * scale), int(height * scale))
                )

            result = model.predict(
                frame,
                conf=confidence,
                imgsz=640,
                verbose=False
            )[0]

            # Structured detections with bounding-box area
            detections = []

            for box in result.boxes:

                class_name = model.names[int(box.cls[0])].lower()

                x1, y1, x2, y2 = box.xyxy[0].tolist()

                area = max(0, x2 - x1) * max(0, y2 - y1)

                detections.append({
                    "class": class_name,
                    "area": area
                })

            # Raw detection counts
            fire_count += sum(
                1 for item in detections
                if item["class"] == "fire"
            )

            smoke_count += sum(
                1 for item in detections
                if item["class"] == "smoke"
            )

            processed_count += 1

            # Apply temporal persistence and growth filtering
            confirmed_alerts = temporal_filter.update(detections)

            # Generate alerts only for confirmed detections
            alert = generate_alert(confirmed_alerts)

            if "fire" in confirmed_alerts:

                alert_status.error("🚨 DANGER: FIRE DETECTED!")
                status_metric.metric("🖥️ SYSTEM", "DANGER")

                events.insert(0, "🔥 CONFIRMED FIRE ALERT")

            elif "smoke" in confirmed_alerts:

                alert_status.warning("⚠️ WARNING: SMOKE DETECTED")
                status_metric.metric("🖥️ SYSTEM", "WARNING")

                events.insert(0, "🌫️ CONFIRMED SMOKE ALERT")

            else:

                alert_status.success(
                    "✅ SAFE: NO CONFIRMED HAZARD DETECTED"
                )

                status_metric.metric("🖥️ SYSTEM", "SAFE")

            # Update dashboard
            if processed_count % 5 == 0 or frame_count >= total_frames:

                fire_metric.metric("🔥 FIRE DETECTIONS", fire_count)
                smoke_metric.metric("🌫️ SMOKE DETECTIONS", smoke_count)
                frame_metric.metric("🎞️ PROCESSED FRAMES", processed_count)

                progress.progress(
                    min(frame_count / max(total_frames, 1), 1.0)
                )

                current_frame.caption(
                    f"Processing frame {frame_count} of {total_frames}"
                )

                detection_display.image(
                    result.plot(),
                    channels="BGR",
                    use_container_width=True
                )

                alert_history.markdown(
                    "\n".join(
                        f"- {event}" for event in events[:8]
                    ) if events else "No confirmed alerts recorded yet."
                )

        fire_metric.metric("🔥 FIRE DETECTIONS", fire_count)
        smoke_metric.metric("🌫️ SMOKE DETECTIONS", smoke_count)
        frame_metric.metric("🎞️ PROCESSED FRAMES", processed_count)

        progress.progress(1.0)

        st.success("Video analysis completed successfully!")

        st.markdown("### 📋 FINAL ANALYSIS")

        if events:
            if any("FIRE" in event for event in events):
                st.error("Confirmed fire alerts recorded during video analysis.")
            elif any("SMOKE" in event for event in events):
                st.warning("Confirmed smoke alerts recorded during video analysis.")
        else:
            st.success("No confirmed fire or smoke alerts recorded.")

    finally:
        cap.release()

        if os.path.exists(video_path):
            os.remove(video_path)


# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    """
    <div style="text-align:center;color:#71869c;font-size:12px;">
        FIREWATCH AI | POWERED BY YOLO11
        <br>
        Academic project — not a certified life-safety system.
    </div>
    """,
    unsafe_allow_html=True
)

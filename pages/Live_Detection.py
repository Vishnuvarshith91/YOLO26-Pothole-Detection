"""Live Webcam Detection — Dark Theme UI"""
import streamlit as st
import cv2
import numpy as np
from pathlib import Path
import time
from utils.model_utils import YOLODetector
from utils.ui_components import (
    apply_custom_css, create_page_header, create_info_section,
    create_empty_state, create_footer
)

# Page configuration
st.set_page_config(
    page_title="Live Detection — YoloPoth26",
    page_icon="📡",
    layout="wide"
)
apply_custom_css()

# ── Page Header ──
create_page_header("📡", "Live Detection", "Real-time webcam feed with instant detection overlay")

# ── Sidebar: compact controls ──
with st.sidebar:
    create_info_section()
    st.markdown("---")
    st.markdown("#### ⚙️ Controls")
    conf_threshold = st.slider("Confidence", 0.0, 1.0, 0.45, 0.05)
    iou_threshold = st.slider("IoU Threshold", 0.0, 1.0, 0.45, 0.05)
    camera_index = st.number_input("Camera Index", 0, 10, 0)

# ── Load Model ──
@st.cache_resource
def load_model():
    try:
        model_path = "models/best_yolo26.pt"
        if not Path(model_path).exists():
            model_path = "yolo26n-seg.pt"
        detector = YOLODetector(model_path)
        detector.conf_threshold = conf_threshold
        detector.iou_threshold = iou_threshold
        return detector
    except Exception as e:
        st.error(f"Model load failed: {e}")
        return None

detector = load_model()

# ── Control Buttons ──
col1, col2 = st.columns(2, gap="small")
with col1:
    start_button = st.button("▶ Start Webcam", type="primary", use_container_width=True)
with col2:
    stop_button = st.button("■ Stop Webcam", use_container_width=True)

# Session state
if 'webcam_running' not in st.session_state:
    st.session_state.webcam_running = False

if start_button:
    st.session_state.webcam_running = True
if stop_button:
    st.session_state.webcam_running = False

# ── Live Feed ──
if st.session_state.webcam_running and detector:
    st.markdown("---")

    frame_placeholder = st.empty()
    stats_placeholder = st.empty()
    fps_placeholder = st.empty()

    cap = cv2.VideoCapture(camera_index)

    if not cap.isOpened():
        st.error("Could not open webcam. Check your camera index.")
        st.session_state.webcam_running = False
    else:
        frame_count = 0
        start_time = time.time()

        while st.session_state.webcam_running:
            ret, frame = cap.read()
            if not ret:
                st.error("Failed to capture frame")
                break

            detected_frame, stats = detector.detect_webcam_frame(frame)
            detected_frame_rgb = cv2.cvtColor(detected_frame, cv2.COLOR_BGR2RGB)

            frame_placeholder.image(detected_frame_rgb, channels="RGB", use_container_width=True)

            # Live stats
            with stats_placeholder.container():
                frame_count += 1
                elapsed = time.time() - start_time
                fps = frame_count / elapsed if elapsed > 0 else 0

                st.markdown(f"""
                <div class="stats-grid">
                    <div class="stat-card accent-teal">
                        <div class="stat-value">{stats['total_detections']}</div>
                        <div class="stat-label">Detections</div>
                    </div>
                    <div class="stat-card accent-violet">
                        <div class="stat-value">{stats['avg_confidence']:.0%}</div>
                        <div class="stat-label">Confidence</div>
                    </div>
                    <div class="stat-card accent-green">
                        <div class="stat-value">{stats['high_confidence']}</div>
                        <div class="stat-label">High Conf</div>
                    </div>
                    <div class="stat-card accent-yellow">
                        <div class="stat-value">{fps:.1f}</div>
                        <div class="stat-label">FPS</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

            if not st.session_state.webcam_running:
                break

            time.sleep(0.01)

        cap.release()
        st.info("Webcam stopped.")

else:
    create_empty_state(
        "📡",
        "Click Start Webcam to begin",
        "Make sure your webcam is connected and browser camera permissions are granted."
    )

# Back
if st.button("← Back to Home"):
    st.switch_page("app.py")

create_footer()

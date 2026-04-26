"""Image Detection — Dark Theme UI"""
import streamlit as st
import cv2
import numpy as np
from pathlib import Path
from utils.model_utils import YOLODetector
from utils.ui_components import (
    apply_custom_css, create_page_header, create_info_section,
    display_detection_stats, create_empty_state, create_footer
)

st.set_page_config(page_title="Image Detection — YoloPoth26", page_icon="📷", layout="wide")
apply_custom_css()

# ── Page Header ──
create_page_header("📷", "Image Detection", "Upload images for pothole detection and segmentation")

# ── Sidebar: compact controls ──
with st.sidebar:
    create_info_section()
    st.markdown("---")
    st.markdown("#### ⚙️ Controls")
    conf_threshold = st.slider("Confidence", 0.0, 1.0, 0.03, 0.01)
    iou_threshold = st.slider("IoU Threshold", 0.0, 1.0, 0.45, 0.05)

# ── Load Model ──
def load_model(conf, iou):
    model_path = "models/best_yolo26.pt"
    if not Path(model_path).exists():
        st.sidebar.warning("Using pretrained model")
        model_path = "yolo26n.pt"
    try:
        detector = YOLODetector(model_path, config_path="config/config.yaml")
        detector.conf_threshold = conf
        detector.iou_threshold = iou
        return detector
    except Exception as e:
        st.error(f"Model load failed: {e}")
        st.stop()

detector = load_model(conf_threshold, iou_threshold)

# ── File Uploader ──
uploaded_files = st.file_uploader(
    "Drop images here or click to browse",
    type=['jpg', 'jpeg', 'png'],
    accept_multiple_files=True
)

if uploaded_files and detector:
    st.markdown("---")

    for idx, uploaded_file in enumerate(uploaded_files):
        # Image name badge
        st.markdown(f"""
        <div style="display:flex; align-items:center; gap:0.5rem; margin-bottom:0.8rem;">
            <span style="background:var(--accent-teal); color:#fff; padding:0.2rem 0.6rem;
                         border-radius:100px; font-size:0.75rem; font-weight:600;">{idx + 1}</span>
            <span style="color:var(--text-secondary); font-size:0.9rem;">{uploaded_file.name}</span>
        </div>
        """, unsafe_allow_html=True)

        # Read image
        file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
        image = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

        col1, col2 = st.columns(2)
        with col1:
            st.markdown('<div class="result-card-title">Original</div>', unsafe_allow_html=True)
            st.image(cv2.cvtColor(image, cv2.COLOR_BGR2RGB), use_container_width=True)

        with col2:
            st.markdown('<div class="result-card-title">Detected</div>', unsafe_allow_html=True)
            with st.spinner("Detecting..."):
                detected_image, stats = detector.detect_image(image)
            st.image(cv2.cvtColor(detected_image, cv2.COLOR_BGR2RGB), use_container_width=True)

        # Stats
        display_detection_stats(stats)

        # Download
        _, buffer = cv2.imencode('.jpg', detected_image)
        st.download_button(
            "📥 Download Result",
            buffer.tobytes(),
            f"detected_{uploaded_file.name}",
            "image/jpeg"
        )
        st.markdown("---")
else:
    create_empty_state(
        "📷",
        "Upload images to start",
        "Drag and drop road images above, or click to browse. Supports JPG, JPEG, PNG."
    )

# Back
if st.button("← Back to Home"):
    st.switch_page("app.py")

create_footer()

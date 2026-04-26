"""Video Detection — Dark Theme UI"""
import streamlit as st
import cv2
import numpy as np
from pathlib import Path
import tempfile
from utils.model_utils import YOLODetector
from utils.ui_components import (
    apply_custom_css, create_page_header, create_info_section,
    create_empty_state, create_footer
)

# Page configuration
st.set_page_config(
    page_title="Video Detection — YoloPoth26",
    page_icon="🎬",
    layout="wide"
)
apply_custom_css()

# ── Page Header ──
create_page_header("🎬", "Video Detection", "Process video files with frame-by-frame analysis")

# ── Sidebar: compact controls ──
with st.sidebar:
    create_info_section()
    st.markdown("---")
    st.markdown("#### ⚙️ Controls")
    conf_threshold = st.slider("Confidence", 0.0, 1.0, 0.45, 0.05)
    iou_threshold = st.slider("IoU Threshold", 0.0, 1.0, 0.45, 0.05)
    frame_skip = st.number_input("Frame Skip", 0, 10, 0, help="Skip frames for faster processing")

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

# ── File Uploader ──
uploaded_video = st.file_uploader(
    "Drop a video file or click to browse",
    type=['mp4', 'avi', 'mov', 'mkv']
)

if uploaded_video and detector:
    st.markdown("---")

    # Save uploaded video to temp
    tfile = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4')
    tfile.write(uploaded_video.read())
    video_path = tfile.name

    # Show original video
    st.markdown('<div class="result-card-title">Original Video</div>', unsafe_allow_html=True)
    st.video(uploaded_video)

    # Process
    if st.button("🚀 Start Detection", type="primary", use_container_width=True):
        output_path = tempfile.NamedTemporaryFile(delete=False, suffix='_detected.mp4').name

        progress_bar = st.progress(0)
        status_text = st.empty()

        cap = cv2.VideoCapture(video_path)
        fps = int(cap.get(cv2.CAP_PROP_FPS))
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
        out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

        frame_count = 0
        total_detections = 0

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            if frame_skip > 0 and frame_count % (frame_skip + 1) != 0:
                out.write(frame)
                frame_count += 1
                continue

            detected_frame, stats = detector.detect_image(frame)
            total_detections += stats['total_detections']
            out.write(detected_frame)

            frame_count += 1
            progress = frame_count / total_frames
            progress_bar.progress(progress)
            status_text.text(f"Frame {frame_count}/{total_frames} · Detections: {total_detections}")

        cap.release()
        out.release()

        progress_bar.progress(1.0)
        status_text.text("✅ Processing complete")

        # Results
        st.markdown("---")
        st.markdown('<div class="result-card-title">Processed Video</div>', unsafe_allow_html=True)
        with open(output_path, 'rb') as video_file:
            video_bytes = video_file.read()
            st.video(video_bytes)

        # Stats
        avg_det = total_detections / total_frames if total_frames > 0 else 0
        st.markdown(f"""
        <div class="stats-grid">
            <div class="stat-card accent-teal">
                <div class="stat-value">{total_frames}</div>
                <div class="stat-label">Total Frames</div>
            </div>
            <div class="stat-card accent-violet">
                <div class="stat-value">{total_detections}</div>
                <div class="stat-label">Total Detections</div>
            </div>
            <div class="stat-card accent-green">
                <div class="stat-value">{avg_det:.2f}</div>
                <div class="stat-label">Avg / Frame</div>
            </div>
            <div class="stat-card accent-yellow">
                <div class="stat-value">{fps}</div>
                <div class="stat-label">Video FPS</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Download
        with open(output_path, 'rb') as file:
            st.download_button(
                label="📥 Download Processed Video",
                data=file,
                file_name=f"detected_{uploaded_video.name}",
                mime="video/mp4",
                use_container_width=True
            )

else:
    create_empty_state(
        "🎬",
        "Upload a video to start",
        "Drag and drop a video file above. Supports MP4, AVI, MOV, MKV."
    )

# Back
if st.button("← Back to Home"):
    st.switch_page("app.py")

create_footer()

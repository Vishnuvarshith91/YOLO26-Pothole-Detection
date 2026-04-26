"""YoloPoth26 - Main Entry Point"""
import streamlit as st
from utils.ui_components import apply_custom_css, create_footer

# Page configuration
st.set_page_config(
    page_title="YoloPoth26",
    page_icon="🕳️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Apply custom CSS
apply_custom_css()

# Hide sidebar on home page
st.markdown("""
<style>
    [data-testid="stSidebar"] { display: none; }
</style>
""", unsafe_allow_html=True)

# ── Hero Section ──
st.markdown("""
<div class="hero-section">
    <div class="hero-title">YoloPoth26</div>
    <div class="hero-subtitle">
        AI-powered pothole detection and road damage analysis.
        Real-time inference with YOLO26 segmentation.
    </div>
    <div class="hero-badge">⚡ YOLO26 · 95%+ mAP · Real-time</div>
</div>
""", unsafe_allow_html=True)

# ── Feature Cards ──
st.markdown("""
<div class="feature-grid">
    <div class="feature-card" onclick="window.location.href='/Image_Detection'" id="card-image">
        <span class="feature-icon">📷</span>
        <div class="feature-title">Image Detection</div>
        <div class="feature-desc">Upload single or batch images for instant pothole detection and segmentation.</div>
    </div>
    <div class="feature-card" onclick="window.location.href='/Video_Detection'" id="card-video">
        <span class="feature-icon">🎬</span>
        <div class="feature-title">Video Detection</div>
        <div class="feature-desc">Process video files with frame-by-frame analysis and annotated output.</div>
    </div>
    <div class="feature-card" onclick="window.location.href='/Live_Detection'" id="card-live">
        <span class="feature-icon">📡</span>
        <div class="feature-title">Live Detection</div>
        <div class="feature-desc">Real-time webcam feed with instant detection overlay and live metrics.</div>
    </div>
</div>
""", unsafe_allow_html=True)

# Streamlit buttons (hidden under cards, actual navigation)
st.markdown("<br>", unsafe_allow_html=True)
col1, col2, col3 = st.columns([1, 1, 1], gap="large")

with col1:
    if st.button("📷  Image Detection", use_container_width=True):
        st.switch_page("pages/Image_Detection.py")

with col2:
    if st.button("🎬  Video Detection", use_container_width=True):
        st.switch_page("pages/Video_Detection.py")

with col3:
    if st.button("📡  Live Detection", use_container_width=True):
        st.switch_page("pages/Live_Detection.py")

# Footer
create_footer()

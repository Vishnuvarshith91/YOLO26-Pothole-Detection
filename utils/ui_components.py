"""Reusable UI components for Streamlit app — OpenAI-inspired dark theme"""
import streamlit as st


def apply_custom_css():
    """Apply OpenAI-inspired dark theme CSS"""
    # Load Google Font separately
    st.markdown('<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">', unsafe_allow_html=True)
    st.markdown("""
    <style>
    /* ═══════════════════════════════════════════
       GLOBAL FOUNDATION
       ═══════════════════════════════════════════ */
    :root {
        --bg-primary: #0d0d0d;
        --bg-secondary: #1a1a2e;
        --bg-card: rgba(30, 30, 50, 0.6);
        --bg-card-hover: rgba(40, 40, 65, 0.8);
        --accent-teal: #10a37f;
        --accent-teal-glow: rgba(16, 163, 127, 0.3);
        --accent-violet: #8b5cf6;
        --accent-violet-glow: rgba(139, 92, 246, 0.25);
        --text-primary: #e8e8ec;
        --text-secondary: #a1a1aa;
        --text-muted: #71717a;
        --border-subtle: rgba(255, 255, 255, 0.06);
        --border-glow: rgba(16, 163, 127, 0.2);
        --radius-lg: 16px;
        --radius-md: 12px;
        --radius-sm: 8px;
        --glass-blur: blur(20px);
        --transition-fast: 0.2s cubic-bezier(0.4, 0, 0.2, 1);
        --transition-smooth: 0.35s cubic-bezier(0.4, 0, 0.2, 1);
    }

    /* Global background */
    .stApp, .main, [data-testid="stAppViewContainer"] {
        background: linear-gradient(145deg, var(--bg-primary) 0%, #0a0a1a 40%, #0d0f1a 100%) !important;
        color: var(--text-primary) !important;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
    }

    /* Main content area */
    .block-container {
        padding-top: 2rem !important;
        max-width: 1200px !important;
    }

    /* All text inherits */
    h1, h2, h3, h4, h5, h6, p, span, div, label {
        font-family: 'Inter', sans-serif !important;
    }

    h1, h2, h3 { color: var(--text-primary) !important; }
    p { color: var(--text-secondary) !important; }

    /* ═══════════════════════════════════════════
       SCROLLBAR
       ═══════════════════════════════════════════ */
    ::-webkit-scrollbar { width: 6px; }
    ::-webkit-scrollbar-track { background: var(--bg-primary); }
    ::-webkit-scrollbar-thumb {
        background: rgba(255,255,255,0.1);
        border-radius: 3px;
    }
    ::-webkit-scrollbar-thumb:hover { background: rgba(255,255,255,0.2); }

    /* ═══════════════════════════════════════════
       SIDEBAR — COMPACT DARK PANEL
       ═══════════════════════════════════════════ */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #111122 0%, #0d0d1a 100%) !important;
        border-right: 1px solid var(--border-subtle) !important;
    }

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] span,
    [data-testid="stSidebar"] label {
        color: var(--text-secondary) !important;
        font-size: 0.85rem !important;
    }

    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] h4 {
        color: var(--text-primary) !important;
        font-size: 0.95rem !important;
        font-weight: 600 !important;
        letter-spacing: 0.02em;
    }

    /* ═══════════════════════════════════════════
       BUTTONS
       ═══════════════════════════════════════════ */
    .stButton > button {
        font-family: 'Inter', sans-serif !important;
        font-weight: 500 !important;
        border-radius: var(--radius-md) !important;
        border: 1px solid var(--border-subtle) !important;
        background: var(--bg-card) !important;
        color: var(--text-primary) !important;
        backdrop-filter: var(--glass-blur) !important;
        transition: all var(--transition-smooth) !important;
        padding: 0.6rem 1.5rem !important;
    }

    .stButton > button:hover {
        background: var(--bg-card-hover) !important;
        border-color: var(--accent-teal) !important;
        box-shadow: 0 0 20px var(--accent-teal-glow), 0 4px 15px rgba(0,0,0,0.3) !important;
        transform: translateY(-2px) !important;
    }

    .stButton > button:active {
        transform: translateY(0) !important;
    }

    /* Primary button override */
    [data-testid="stBaseButton-primary"],
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, var(--accent-teal) 0%, #0e8c6b 100%) !important;
        border: none !important;
        color: #fff !important;
        font-weight: 600 !important;
    }

    [data-testid="stBaseButton-primary"]:hover,
    .stButton > button[kind="primary"]:hover {
        box-shadow: 0 0 25px var(--accent-teal-glow), 0 8px 25px rgba(0,0,0,0.4) !important;
        background: linear-gradient(135deg, #12b88a 0%, var(--accent-teal) 100%) !important;
    }

    /* ═══════════════════════════════════════════
       FILE UPLOADER
       ═══════════════════════════════════════════ */
    [data-testid="stFileUploader"] {
        background: var(--bg-card) !important;
        border: 1.5px dashed rgba(255,255,255,0.1) !important;
        border-radius: var(--radius-lg) !important;
        padding: 1.5rem !important;
        backdrop-filter: var(--glass-blur) !important;
        transition: border-color var(--transition-fast) !important;
    }

    [data-testid="stFileUploader"]:hover {
        border-color: var(--accent-teal) !important;
    }

    [data-testid="stFileUploader"] label {
        color: var(--text-primary) !important;
    }

    [data-testid="stFileUploader"] small {
        color: var(--text-muted) !important;
    }

    /* ═══════════════════════════════════════════
       SLIDERS
       ═══════════════════════════════════════════ */
    [data-testid="stSlider"] label {
        color: var(--text-secondary) !important;
        font-weight: 500 !important;
    }

    .stSlider [data-testid="stThumbValue"] {
        color: var(--accent-teal) !important;
        font-weight: 600 !important;
    }

    /* ═══════════════════════════════════════════
       METRICS
       ═══════════════════════════════════════════ */
    [data-testid="stMetric"] {
        background: var(--bg-card) !important;
        border: 1px solid var(--border-subtle) !important;
        border-radius: var(--radius-md) !important;
        padding: 1.2rem !important;
        backdrop-filter: var(--glass-blur) !important;
        transition: all var(--transition-smooth) !important;
    }

    [data-testid="stMetric"]:hover {
        border-color: var(--accent-teal) !important;
        box-shadow: 0 0 15px var(--accent-teal-glow) !important;
    }

    [data-testid="stMetric"] label {
        color: var(--text-muted) !important;
        font-size: 0.8rem !important;
        text-transform: uppercase !important;
        letter-spacing: 0.06em !important;
    }

    [data-testid="stMetric"] [data-testid="stMetricValue"] {
        color: var(--text-primary) !important;
        font-weight: 700 !important;
        font-size: 1.6rem !important;
    }

    /* ═══════════════════════════════════════════
       ALERTS / INFO / SUCCESS
       ═══════════════════════════════════════════ */
    [data-testid="stAlert"] {
        background: var(--bg-card) !important;
        border: 1px solid var(--border-subtle) !important;
        border-radius: var(--radius-md) !important;
        color: var(--text-secondary) !important;
        backdrop-filter: var(--glass-blur) !important;
    }

    /* ═══════════════════════════════════════════
       PROGRESS BAR
       ═══════════════════════════════════════════ */
    .stProgress > div > div {
        background: linear-gradient(90deg, var(--accent-teal), var(--accent-violet)) !important;
        border-radius: 4px !important;
    }

    .stProgress > div {
        background: rgba(255,255,255,0.05) !important;
        border-radius: 4px !important;
    }

    /* ═══════════════════════════════════════════
       DOWNLOAD BUTTON
       ═══════════════════════════════════════════ */
    [data-testid="stDownloadButton"] > button {
        background: linear-gradient(135deg, var(--accent-violet), #7c3aed) !important;
        border: none !important;
        color: #fff !important;
        font-weight: 600 !important;
        border-radius: var(--radius-md) !important;
    }

    [data-testid="stDownloadButton"] > button:hover {
        box-shadow: 0 0 25px var(--accent-violet-glow), 0 8px 20px rgba(0,0,0,0.4) !important;
        transform: translateY(-2px) !important;
    }

    /* ═══════════════════════════════════════════
       DIVIDERS
       ═══════════════════════════════════════════ */
    hr {
        border: none !important;
        border-top: 1px solid var(--border-subtle) !important;
        margin: 1.5rem 0 !important;
    }

    /* ═══════════════════════════════════════════
       VIDEO PLAYER
       ═══════════════════════════════════════════ */
    video {
        border-radius: var(--radius-md) !important;
        border: 1px solid var(--border-subtle) !important;
    }

    /* ═══════════════════════════════════════════
       IMAGES
       ═══════════════════════════════════════════ */
    [data-testid="stImage"] {
        border-radius: var(--radius-md) !important;
        overflow: hidden !important;
        border: 1px solid var(--border-subtle) !important;
    }

    /* ═══════════════════════════════════════════
       HIDE STREAMLIT BRANDING
       ═══════════════════════════════════════════ */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden !important;}

    /* ═══════════════════════════════════════════
       SPINNER
       ═══════════════════════════════════════════ */
    .stSpinner > div {
        border-top-color: var(--accent-teal) !important;
    }

    /* ═══════════════════════════════════════════
       CUSTOM COMPONENTS
       ═══════════════════════════════════════════ */

    /* Hero Title */
    .hero-section {
        text-align: center;
        padding: 4rem 1rem 2rem;
        position: relative;
    }

    .hero-title {
        font-size: 4rem;
        font-weight: 800;
        letter-spacing: -0.03em;
        background: linear-gradient(135deg, #fff 0%, #a1a1aa 50%, var(--accent-teal) 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.5rem;
        line-height: 1.1;
        animation: heroGlow 3s ease-in-out infinite alternate;
    }

    @keyframes heroGlow {
        0% { filter: brightness(1); }
        100% { filter: brightness(1.15); }
    }

    .hero-subtitle {
        font-size: 1.15rem;
        color: var(--text-muted);
        font-weight: 400;
        max-width: 500px;
        margin: 0.5rem auto 0;
        line-height: 1.6;
    }

    .hero-badge {
        display: inline-block;
        margin-top: 1rem;
        padding: 0.35rem 1rem;
        border-radius: 100px;
        background: rgba(16, 163, 127, 0.1);
        border: 1px solid rgba(16, 163, 127, 0.25);
        color: var(--accent-teal);
        font-size: 0.8rem;
        font-weight: 500;
        letter-spacing: 0.03em;
    }

    /* Feature Cards */
    .feature-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 1.25rem;
        margin: 2rem auto;
        max-width: 900px;
    }

    .feature-card {
        background: var(--bg-card);
        border: 1px solid var(--border-subtle);
        border-radius: var(--radius-lg);
        padding: 2rem 1.5rem;
        text-align: center;
        cursor: pointer;
        transition: all var(--transition-smooth);
        backdrop-filter: var(--glass-blur);
        position: relative;
        overflow: hidden;
    }

    .feature-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 2px;
        background: linear-gradient(90deg, transparent, var(--accent-teal), transparent);
        opacity: 0;
        transition: opacity var(--transition-smooth);
    }

    .feature-card:hover {
        transform: translateY(-6px);
        border-color: var(--accent-teal);
        box-shadow: 0 0 30px var(--accent-teal-glow), 0 20px 40px rgba(0,0,0,0.3);
    }

    .feature-card:hover::before {
        opacity: 1;
    }

    .feature-icon {
        font-size: 2.5rem;
        margin-bottom: 1rem;
        display: block;
    }

    .feature-title {
        font-size: 1.1rem;
        font-weight: 600;
        color: var(--text-primary);
        margin-bottom: 0.5rem;
    }

    .feature-desc {
        font-size: 0.85rem;
        color: var(--text-muted);
        line-height: 1.5;
    }

    /* Page Header */
    .page-header {
        display: flex;
        align-items: center;
        gap: 1rem;
        padding: 0.5rem 0 1.5rem;
        border-bottom: 1px solid var(--border-subtle);
        margin-bottom: 1.5rem;
    }

    .page-header-icon {
        font-size: 1.8rem;
    }

    .page-header-text h1 {
        font-size: 1.6rem !important;
        font-weight: 700 !important;
        margin: 0 !important;
        padding: 0 !important;
        line-height: 1.2 !important;
    }

    .page-header-text p {
        font-size: 0.85rem !important;
        color: var(--text-muted) !important;
        margin: 0.15rem 0 0 !important;
    }

    /* Model Badge (sidebar) */
    .model-badge {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0.6rem 0.8rem;
        background: rgba(16, 163, 127, 0.08);
        border: 1px solid rgba(16, 163, 127, 0.2);
        border-radius: var(--radius-sm);
        margin-bottom: 1rem;
    }

    .model-badge-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        background: var(--accent-teal);
        box-shadow: 0 0 6px var(--accent-teal);
        animation: pulse 2s infinite;
    }

    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.5; }
    }

    .model-badge-text {
        font-size: 0.8rem;
        color: var(--accent-teal);
        font-weight: 500;
    }

    /* Result Card */
    .result-card {
        background: var(--bg-card);
        border: 1px solid var(--border-subtle);
        border-radius: var(--radius-lg);
        padding: 1.2rem;
        backdrop-filter: var(--glass-blur);
    }

    .result-card-title {
        font-size: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: var(--text-muted);
        margin-bottom: 0.6rem;
        font-weight: 600;
    }

    /* Stats Grid */
    .stats-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 0.8rem;
        margin: 1rem 0;
    }

    .stat-card {
        background: var(--bg-card);
        border: 1px solid var(--border-subtle);
        border-radius: var(--radius-md);
        padding: 1rem;
        text-align: center;
        backdrop-filter: var(--glass-blur);
        transition: all var(--transition-smooth);
    }

    .stat-card:hover {
        border-color: var(--accent-teal);
        box-shadow: 0 0 15px var(--accent-teal-glow);
    }

    .stat-value {
        font-size: 1.8rem;
        font-weight: 700;
        color: var(--text-primary);
        line-height: 1.2;
    }

    .stat-label {
        font-size: 0.7rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: var(--text-muted);
        margin-top: 0.3rem;
    }

    .stat-card.accent-green .stat-value { color: #22c55e; }
    .stat-card.accent-yellow .stat-value { color: #eab308; }
    .stat-card.accent-red .stat-value { color: #ef4444; }
    .stat-card.accent-teal .stat-value { color: var(--accent-teal); }
    .stat-card.accent-violet .stat-value { color: var(--accent-violet); }

    /* Empty State */
    .empty-state {
        text-align: center;
        padding: 4rem 2rem;
        color: var(--text-muted);
    }

    .empty-state-icon {
        font-size: 3rem;
        margin-bottom: 1rem;
        opacity: 0.5;
    }

    .empty-state-title {
        font-size: 1.2rem;
        font-weight: 600;
        color: var(--text-secondary);
        margin-bottom: 0.5rem;
    }

    .empty-state-desc {
        font-size: 0.9rem;
        color: var(--text-muted);
        max-width: 400px;
        margin: 0 auto;
        line-height: 1.6;
    }

    /* Footer */
    .app-footer {
        text-align: center;
        padding: 2rem 0;
        margin-top: 4rem;
        border-top: 1px solid var(--border-subtle);
        color: var(--text-muted);
        font-size: 0.8rem;
    }

    /* Control Buttons Row */
    .control-row {
        display: flex;
        gap: 0.8rem;
        margin: 1rem 0;
    }

    /* Number Input */
    [data-testid="stNumberInput"] label {
        color: var(--text-secondary) !important;
        font-weight: 500 !important;
    }

    /* Tabs override */
    .stTabs [data-baseweb="tab-list"] {
        gap: 0;
        background: var(--bg-card);
        border-radius: var(--radius-md);
        padding: 0.25rem;
        border: 1px solid var(--border-subtle);
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: var(--radius-sm);
        color: var(--text-muted);
        font-weight: 500;
    }

    .stTabs [aria-selected="true"] {
        background: var(--accent-teal) !important;
        color: #fff !important;
    }

    </style>
    """, unsafe_allow_html=True)


def create_page_header(icon: str, title: str, subtitle: str = ""):
    """Create a consistent page header with icon, title and optional subtitle"""
    sub_html = f"<p>{subtitle}</p>" if subtitle else ""
    st.markdown(f"""
    <div class="page-header">
        <div class="page-header-icon">{icon}</div>
        <div class="page-header-text">
            <h1>{title}</h1>
            {sub_html}
        </div>
    </div>
    """, unsafe_allow_html=True)


def create_model_badge(model_name: str = "YOLO26", status: str = "Active"):
    """Create a compact model status badge for the sidebar"""
    st.markdown(f"""
    <div class="model-badge">
        <div class="model-badge-dot"></div>
        <div class="model-badge-text">{model_name} · {status}</div>
    </div>
    """, unsafe_allow_html=True)


def create_info_section():
    """Create a COMPACT info section — no walls of text"""
    create_model_badge("YOLO26", "Ready")
    st.markdown("""
    <div style="font-size:0.78rem; color:var(--text-muted); line-height:1.5; margin-bottom:0.5rem;">
        Pothole detection & segmentation with 95%+ mAP, NMS-free architecture, real-time inference.
    </div>
    """, unsafe_allow_html=True)


def display_detection_stats(stats: dict):
    """Display detection stats as styled dark cards"""

    total = stats.get('total_detections', 0)
    avg_conf = stats.get('avg_confidence', 0.0)
    high = stats.get('high_confidence', 0)
    medium = stats.get('medium_confidence', 0)

    st.markdown(f"""
    <div class="stats-grid">
        <div class="stat-card accent-teal">
            <div class="stat-value">{total}</div>
            <div class="stat-label">Detections</div>
        </div>
        <div class="stat-card accent-violet">
            <div class="stat-value">{avg_conf:.1%}</div>
            <div class="stat-label">Avg Confidence</div>
        </div>
        <div class="stat-card accent-green">
            <div class="stat-value">{high}</div>
            <div class="stat-label">High Conf</div>
        </div>
        <div class="stat-card accent-yellow">
            <div class="stat-value">{medium}</div>
            <div class="stat-label">Medium Conf</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Class breakdown
    if stats.get('class_counts'):
        st.markdown("<div style='margin-top:0.5rem;'>", unsafe_allow_html=True)
        for class_name, count in stats['class_counts'].items():
            st.markdown(f"""
            <div style="display:flex; justify-content:space-between; align-items:center;
                        padding:0.4rem 0.8rem; margin:0.3rem 0;
                        background:var(--bg-card); border-radius:var(--radius-sm);
                        border:1px solid var(--border-subtle); font-size:0.85rem;">
                <span style="color:var(--text-secondary); text-transform:capitalize;">{class_name}</span>
                <span style="color:var(--accent-teal); font-weight:600;">{count}</span>
            </div>
            """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)


def create_empty_state(icon: str, title: str, description: str):
    """Show a centered empty/placeholder state"""
    st.markdown(f"""
    <div class="empty-state">
        <div class="empty-state-icon">{icon}</div>
        <div class="empty-state-title">{title}</div>
        <div class="empty-state-desc">{description}</div>
    </div>
    """, unsafe_allow_html=True)


def create_footer():
    """Minimal branded footer"""
    st.markdown("""
    <div class="app-footer">
        Powered by YOLO26 · Built with Streamlit · YoloPoth26
    </div>
    """, unsafe_allow_html=True)

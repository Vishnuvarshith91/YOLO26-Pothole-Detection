# Product Requirements Document — YoloPoth26

**Version:** 1.0 | **Date:** April 2026 | **Status:** Production

---

## 1. Overview

YoloPoth26 is an AI-powered web application for automated pothole detection and road damage analysis using YOLO26.

### Problem Statement

Manual road inspection is slow, expensive, and inconsistent. YoloPoth26 automates detection of potholes, cracks, and manholes from images, videos, and live webcam feeds.

### Target Users

- Municipal Engineers — road survey and maintenance planning
- Transportation Departments — automated road condition monitoring
- Researchers — road damage detection benchmarking
- Fleet Managers — route optimization based on road conditions

---

## 2. Goals

| # | Goal | Metric |
|---|------|--------|
| G1 | Accurate detection | >= 95% mAP@50 |
| G2 | Real-time inference | >= 30 FPS on CPU |
| G3 | Multi-class detection | Pothole, Crack, Manhole |
| G4 | Easy deployment | Single command setup |
| G5 | Professional UI | Dark theme, responsive |

---

## 3. Functional Requirements

### 3.1 Image Detection

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-101 | Upload single/batch images (JPG, PNG) | P0 |
| FR-102 | Side-by-side original vs detected view | P0 |
| FR-103 | Bounding boxes + segmentation masks | P0 |
| FR-104 | Detection stats (count, confidence, classes) | P0 |
| FR-105 | Download annotated images | P1 |
| FR-106 | Adjustable confidence/IoU thresholds | P0 |

### 3.2 Video Detection

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-201 | Upload videos (MP4, AVI, MOV, MKV) | P0 |
| FR-202 | Frame-by-frame processing with progress bar | P0 |
| FR-203 | Aggregate stats (frames, detections, avg/frame) | P0 |
| FR-204 | Download processed video | P1 |
| FR-205 | Frame skip for faster processing | P2 |

### 3.3 Live Detection

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-301 | Start/stop webcam feed | P0 |
| FR-302 | Real-time detection overlay | P0 |
| FR-303 | Live metrics (detections, confidence, FPS) | P0 |
| FR-304 | Camera index selection | P2 |

---

## 4. Non-Functional Requirements

| ID | Requirement | Target |
|----|-------------|--------|
| NFR-01 | Image inference latency | < 500ms on CPU |
| NFR-02 | Live feed framerate | >= 15 FPS on CPU |
| NFR-03 | Detection accuracy | >= 95% mAP@50 |
| NFR-04 | Setup time | < 5 minutes |
| NFR-05 | Browser support | Chrome, Firefox, Edge |
| NFR-06 | Model fallback | Auto-load pretrained if trained model missing |

---

## 5. Technical Architecture

| Layer | Technology |
|-------|-----------|
| Frontend | Streamlit |
| ML Engine | Ultralytics YOLO26 |
| Deep Learning | PyTorch 2.5+ |
| Computer Vision | OpenCV 4.10+ |
| Configuration | YAML |
| Theme | Custom CSS (OpenAI-inspired dark) |

### Model Details

- **Architecture:** YOLO26 (NMS-free, end-to-end)
- **Loss:** Progressive Loss (ProgLoss)
- **Label Assignment:** STAL
- **Classes:** pothole, crack, manhole
- **Input Size:** 640x640
- **Weights:** `models/Best_Yolo26.pt`

---

## 6. UI/UX Specs

- **Theme:** Dark mode (OpenAI-inspired)
- **Font:** Inter (Google Fonts)
- **Accent Colors:** Teal `#10a37f`, Violet `#8b5cf6`
- **Background:** `#0d0d0d` gradient
- **Cards:** Glassmorphism with backdrop-filter blur
- **Sidebar:** Compact — badge + sliders only

---

## 7. Risks & Mitigations

| Risk | Mitigation |
|------|-----------|
| No GPU | YOLO26 nano model optimized for CPU |
| Missing trained model | Auto-fallback to pretrained weights |
| Large video uploads | Frame-skip option, temp file processing |
| No webcam | Graceful error with camera index selector |

---

## 8. Roadmap

| Phase | Feature | Status |
|-------|---------|--------|
| v1.0 | Core detection (image, video, live) | Done |
| v1.1 | Dark theme UI overhaul | Done |
| v2.0 | Cloud deployment | Planned |
| v2.1 | Severity scoring | Planned |
| v2.2 | GPS mapping | Planned |
| v2.3 | PDF report generation | Planned |

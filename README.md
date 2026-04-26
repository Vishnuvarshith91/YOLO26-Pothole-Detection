# 🕳️ YoloPoth26

**AI-Powered Pothole Detection & Road Damage Analysis**

> Real-time pothole detection, crack identification, and road damage segmentation powered by YOLO26 — the latest generation of the YOLO object detection family.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.39+-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![YOLO](https://img.shields.io/badge/YOLO26-Ultralytics-00FFFF?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![Status](https://img.shields.io/badge/Status-Production-brightgreen?style=flat-square)

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 📷 **Image Detection** | Upload single or batch images for instant pothole detection with bounding boxes + segmentation masks |
| 🎬 **Video Detection** | Frame-by-frame analysis of video files with annotated output and downloadable results |
| 📡 **Live Detection** | Real-time webcam feed with instant detection overlay, FPS counter, and live metrics |
| 🎯 **High Accuracy** | 95%+ mAP on pothole datasets using YOLO26's ProgLoss and STAL algorithms |
| ⚡ **Fast Inference** | 43% faster CPU inference than YOLO11, enabling real-time detection at 30+ FPS |
| 🎨 **Segmentation** | Pixel-perfect instance segmentation outlines exact pothole boundaries |
| 🌙 **Modern UI** | OpenAI-inspired dark theme with glassmorphism, Inter font, and micro-animations |

---

## 🖼️ Screenshots

<details>
<summary>Click to expand screenshots</summary>

### Home Page
Dark hero section with gradient title and glassmorphism feature cards.

### Image Detection
Side-by-side original vs detected view with color-coded stat cards.

### Video Detection
Frame-by-frame processing with animated progress bar and stat dashboard.

### Live Detection
Real-time webcam feed with live detection overlay and FPS counter.

</details>

---

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)
- Webcam (optional, for live detection)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/YoloPoth26.git
cd YoloPoth26

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
# Windows
.\venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Run the app
streamlit run app.py
```

The app will open at `http://localhost:8501`.

> **Note:** On first run, if no trained model is found in `models/`, the app will automatically use the pretrained `yolo26n-seg.pt` weights.

---

## 📁 Project Structure

```
YoloPoth26/
├── app.py                      # Main entry point — home page
├── requirements.txt            # Python dependencies
├── .streamlit/
│   └── config.toml             # Streamlit dark theme configuration
├── config/
│   └── config.yaml             # Model, training, detection & UI settings
├── pages/
│   ├── Image_Detection.py      # Image upload & batch detection page
│   ├── Video_Detection.py      # Video file processing page
│   └── Live_Detection.py       # Real-time webcam detection page
├── utils/
│   ├── init.py                 # Package exports
│   ├── model_utils.py          # YOLODetector class — inference engine
│   ├── ui_components.py        # Design system — CSS, components, layouts
│   ├── combine_datasets.py     # Merge multiple Kaggle datasets
│   ├── diagnose_datasets.py    # Dataset health checker
│   ├── split_train_val.py      # Train/val split utility
│   └── train_model.py          # Training pipeline wrapper
├── models/
│   └── Best_Yolo26.pt          # Trained model weights
├── datasets/                   # Kaggle datasets (not in git)
├── outputs/                    # Detection output files
├── runs/                       # Training run artifacts
├── train_pothole.py            # Production training script
├── quick_train.py              # Quick 1-epoch test training
├── predict1.py                 # CLI prediction script
├── yolo26m.pt                  # Pretrained YOLO26 medium (not in git)
├── yolo26n-seg.pt              # Pretrained YOLO26 nano-seg (not in git)
├── README.md                   # This file
├── SETUP.md                    # Detailed setup & deployment guide
├── PRD.md                      # Product Requirements Document
├── CONTRIBUTING.md             # Contribution guidelines
├── LICENSE                     # MIT License
└── .gitignore                  # Git ignore rules
```

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────┐
│                   Streamlit App                  │
│  ┌───────────┬──────────────┬────────────────┐  │
│  │   Image   │    Video     │     Live       │  │
│  │ Detection │  Detection   │   Detection    │  │
│  └─────┬─────┴──────┬───────┴───────┬────────┘  │
│        │            │               │            │
│  ┌─────▼────────────▼───────────────▼────────┐  │
│  │           YOLODetector (model_utils)       │  │
│  │  ┌──────────┐ ┌────────┐ ┌─────────────┐  │  │
│  │  │ detect   │ │ detect │ │   detect     │  │  │
│  │  │ _image() │ │_video()│ │_webcam_frame │  │  │
│  │  └──────────┘ └────────┘ └─────────────┘  │  │
│  └─────────────────┬─────────────────────────┘  │
│                    │                             │
│  ┌─────────────────▼─────────────────────────┐  │
│  │         YOLO26 (Ultralytics)              │  │
│  │    ProgLoss · STAL · NMS-free · Seg       │  │
│  └───────────────────────────────────────────┘  │
└─────────────────────────────────────────────────┘
```

---

## ⚙️ Configuration

All settings are in [`config/config.yaml`](config/config.yaml):

| Section | Key Settings |
|---------|-------------|
| **Model** | `conf_threshold: 0.03`, `iou_threshold: 0.45`, `device: cpu` |
| **Training** | `epochs: 100`, `batch_size: 16`, `imgsz: 640` |
| **Detection** | `box_color: yellow`, `mask_color: red`, `box_thickness: 3` |
| **Classes** | `pothole`, `crack`, `manhole` |

---

## 🏋️ Training Your Own Model

```bash
# Quick test (1 epoch, ~30 seconds)
python quick_train.py

# Production training (50 epochs)
python train_pothole.py
```

### Using Custom Datasets

1. Place your dataset in `datasets/` following YOLO format
2. Update `datasets/combined/data.yaml` with your paths
3. Run `python train_pothole.py`

### Kaggle Datasets Used

| Dataset | Source |
|---------|--------|
| Potholes Detection YOLOv8 | `anggadwisunarto/potholes-detection-yolov8` |
| Pothole Detection YOLOv11 | `muskanverma24/pothole-detection-dataset-yolov11-optimized` |
| Road Damage Dataset | `lorenzoarcioni/road-damage-dataset-potholes-cracks-and-manholes` |

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| **ML Framework** | [Ultralytics YOLO26](https://github.com/ultralytics/ultralytics) |
| **Deep Learning** | PyTorch 2.5+ |
| **Web Framework** | Streamlit 1.39+ |
| **Computer Vision** | OpenCV 4.10+ |
| **Language** | Python 3.10+ |

---

## 📊 Model Performance

| Metric | Value |
|--------|-------|
| mAP@50 | 95%+ |
| mAP@50-95 | ~78% |
| Inference (CPU) | 43% faster than YOLO11 |
| Inference (GPU) | 30+ FPS |
| Classes | Pothole, Crack, Manhole |

---

## 🤝 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

## 📄 License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.

---

## 🙏 Acknowledgments

- [Ultralytics](https://ultralytics.com/) for the YOLO26 architecture
- [Streamlit](https://streamlit.io/) for the web framework
- Kaggle dataset contributors for the training data
- OpenAI for the UI design inspiration

---

<div align="center">
  <b>Built with ❤️ using YOLO26 + Streamlit</b><br>
  <sub>⭐ Star this repo if you find it useful!</sub>
</div>

# 🛠️ Setup & Deployment Guide — YoloPoth26

---

## Prerequisites

| Requirement | Minimum Version |
|-------------|----------------|
| Python | 3.10+ |
| pip | 23.0+ |
| Git | 2.30+ |
| Webcam | Optional (for live detection) |
| GPU | Optional (CUDA 11.8+ for GPU acceleration) |

---

## Local Setup

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/YoloPoth26.git
cd YoloPoth26
```

### 2. Create Virtual Environment

```bash
# Create
python -m venv venv

# Activate (Windows)
.\venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the App

```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

---

## GPU Setup (Optional)

For GPU-accelerated inference:

```bash
# Install PyTorch with CUDA
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118

# Update config
# In config/config.yaml, change:
#   device: "cpu"  →  device: "cuda:0"
```

---

## Model Setup

### Using Pretrained Weights (Default)

The app automatically downloads `yolo26n-seg.pt` on first run if no trained model exists.

### Using the Included Trained Model

The trained model is at `models/Best_Yolo26.pt`. The app loads it automatically.

### Training Your Own Model

```bash
# Quick test (1 epoch, ~30 seconds)
python quick_train.py

# Full training (50 epochs)
python train_pothole.py
```

#### Custom Dataset Training

1. Place your YOLO-format dataset in `datasets/your_dataset/`
2. Ensure the folder structure:
   ```
   datasets/your_dataset/
   ├── images/
   │   ├── train/
   │   └── val/
   ├── labels/
   │   ├── train/
   │   └── val/
   └── data.yaml
   ```
3. Update `train_pothole.py` with your dataset path
4. Run `python train_pothole.py`

---

## Configuration

All settings are in `config/config.yaml`:

```yaml
model:
  conf_threshold: 0.03    # Lower = more detections
  iou_threshold: 0.45     # Overlap threshold
  device: "cpu"           # "cpu" or "cuda:0"

detection:
  box_color: [255, 255, 0]  # Yellow bounding boxes
  mask_color: [255, 0, 0]   # Red segmentation masks
```

The Streamlit theme is in `.streamlit/config.toml`:

```toml
[theme]
primaryColor="#10a37f"
backgroundColor="#0d0d0d"
secondaryBackgroundColor="#1a1a2e"
textColor="#e8e8ec"
```

---

## Kaggle Dataset Download

To download the training datasets from Kaggle:

```bash
# Install Kaggle CLI
pip install kaggle

# Set up API key (place kaggle.json in ~/.kaggle/)
# Download datasets
kaggle datasets download -d anggadwisunarto/potholes-detection-yolov8 -p datasets/
kaggle datasets download -d muskanverma24/pothole-detection-dataset-yolov11-optimized -p datasets/
kaggle datasets download -d lorenzoarcioni/road-damage-dataset-potholes-cracks-and-manholes -p datasets/

# Combine datasets
python utils/combine_datasets.py
```

---

## Deployment Options

### Streamlit Cloud (Free)

1. Push your repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect your GitHub repo
4. Set `app.py` as the main file
5. Deploy

> **Note:** Add model weights to Git LFS or host them externally for cloud deployment.

### Docker

```dockerfile
FROM python:3.10-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py", "--server.headless", "true"]
```

```bash
docker build -t yolopoth26 .
docker run -p 8501:8501 yolopoth26
```

### HuggingFace Spaces

1. Create a new Space (Streamlit SDK)
2. Upload all project files
3. Add `requirements.txt`
4. The app will auto-deploy

---

## Troubleshooting

| Issue | Solution |
|-------|---------|
| `ModuleNotFoundError: ultralytics` | Run `pip install -r requirements.txt` |
| Model not found | Ensure `models/Best_Yolo26.pt` exists or let app use pretrained |
| Webcam not working | Check camera index in sidebar (try 0, 1, 2) |
| Slow inference | Enable GPU or use frame-skip for video |
| Port 8501 in use | Run `streamlit run app.py --server.port 8502` |
| Script execution policy (Windows) | Use `python -m streamlit run app.py` instead |

---

## Project Structure

```
YoloPoth26/
├── app.py                  # Home page
├── pages/
│   ├── Image_Detection.py  # Image detection
│   ├── Video_Detection.py  # Video detection
│   └── Live_Detection.py   # Live webcam detection
├── utils/
│   ├── model_utils.py      # YOLODetector class
│   ├── ui_components.py    # Dark theme CSS & components
│   ├── combine_datasets.py # Dataset merger
│   └── train_model.py      # Training pipeline
├── config/
│   └── config.yaml         # All settings
├── .streamlit/
│   └── config.toml         # Streamlit theme
├── models/                 # Model weights
├── datasets/               # Training data
├── requirements.txt        # Dependencies
└── README.md               # Documentation
```

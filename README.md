@'
# 🔥 Fire & Smoke Early Warning System

An AI-powered Fire and Smoke Early Warning System using YOLO11n, temporal filtering, and a Streamlit dashboard to identify potential fire and smoke hazards while reducing false alarms.

## 🚀 Project Overview

This project uses deep learning and computer vision to detect fire and smoke from video input. A temporal filtering mechanism checks detections across multiple frames before generating alerts.

## 🎯 Objectives

- Detect fire and smoke using YOLO11n.
- Train the model using the D-Fire dataset.
- Apply temporal filtering to reduce intermittent detections.
- Generate alerts for persistent fire and smoke detections.
- Monitor video through an interactive Streamlit dashboard.
- Evaluate model performance using video testing.

## 🛠️ Technologies Used

- Python
- YOLO11n
- Ultralytics
- OpenCV
- PyTorch
- Streamlit
- Google Colab
- NumPy

## 🧠 Model Training

The YOLO11n model was trained using the D-Fire dataset in Google Colab.

Training notebook:

`Fire_Smoke_Model_Training.ipynb`

Trained model:

`models/best.pt`

Classes:
- Fire
- Smoke

## ⚙️ System Workflow

1. Input video is uploaded.
2. Video frames are processed using YOLO11n.
3. Fire and smoke detections are identified.
4. Temporal filtering checks detections across multiple frames.
5. Confirmed detections generate alerts.
6. Results are displayed on the Streamlit dashboard.

## 🛡️ Temporal Filtering

The system uses a persistence-based temporal filter.

- Maintains detection history across processed frames.
- Requires at least 3 detections within a window of 5 processed frames.
- Generates alerts for confirmed detections.
- Helps reduce alerts caused by intermittent detections.

## 📊 Preliminary Video Evaluation

| Metric | Result |
|---|---:|
| Test video duration | 15 seconds |
| Raw fire detections | 7 |
| Raw smoke detections | 3 |
| Confirmed fire alerts | 0 |
| Confirmed smoke alerts | 1 |
| First confirmed smoke alert | 13.5 seconds |
| Raw detection events | 10 |
| Confirmed alert events | 1 |

These are preliminary video-testing results, not final benchmark metrics. Longer videos and verified ground-truth labels are needed for reliable false-alarm evaluation.

## 🖥️ Run the Application

### 1. Clone the repository

```bash
git clone https://github.com/dilnazpathan/Fire-Smoke-Early-Warning-System.git
cd Fire-Smoke-Early-Warning-System

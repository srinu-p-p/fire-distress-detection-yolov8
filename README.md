# 🔥 Real-Time Fire and Human Distress Detection using YOLOv8

A real-time computer vision system that detects fire, smoke, and human distress (like falling/unconscious or waving for help) in hospitals and public spaces using YOLOv8.

## 🚀 Project Objectives

- Detect emergencies like fire, smoke, and human distress.
- Enable real-time surveillance footage analysis.
- Improve public safety in hospital and public infrastructure using AI.

## 🧠 Tools & Technologies

- Python  
- YOLOv8 (Ultralytics)  
- OpenCV, NumPy  
- FFmpeg  
- LabelImg / Roboflow  
- Google Colab / Jupyter Notebook  

## 📁 Dataset

- Custom dataset for fire, smoke, and distress gestures.
- Annotated using Roboflow & LabelImg in YOLOv8 format.
- Sample video sequences used for real-time testing.

## ⚙️ How to Run

```bash
git clone https://github.com/your-username/fire-distress-detection-yolov8.git
cd fire-distress-detection-yolov8

# Install dependencies
pip install -r requirements.txt

# Train model (example)
yolo task=detect mode=train model=yolov8n.pt data=data.yaml epochs=50 imgsz=640

# Inference on a video
yolo task=detect mode=predict model=best.pt source=your_video.mp4

# Convert frames to video
ffmpeg -framerate 30 -i output/frame_%04d.jpg -c:v libx264 -r 30 -pix_fmt yuv420p output_video.mp4

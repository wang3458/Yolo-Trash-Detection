# YOLO Trash Detection with DJI Drones

This project trains the [**YOLOv12 Nano**](https://docs.ultralytics.com/models/yolo12/) model on the [**TACO (Trash Annotations in Context)**](https://github.com/pedropro/TACO) dataset to detect trash.  
It connects to a DJI drone video feed via RTMP streaming so the live video stream can be used for detection.

---

## Dependencies

- Python 3.9+
- PyTorch
- Ultralytics
- OpenCV
- NumPy
- FFmpeg

Install Python dependencies with:

```bash
pip install torch torchvision torchaudio ultralytics opencv-python numpy
```
Install [rtsp-simple-server](https://github.com/bhaney/rtsp-simple-server)

---

## Instructions

1. Enter in terminal:
   ```bash
   ./rtsp-simple-server
2. Turn on video transfer in the DJI Fly app:
   - Navigate to: `... → Transmission → Live Streaming Platforms → RTMP`
   - Set the RTMP Address to `rtmp://192.168.100.107:1935/stream`
   - Set the resolution to `720p`
   - Tap `Start Livestream`

3. Open another terminal, then enter:
   ```bash
   python run.py
   ```

from __future__ import annotations

import os
import sys
from datetime import datetime
from pathlib import Path

import uvicorn


ROOT = Path(r"D:\vision_service")
LOG_PATH = ROOT / "logs" / "launch_dual_pose_rtsp_252.log"


def main() -> None:
    ROOT.mkdir(parents=True, exist_ok=True)
    LOG_PATH.parent.mkdir(parents=True, exist_ok=True)

    os.chdir(ROOT)
    sys.path.insert(0, str(ROOT))

    os.environ["YOLO_CONFIG_DIR"] = str(ROOT / "Ultralytics")
    os.environ["MOCK_CAMERA_ENABLED"] = "false"
    os.environ["ENABLE_DUAL_STREAM"] = "true"
    os.environ["DEFAULT_RTSP_URL"] = "rtsp://admin:410410410@192.168.8.252:10554/tcp/av0_1"
    os.environ["MAIN_STREAM_URL"] = "rtsp://admin:410410410@192.168.8.252:10554/tcp/av0_0"
    os.environ["ANALYSIS_STREAM_URL"] = "rtsp://admin:410410410@192.168.8.252:10554/tcp/av0_1"
    os.environ["CAPTURE_BACKEND"] = "subprocess_opencv"
    os.environ["MAIN_CAPTURE_BACKEND"] = "subprocess_opencv"
    os.environ["ANALYSIS_CAPTURE_BACKEND"] = "subprocess_opencv"
    os.environ["CAPTURE_PROCESS_FRAME_TIMEOUT_MS"] = "2000"
    os.environ["CAPTURE_PROCESS_RESTART_MS"] = "500"
    os.environ["CAPTURE_JPEG_QUALITY"] = "60"
    os.environ["CAPTURE_PROCESS_OUTPUT_HEIGHT"] = "720"
    os.environ["CAPTURE_PROCESS_WRITE_FPS"] = "10"
    os.environ["MAIN_CAPTURE_JPEG_QUALITY"] = "55"
    os.environ["MAIN_CAPTURE_PROCESS_OUTPUT_HEIGHT"] = "720"
    os.environ["MAIN_CAPTURE_PROCESS_WRITE_FPS"] = "8"
    os.environ["ENABLE_TRACKING"] = "true"
    os.environ["YOLO_DEVICE"] = "cuda:0"
    os.environ["ENABLE_POSE"] = "true"
    os.environ["POSE_PROVIDER"] = "yolo"
    os.environ["POSE_FPS"] = "3"
    os.environ["POSE_WORKER_FPS"] = "3"
    os.environ["YOLO_POSE_MODEL_PATH"] = "yolov8n-pose.pt"
    os.environ["YOLO_POSE_CONFIDENCE"] = "0.25"
    os.environ["YOLO_POSE_IMGSZ"] = "320"
    os.environ["YOLO_POSE_DEVICE"] = "cuda:0"

    log_file = LOG_PATH.open("a", encoding="utf-8", buffering=1)
    sys.stdout = log_file
    sys.stderr = log_file
    print(f"[{datetime.now().isoformat()}] dual-pose launcher starting", flush=True)

    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, log_level="info")


if __name__ == "__main__":
    main()

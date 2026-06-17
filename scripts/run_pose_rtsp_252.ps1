$env:YOLO_CONFIG_DIR = "D:\vision_service\Ultralytics"
$env:MOCK_CAMERA_ENABLED = "false"
$env:ENABLE_DUAL_STREAM = "true"
$env:DEFAULT_RTSP_URL = "rtsp://admin:410410410@192.168.8.252:10554/tcp/av0_1"
$env:MAIN_STREAM_URL = "rtsp://admin:410410410@192.168.8.252:10554/tcp/av0_0"
$env:ANALYSIS_STREAM_URL = "rtsp://admin:410410410@192.168.8.252:10554/tcp/av0_1"
$env:CAPTURE_BACKEND = "subprocess_opencv"
$env:MAIN_CAPTURE_BACKEND = "subprocess_opencv"
$env:ANALYSIS_CAPTURE_BACKEND = "subprocess_opencv"
$env:CAPTURE_PROCESS_FRAME_TIMEOUT_MS = "2000"
$env:CAPTURE_PROCESS_RESTART_MS = "500"
$env:CAPTURE_JPEG_QUALITY = "60"
$env:CAPTURE_PROCESS_OUTPUT_HEIGHT = "720"
$env:CAPTURE_PROCESS_WRITE_FPS = "10"
$env:MAIN_CAPTURE_JPEG_QUALITY = "55"
$env:MAIN_CAPTURE_PROCESS_OUTPUT_HEIGHT = "720"
$env:MAIN_CAPTURE_PROCESS_WRITE_FPS = "8"
$env:ENABLE_TRACKING = "true"
$env:YOLO_DEVICE = "cuda:0"

$env:ENABLE_POSE = "true"
$env:POSE_PROVIDER = "yolo"
$env:POSE_FPS = "3"
$env:POSE_WORKER_FPS = "3"
$env:YOLO_POSE_MODEL_PATH = "yolov8n-pose.pt"
$env:YOLO_POSE_CONFIDENCE = "0.25"
$env:YOLO_POSE_IMGSZ = "320"
$env:YOLO_POSE_DEVICE = "cuda:0"

Set-Location "D:\vision_service"

$logPath = "D:\vision_service\logs\run_pose_rtsp_252.log"
"[$([DateTime]::Now.ToString('s'))] launch script starting" | Out-File -FilePath $logPath -Encoding utf8 -Append

& "C:\Users\13010\anaconda3\envs\torchgpu\python.exe" -m uvicorn app.main:app --host 127.0.0.1 --port 8000 2>&1 |
    Tee-Object -FilePath $logPath -Append

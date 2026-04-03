#!/usr/bin/env bash
# Lower latency: keep SAM2 off for real-time boxes, or raise --inference-fps / lower --yolo-imgsz.
python3 yolo_sam.py \
  --yolo-model models/yolov8n.pt \
  --yolo-imgsz 416 \
  --sam2-config configs/sam2/sam2_hiera_t.yaml \
  --sam2-checkpoint models/sam2_hiera_tiny.pt \
  --disable-sam2
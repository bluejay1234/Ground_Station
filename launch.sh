
python3 yolo_sam.py \
  --yolo-model models/yolov8n.pt \
  --sam2-config configs/sam2/sam2_hiera_t.yaml\
  --sam2-checkpoint models/sam2_hiera_tiny.pt\
  --disable-sam2
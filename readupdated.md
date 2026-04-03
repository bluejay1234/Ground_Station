# Ground station updates (Joey branch)

This note summarizes changes aimed at **lower end-to-end viewer latency** and related cleanup for the Duckie Drone ground station (`yolo_sam.py` and launch tooling).

## 1. Decoupled video from inference (largest impact)

**Before:** A single loop processed each camera frame in order: decode → YOLO → SAM2 → draw → encode. Slow inference directly delayed every frame shown in the browser.

**After:** Two threads:

- **Capture thread** continuously pulls MJPEG frames, overlays the **most recently completed** detections, and updates the stream. It does not wait for a full YOLO/SAM2 pass on that same frame.
- **Inference thread** runs YOLO and optional SAM2 on a copy of the latest frame at the configured inference rate (`--inference-fps`).

The live video stays close to **camera / pull rate**; bounding boxes and masks may update slightly after the image (acceptable for real-time monitoring).

## 2. Faster inference options

- **`--yolo-imgsz`** — Smaller values (e.g. 416, 320) reduce compute per frame vs the default 640.
- **`--yolo-half`** — Uses FP16 on CUDA when available.
- **`torch.inference_mode()`** — Wraps YOLO prediction and SAM2 propagation to avoid autograd overhead.
- **SAM2 temp JPEGs** — Quality for frames written for SAM2 was lowered slightly (e.g. 95 → 85) to reduce disk I/O during tracking.

## 3. `launch.sh`

- Added a proper shebang.
- Fixed line continuations (space after `\` where needed).
- Includes **`--yolo-imgsz 416`** as a practical default for speed (still uses **`--disable-sam2`** if SAM2 is too heavy for your machine).

## 4. Repository / remote

- Removed the old **`origin`** remote that pointed at another teammate’s GitHub repo so this copy is not treated as a direct clone of that upstream. Add your own `origin` when you have a team remote:

  `git remote add origin <your-repo-url>`

## 5. Intentionally not in tree (reverted)

- **Fisheye undistortion** (`--fisheye-calib`, OpenCV, etc.) was added briefly to align with the Test & Evaluation Report, then **removed** after the team tuned the camera pipeline elsewhere—no fisheye handling in `yolo_sam.py` now.

---

*For questions or follow-ups, coordinate with the embedded-rover / ground-station owners.*

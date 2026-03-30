#!/usr/bin/env bash

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="${ROOT_DIR}/.venv"
MODELS_DIR="${ROOT_DIR}/models"
CONFIGS_DIR="${ROOT_DIR}/configs/sam2"
REQUIREMENTS_FILE="${ROOT_DIR}/requirements.txt"

YOLO_MODEL_PATH="${MODELS_DIR}/yolov8n.pt"
YOLO_MODEL_URL="https://github.com/ultralytics/assets/releases/download/v8.3.0/yolov8n.pt"

SAM2_MODEL_PATH="${MODELS_DIR}/sam2_hiera_tiny.pt"
SAM2_MODEL_URL="https://dl.fbaipublicfiles.com/segment_anything_2/072824/sam2_hiera_tiny.pt"

SAM2_CONFIG_PATH="${CONFIGS_DIR}/sam2_hiera_t.yaml"
SAM2_CONFIG_URL="https://raw.githubusercontent.com/facebookresearch/sam2/main/sam2/configs/sam2/sam2_hiera_t.yaml"

download_file() {
  local url="$1"
  local destination="$2"

  mkdir -p "$(dirname "${destination}")"

  if [[ -f "${destination}" ]]; then
    echo "Skipping existing file: ${destination}"
    return 0
  fi

  echo "Downloading ${destination##*/}..."
  if command -v curl >/dev/null 2>&1; then
    curl -L --fail --progress-bar -o "${destination}" "${url}"
  elif command -v wget >/dev/null 2>&1; then
    wget -O "${destination}" "${url}"
  else
    echo "Error: install curl or wget before running this script." >&2
    exit 1
  fi
}

echo "Project root: ${ROOT_DIR}"

if [[ ! -d "${VENV_DIR}" ]]; then
  echo "Creating virtual environment at ${VENV_DIR}"
  python3 -m venv "${VENV_DIR}"
else
  echo "Using existing virtual environment at ${VENV_DIR}"
fi

# shellcheck disable=SC1091
source "${VENV_DIR}/bin/activate"

python -m pip install --upgrade pip
python -m pip install -r "${REQUIREMENTS_FILE}"

mkdir -p "${MODELS_DIR}" "${CONFIGS_DIR}"

download_file "${YOLO_MODEL_URL}" "${YOLO_MODEL_PATH}"
download_file "${SAM2_MODEL_URL}" "${SAM2_MODEL_PATH}"
download_file "${SAM2_CONFIG_URL}" "${SAM2_CONFIG_PATH}"

echo
echo "Setup complete."
echo "Virtual environment: ${VENV_DIR}"
echo "YOLO model: ${YOLO_MODEL_PATH}"
echo "SAM2 checkpoint: ${SAM2_MODEL_PATH}"
echo "SAM2 config: ${SAM2_CONFIG_PATH}"

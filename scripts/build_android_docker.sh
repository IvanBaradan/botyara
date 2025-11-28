#!/usr/bin/env bash
set -euo pipefail

BUILD_ARGS=("$@")
if [ ${#BUILD_ARGS[@]} -eq 0 ]; then
    BUILD_ARGS=("android" "debug")
fi

IMAGE_TAG="jarvis-buildozer:latest"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "${SCRIPT_DIR}/.." && pwd)"

docker build -f "${PROJECT_ROOT}/docker/Dockerfile.buildozer" -t "${IMAGE_TAG}" "${PROJECT_ROOT}"
docker run --rm -it \
    -v "${PROJECT_ROOT}:/workspace" \
    -w /workspace \
    "${IMAGE_TAG}" \
    buildozer "${BUILD_ARGS[@]}"





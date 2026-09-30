from pathlib import Path


# ---------------------------------------------------------
# Project paths
# ---------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

AUDIO_DIR = PROJECT_ROOT / "audio"
MODEL_DIR = PROJECT_ROOT / "models" / "moonshine"
LOG_DIR = PROJECT_ROOT / "logs"
REPORT_DIR = PROJECT_ROOT / "reports"


# ---------------------------------------------------------
# Moonshine configuration
# ---------------------------------------------------------

LANGUAGE = "en"


# ---------------------------------------------------------
# Application configuration
# ---------------------------------------------------------

APPLICATION_NAME = "NDT Moonshine Voice Assistant"

VERSION = "0.1.0"


# ---------------------------------------------------------
# Create directories automatically
# ---------------------------------------------------------

for directory in [
    AUDIO_DIR,
    MODEL_DIR,
    LOG_DIR,
    REPORT_DIR,
]:
    directory.mkdir(parents=True, exist_ok=True)
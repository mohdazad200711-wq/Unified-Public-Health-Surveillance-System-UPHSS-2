"""
Chest X-ray model adapter slot.

The previous demo MobileNetV2 implementation has been archived outside the
runtime path. This module deliberately keeps the public adapter interface so
the application can start safely while a friend's model is integrated later.
"""

from typing import Any, Dict


FRIEND_MODEL_DIRECTORY = "backend/ml_models/friend_xray_model"
PENDING_MODEL_MESSAGE = (
    "Chest X-ray screening is temporarily disabled while the replacement model "
    "is being integrated. Add the approved model to "
    f"{FRIEND_MODEL_DIRECTORY} and update the X-ray adapter before enabling screening."
)


def is_cnn_available() -> bool:
    """Return false until a replacement X-ray inference adapter loads successfully."""
    return False


def get_xray_model_status() -> str:
    """Expose an honest status for the dashboard and governance views."""
    return "PENDING_FRIEND_MODEL_INTEGRATION"


def analyze_xray(image_bytes: bytes, filename: str = "radiograph.png") -> Dict[str, Any]:
    """Reserve the stable inference interface without running an archived model."""
    raise RuntimeError(PENDING_MODEL_MESSAGE)

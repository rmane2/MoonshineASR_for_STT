"""
NDT-specific voice command interpretation.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class NDTCommand:

    action: str

    method: Optional[str]

    parameters: dict

    original_text: str

    confidence: float


class NDTCommandEngine:

    METHODS = {
        "ultrasonic": "UT",
        "ultrasonic testing": "UT",
        "ut": "UT",

        "phased array": "PAUT",
        "phased array ultrasonic": "PAUT",
        "paut": "PAUT",

        "radiographic": "RT",
        "radiography": "RT",
        "rt": "RT",

        "visual": "VT",
        "visual testing": "VT",
        "vt": "VT",

        "magnetic particle": "MT",
        "magnetic particle testing": "MT",
        "mt": "MT",

        "penetrant": "PT",
        "penetrant testing": "PT",
        "pt": "PT",

        "eddy current": "ET",
        "eddy current testing": "ET",
        "et": "ET",
    }

    def detect_method(self, text: str) -> Optional[str]:

        normalized = text.lower()

        # Longer phrases first.
        for phrase, method in sorted(
            self.METHODS.items(),
            key=lambda item: len(item[0]),
            reverse=True
        ):

            if phrase in normalized:
                return method

        return None

    def parse(self, text: str) -> Optional[NDTCommand]:

        normalized = text.lower().strip()

        method = self.detect_method(normalized)

        # ---------------------------------------------
        # Start
        # ---------------------------------------------

        if (
            "start" in normalized
            or "begin" in normalized
        ):

            if method:

                return NDTCommand(
                    action="START_INSPECTION",
                    method=method,
                    parameters={},
                    original_text=text,
                    confidence=0.95,
                )

        # ---------------------------------------------
        # Stop
        # ---------------------------------------------

        if (
            "stop" in normalized
            or "end" in normalized
        ):

            return NDTCommand(
                action="STOP_INSPECTION",
                method=method,
                parameters={},
                original_text=text,
                confidence=0.95,
            )

        # ---------------------------------------------
        # Pause
        # ---------------------------------------------

        if "pause" in normalized:

            return NDTCommand(
                action="PAUSE_INSPECTION",
                method=method,
                parameters={},
                original_text=text,
                confidence=0.95,
            )

        # ---------------------------------------------
        # Resume
        # ---------------------------------------------

        if "resume" in normalized:

            return NDTCommand(
                action="RESUME_INSPECTION",
                method=method,
                parameters={},
                original_text=text,
                confidence=0.95,
            )

        return None
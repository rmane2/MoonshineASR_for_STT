"""
Generic voice command processing.
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class CommandResult:

    recognized: bool

    command: Optional[str]

    original_text: str

    confidence: float

    message: str


class CommandProcessor:

    def process(self, text: str) -> CommandResult:

        normalized = text.lower().strip()

        if not normalized:

            return CommandResult(
                recognized=False,
                command=None,
                original_text=text,
                confidence=0.0,
                message="No speech detected."
            )

        # ---------------------------------------------
        # Start inspection
        # ---------------------------------------------

        if (
            "start inspection" in normalized
            or "begin inspection" in normalized
        ):

            return CommandResult(
                recognized=True,
                command="START_INSPECTION",
                original_text=text,
                confidence=0.95,
                message="Start inspection command detected."
            )

        # ---------------------------------------------
        # Stop inspection
        # ---------------------------------------------

        if (
            "stop inspection" in normalized
            or "end inspection" in normalized
        ):

            return CommandResult(
                recognized=True,
                command="STOP_INSPECTION",
                original_text=text,
                confidence=0.95,
                message="Stop inspection command detected."
            )

        # ---------------------------------------------
        # Pause inspection
        # ---------------------------------------------

        if "pause inspection" in normalized:

            return CommandResult(
                recognized=True,
                command="PAUSE_INSPECTION",
                original_text=text,
                confidence=0.95,
                message="Pause inspection command detected."
            )

        # ---------------------------------------------
        # Unknown command
        # ---------------------------------------------

        return CommandResult(
            recognized=False,
            command=None,
            original_text=text,
            confidence=0.0,
            message="Command not recognized."
        )
"""
NDT inspection workflow state machine.
"""

from enum import Enum
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


class InspectionState(Enum):

    IDLE = "IDLE"

    RUNNING = "RUNNING"

    PAUSED = "PAUSED"

    COMPLETED = "COMPLETED"


@dataclass
class InspectionSession:

    inspection_id: str

    method: Optional[str]

    state: InspectionState

    started_at: Optional[str] = None

    ended_at: Optional[str] = None


class InspectionManager:

    def __init__(self):

        self.session: Optional[
            InspectionSession
        ] = None

    def start(self, method: str):

        if self.session is not None:

            if self.session.state == InspectionState.RUNNING:

                return False, "Inspection already running."

        inspection_id = datetime.now().strftime(
            "NDT-%Y%m%d-%H%M%S"
        )

        self.session = InspectionSession(

            inspection_id=inspection_id,

            method=method,

            state=InspectionState.RUNNING,

            started_at=datetime.now().isoformat(),
        )

        return True, (
            f"{method} inspection started. "
            f"Inspection ID: {inspection_id}"
        )

    def pause(self):

        if not self.session:

            return False, "No active inspection."

        if self.session.state != InspectionState.RUNNING:

            return False, "Inspection is not running."

        self.session.state = InspectionState.PAUSED

        return True, "Inspection paused."

    def resume(self):

        if not self.session:

            return False, "No inspection exists."

        if self.session.state != InspectionState.PAUSED:

            return False, "Inspection is not paused."

        self.session.state = InspectionState.RUNNING

        return True, "Inspection resumed."

    def stop(self):

        if not self.session:

            return False, "No active inspection."

        if self.session.state in (
            InspectionState.COMPLETED,
            InspectionState.IDLE,
        ):

            return False, "No running inspection."

        self.session.state = InspectionState.COMPLETED

        self.session.ended_at = datetime.now().isoformat()

        return True, "Inspection completed."

    def status(self):

        if not self.session:

            return {
                "state": InspectionState.IDLE.value
            }

        return {
            "inspection_id":
                self.session.inspection_id,

            "method":
                self.session.method,

            "state":
                self.session.state.value,

            "started_at":
                self.session.started_at,

            "ended_at":
                self.session.ended_at,
        }
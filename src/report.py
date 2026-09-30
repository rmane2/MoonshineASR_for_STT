"""
Inspection report generation.
"""

from pathlib import Path
from datetime import datetime

from .config import REPORT_DIR


def generate_report(session):

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    filename = (
        REPORT_DIR /
        f"{session.inspection_id}.txt"
    )

    with open(
        filename,
        "w",
        encoding="utf-8"
    ) as report:

        report.write(
            "NDT INSPECTION REPORT\n"
        )

        report.write(
            "=" * 50
        )

        report.write("\n\n")

        report.write(
            f"Inspection ID: "
            f"{session.inspection_id}\n"
        )

        report.write(
            f"Method: "
            f"{session.method}\n"
        )

        report.write(
            f"State: "
            f"{session.state.value}\n"
        )

        report.write(
            f"Started: "
            f"{session.started_at}\n"
        )

        report.write(
            f"Ended: "
            f"{session.ended_at}\n"
        )

        report.write("\n")
        report.write(
            "Generated: "
            f"{datetime.now().isoformat()}\n"
        )

    return filename
"""
Application entry point for the NDT Moonshine Voice Assistant.
"""

from .microphone import NDTMicrophoneAssistant
from .config import (
    APPLICATION_NAME,
    VERSION,
)


def main():

    print()
    print("=" * 70)

    print(
        f"{APPLICATION_NAME} "
        f"v{VERSION}"
    )

    print("=" * 70)

    print()

    assistant = (
        NDTMicrophoneAssistant()
    )

    try:

        assistant.start()

    except KeyboardInterrupt:

        print()
        print("Application terminated by user.")


if __name__ == "__main__":

    main()
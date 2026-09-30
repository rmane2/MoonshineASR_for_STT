# """
# Real-time microphone transcription using Moonshine.
# """

# from moonshine_voice import MicTranscriber

# from .config import LANGUAGE


# class MicrophoneTranscriber:
#     """
#     Real-time microphone interface.
#     """

#     def __init__(self, language: str = LANGUAGE):
#         self.language = language
#         self.transcriber = None

#     def _on_text(self, text: str):
#         """
#         Called for in-progress transcription.
#         """

#         print(
#             f"\rListening: {text}",
#             end="",
#             flush=True,
#         )

#     def _on_line(self, line):
#         """
#         Called when Moonshine finishes a speech segment.
#         """

#         print()

#         print(
#             f"[FINAL] {line.text}"
#         )

#     def start(self):
#         """
#         Start microphone transcription.
#         """

#         self.transcriber = (
#             MicTranscriber()
#             .language(self.language)
#             .on_text(self._on_text)
#             .on_line(self._on_line)
#         )

#         print("Loading Moonshine...")

#         self.transcriber.load()

#         print()
#         print("=" * 60)
#         print("NDT VOICE ASSISTANT - MICROPHONE")
#         print("=" * 60)
#         print("Speak into your microphone.")
#         print("Press Ctrl+C to stop.")
#         print()

#         self.transcriber.start()


# def main():

#     microphone = MicrophoneTranscriber()

#     try:
#         microphone.start()

#     except KeyboardInterrupt:

#         print()
#         print("Microphone stopped.")


# if __name__ == "__main__":
#     main()

#==========================================================================

# """
# Moonshine microphone + NDT command integration.
# """

# from moonshine_voice import MicTranscriber

# from .config import LANGUAGE
# from .voice_assistant import NDTVoiceAssistant


# class NDTMicrophoneAssistant:

#     def __init__(self):

#         self.assistant = (
#             NDTVoiceAssistant()
#         )

#         self.transcriber = None

#     def on_text(self, text: str):

#         # In-progress speech.

#         print(
#             f"\rListening: {text}",
#             end="",
#             flush=True,
#         )

#     def on_line(self, line):

#         # Completed speech.

#         print()

#         text = line.text

#         print(
#             f"Speech: {text}"
#         )

#         response = (
#             self.assistant.process_text(text)
#         )

#         print(
#             f"ASSISTANT: {response}"
#         )

#         print()

#     def start(self):

#         self.transcriber = (
#             MicTranscriber()

#             .language(LANGUAGE)

#             .on_text(
#                 self.on_text
#             )

#             .on_line(
#                 self.on_line
#             )
#         )

#         print("Loading Moonshine...")

#         self.transcriber.load()

#         print()
#         print("=" * 70)
#         print("       NDT AI VOICE ASSISTANT")
#         print("=" * 70)

#         print()
#         print("Available example commands:")
#         print()
#         print("  Start ultrasonic inspection")
#         print("  Start visual inspection")
#         print("  Start magnetic particle inspection")
#         print("  Pause inspection")
#         print("  Resume inspection")
#         print("  Stop inspection")
#         print()
#         print("Speak now.")
#         print("Press Ctrl+C to exit.")
#         print()

#         self.transcriber.start()


# def main():

#     assistant = NDTMicrophoneAssistant()

#     try:

#         assistant.start()

#     except KeyboardInterrupt:

#         print()
#         print("Voice assistant stopped.")


# if __name__ == "__main__":

#     main()

#===============================================================================

"""
Microphone interface for the NDT Moonshine Voice Assistant.

Moonshine's MicTranscriber.start() starts the microphone
asynchronously, so this application must remain alive
after calling start().
"""

import time

from moonshine_voice import MicTranscriber

from .config import LANGUAGE
from .voice_assistant import NDTVoiceAssistant


class NDTMicrophoneAssistant:

    def __init__(self):

        self.assistant = NDTVoiceAssistant()
        self.transcriber = None

    def on_text(self, text: str):

        print(
            f"\rListening: {text}",
            end="",
            flush=True
        )

    def on_line(self, line):

        print()

        text = line.text

        print(f"Speech: {text}")

        response = self.assistant.process_text(text)

        print(f"ASSISTANT: {response}")

        print()

    def start(self):

        self.transcriber = (
            MicTranscriber()
            .language(LANGUAGE)
            .on_text(self.on_text)
            .on_line(self.on_line)
        )

        print("Loading Moonshine...")

        self.transcriber.load()

        print()
        print("=" * 70)
        print("       NDT AI VOICE ASSISTANT")
        print("=" * 70)
        print()

        print("Available example commands:")
        print()

        print("  Start ultrasonic inspection")
        print("  Start visual inspection")
        print("  Start magnetic particle inspection")
        print("  Pause inspection")
        print("  Resume inspection")
        print("  Stop inspection")

        print()
        print("Speak now.")
        print("Press Ctrl+C to exit.")
        print()

        # Start microphone transcription.
        self.transcriber.start()

        # IMPORTANT:
        # MicTranscriber.start() is non-blocking.
        # Keep this Python process alive so Moonshine
        # can continue receiving microphone audio.

        try:

            while True:
                time.sleep(0.1)

        except KeyboardInterrupt:

            print()
            print("Stopping microphone...")

            self.stop()

    def stop(self):

        if self.transcriber is not None:

            try:
                self.transcriber.stop()

            except Exception as error:

                print(
                    f"Warning while stopping Moonshine: {error}"
                )

            self.transcriber = None


def main():

    assistant = NDTMicrophoneAssistant()

    assistant.start()


if __name__ == "__main__":
    main()
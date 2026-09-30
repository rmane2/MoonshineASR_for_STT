# """
# Main NDT voice assistant logic.
# """

# from .ndt_commands import NDTCommandEngine
# from .inspection import InspectionManager
# from .logger import get_logger


# class NDTVoiceAssistant:

#     def __init__(self):

#         self.command_engine = NDTCommandEngine()

#         self.inspection_manager = (
#             InspectionManager()
#         )

#         self.logger = get_logger()

#     def process_text(self, text: str) -> str:

#         self.logger.info(
#             "Voice command received: %s",
#             text
#         )
            
#         print()
#         print(f"USER: {text}")

#         command = self.command_engine.parse(text)

#         if command is None:

#             return (
#                 "I did not understand the NDT command."
#             )

#         self.logger.info(
#             "Command response: %s",
#             message
#             )

#         print(
#             f"COMMAND: {command.action}"
#         )

#         print(
#             f"METHOD: {command.method}"
#         )

#         # ---------------------------------------------
#         # START
#         # ---------------------------------------------

#         if command.action == "START_INSPECTION":

#             success, message = (
#                 self.inspection_manager.start(
#                     command.method
#                 )
#             )

#             self.logger.info(
#                 "Command response: %s",
#                 message
#             )
#             return message

#         # ---------------------------------------------
#         # STOP
#         # ---------------------------------------------

#         if command.action == "STOP_INSPECTION":

#             success, message = (
#                 self.inspection_manager.stop()
#             )

#             self.logger.info(
#                 "Command response: %s",
#                 message
#             )
#             return message

#         # ---------------------------------------------
#         # PAUSE
#         # ---------------------------------------------

#         if command.action == "PAUSE_INSPECTION":

#             success, message = (
#                 self.inspection_manager.pause()
#             )

#             self.logger.info(
#                 "Command response: %s",
#                 message
#             )

#             return message

#         # ---------------------------------------------
#         # RESUME
#         # ---------------------------------------------

#         if command.action == "RESUME_INSPECTION":

#             success, message = (
#                 self.inspection_manager.resume()
#             )

#             self.logger.info(
#                 "Command response: %s",
#                 message
#             )

#             return message

#         message = (
#             "Command recognized but not implemented."
#         )

#         self.logger.info(
#                 "Command response: %s",
#                 message
#             )

#         #return "Command recognized but not implemented."
#         return message

"""
Main NDT voice assistant logic.

Pipeline:

    Speech
        ↓
    Moonshine ASR
        ↓
    Text
        ↓
    NDT command parser
        ↓
    Inspection manager
        ↓
    Logging
"""

from .ndt_commands import NDTCommandEngine
from .inspection import InspectionManager
from .logger import get_logger


class NDTVoiceAssistant:

    def __init__(self):

        self.command_engine = NDTCommandEngine()
        self.inspection_manager = InspectionManager()
        self.logger = get_logger()

        self.logger.info(
            "NDT Voice Assistant initialized."
        )

    def process_text(self, text: str) -> str:

        self.logger.info(
            "Voice command received: %s",
            text
        )

        print()
        print(f"USER: {text}")

        # --------------------------------------------------
        # Parse the spoken text
        # --------------------------------------------------

        command = self.command_engine.parse(text)

        # --------------------------------------------------
        # No command recognized
        # --------------------------------------------------

        if command is None:

            message = (
                "I did not understand "
                "the NDT command."
            )

            self.logger.warning(
                "Command not recognized: %s",
                text
            )

            self.logger.info(
                "Command response: %s",
                message
            )

            return message

        # --------------------------------------------------
        # Command recognized
        # --------------------------------------------------

        self.logger.info(
            "NDT command recognized: "
            "action=%s | method=%s | confidence=%.2f",
            command.action,
            command.method,
            command.confidence
        )

        print(f"COMMAND: {command.action}")
        print(f"METHOD: {command.method}")

        # --------------------------------------------------
        # IMPORTANT:
        # Give message a default value before processing
        # any command.
        # --------------------------------------------------

        message = (
            "Command recognized, "
            "but no response was generated."
        )

        # --------------------------------------------------
        # START INSPECTION
        # --------------------------------------------------

        if command.action == "START_INSPECTION":

            if command.method is None:

                message = (
                    "Inspection method was not specified."
                )

                self.logger.warning(
                    "Start inspection requested without method."
                )

            else:

                success, message = (
                    self.inspection_manager.start(
                        command.method
                    )
                )

                if success:

                    self.logger.info(
                        "Inspection started: "
                        "method=%s | message=%s",
                        command.method,
                        message
                    )

                else:

                    self.logger.warning(
                        "Inspection start failed: %s",
                        message
                    )

        # --------------------------------------------------
        # STOP INSPECTION
        # --------------------------------------------------

        elif command.action == "STOP_INSPECTION":

            success, message = (
                self.inspection_manager.stop()
            )

            if success:

                self.logger.info(
                    "Inspection stopped: %s",
                    message
                )

            else:

                self.logger.warning(
                    "Inspection stop failed: %s",
                    message
                )

        # --------------------------------------------------
        # PAUSE INSPECTION
        # --------------------------------------------------

        elif command.action == "PAUSE_INSPECTION":

            success, message = (
                self.inspection_manager.pause()
            )

            if success:

                self.logger.info(
                    "Inspection paused."
                )

            else:

                self.logger.warning(
                    "Inspection pause failed: %s",
                    message
                )

        # --------------------------------------------------
        # RESUME INSPECTION
        # --------------------------------------------------

        elif command.action == "RESUME_INSPECTION":

            success, message = (
                self.inspection_manager.resume()
            )

            if success:

                self.logger.info(
                    "Inspection resumed."
                )

            else:

                self.logger.warning(
                    "Inspection resume failed: %s",
                    message
                )

        # --------------------------------------------------
        # Unknown command action
        # --------------------------------------------------

        else:

            message = (
                "Command recognized but "
                "not implemented."
            )

            self.logger.warning(
                "Recognized command not implemented: %s",
                command.action
            )

        # --------------------------------------------------
        # Final response
        # --------------------------------------------------

        self.logger.info(
            "Command response: %s",
            message
        )

        return message
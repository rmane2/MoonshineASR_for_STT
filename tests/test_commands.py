# from src.commands import CommandProcessor


# def test_start_inspection():

#     processor = CommandProcessor()

#     result = processor.process(
#         "Start inspection"
#     )

#     assert result.recognized is True

#     assert (
#         result.command ==
#         "START_INSPECTION"
#     )


# def test_stop_inspection():

#     processor = CommandProcessor()

#     result = processor.process(
#         "Stop inspection"
#     )

#     assert result.recognized is True

#     assert (
#         result.command ==
#         "STOP_INSPECTION"
#     )


# def test_unknown_command():

#     processor = CommandProcessor()

#     result = processor.process(
#         "What is the weather?"
#     )

#     assert result.recognized is False


from .ndt_commands import NDTCommandEngine


def main():

    engine = NDTCommandEngine()

    test_commands = [
        "Start ultrasonic inspection",
        "Start visual inspection",
        "Start magnetic particle inspection",
        "Pause inspection",
        "Resume inspection",
        "Stop inspection",
        "Hello assistant",
    ]

    for text in test_commands:

        print()
        print("=" * 60)
        print(f"Input: {text}")

        command = engine.parse(text)

        if command is None:

            print("Result: No command recognized")

        else:

            print(f"Action: {command.action}")
            print(f"Method: {command.method}")
            print(f"Parameters: {command.parameters}")
            print(f"Confidence: {command.confidence}")


if __name__ == "__main__":
    main()
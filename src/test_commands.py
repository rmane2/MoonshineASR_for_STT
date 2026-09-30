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
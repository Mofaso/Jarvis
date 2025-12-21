from core.speaker import Speaker
from core.listener import Listener
from core.brain import Brain


def main():
    speaker = Speaker()
    listener = Listener()
    brain = Brain(speaker)

    speaker.speak("Jarvis is online. Say hey Jarvis to activate.")

    try:
        while True:
            # 1️⃣ Wait for wake word
            if not listener.listen_for_wake_word():
                continue

            speaker.speak("Yes?")

            # 2️⃣ Listen for command
            command = listener.listen_command()
            if not command:
                speaker.speak("I didn't catch that.")
                continue

            command = command.lower()

            # 3️⃣ Exit condition
            if "exit" in command or "quit" in command:
                speaker.speak("Shutting down. Goodbye.")
                break

            # 4️⃣ Process command
            response = brain.process(command)

            if response:
                speaker.speak(response)
            else:
                speaker.speak("I don't know how to do that yet.")

    except KeyboardInterrupt:
        print("\n[Jarvis] Manual shutdown.")

    finally:
        speaker.shutdown()


if __name__ == "__main__":
    main()

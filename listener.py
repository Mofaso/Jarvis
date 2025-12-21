import speech_recognition as sr

WAKE_WORDS = ["jarvis", "hey jarvis"]

class Listener:
    def __init__(self):
        try:
            self.recognizer = sr.Recognizer()
            self.microphone = sr.Microphone()
            self.recognizer.energy_threshold = 300
            self.recognizer.pause_threshold = 0.8
        except Exception as e:
            print("[Listener] Microphone unavailable:", e)
            self.microphone = None

    def listen_for_wake_word(self) -> bool:
        if not self.microphone:
            typed = input("You (type wake word): ").lower()
            return any(w in typed for w in WAKE_WORDS)

        with self.microphone as source:
            print("[Listener] Waiting for wake word...")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = self.recognizer.listen(source)

        try:
            text = self.recognizer.recognize_google(audio).lower()
            print(f"You (heard): {text}")
            return any(w in text for w in WAKE_WORDS)
        except:
            return False

    def listen_command(self) -> str:
        if not self.microphone:
            return input("You (command): ").lower()

        with self.microphone as source:
            print("[Listener] Listening for command...")
            audio = self.recognizer.listen(source)

        try:
            text = self.recognizer.recognize_google(audio).lower()
            print(f"You (command): {text}")
            return text
        except:
            return ""

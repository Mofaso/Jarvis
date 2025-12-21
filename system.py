import webbrowser
import os
import platform

class SystemCommands:

    def open_youtube(self) -> str:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube"

    def open_google(self) -> str:
        webbrowser.open("https://www.google.com")
        return "Opening Google"

    def open_chrome(self) -> str:
        if platform.system() == "Windows":
            os.system("start chrome")
            return "Opening Chrome"
        return "Chrome not supported on this system"

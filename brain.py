from datetime import datetime
from commands.system import SystemCommands
from commands.windows_apps import WindowsApps


class Brain:
    def __init__(self, speaker=None):
        self.system = SystemCommands()
        self.apps = WindowsApps()
        self.speaker = speaker

        # 🔹 APP NAME → WINDOWS APP ID
        self.app_map = {
            "youtube": "Chrome._crx_agimnkijcamfeangaknmldooml",
            "instagram": "Facebook.InstagramBeta_8xx8rvfyw5nnt!App",
            "chatgpt": "OpenAI.ChatGPT-Desktop_2p2nqsd0c76g0!ChatGPT",
            "whatsapp": "5319275A.WhatsAppDesktop_cv1g1gvanyjgm!App",
            "copilot": "Microsoft.Copilot_8wekyb3d8bbwe!App",
            "github": "Chrome._crx_mjoklplbddpnokjaffbmgbkkgg",
            "google classroom": "Chrome._crx_kjcjfanhihmolck.UserData.Profile5",
            "google gemini": "Chrome._crx_jcjjegfjgkmodgojcdokhngekc",
            "replit": "Chrome._crx_hcmlpfkdhjfhicn.UserData.Profile5",
            "calculator": "Microsoft.WindowsCalculator_8wekyb3d8bbwe!App",
            "camera": "Microsoft.WindowsCamera_8wekyb3d8bbwe!App",
            "visual studio code": "Microsoft.VisualStudioCode",
            "clock": "Microsoft.WindowsAlarms_8wekyb3d8bbwe!App",
            "calendar": "Microsoft.WindowsCalendar_8wekyb3d8bbwe!App",
            "mail": "Microsoft.WindowsMail_8wekyb3d8bbwe!App",
            "chrome": "Chrome",
            "settings": "windows.immersivecontrolpanel_cw5n1h2txyewy!microsoft.windows.immersivecontrolpanel"
        }

    def process(self, command: str):
        command = command.lower().strip()

        # 🕒 Time
        if "time" in command:
            return self.get_time()

        # 🟢 Open installed apps
        if command.startswith("open"):
            app_name = command.replace("open", "", 1).strip()

            if app_name in self.app_map:
                opened = self.apps.open_app(self.app_map[app_name])
                if opened:
                    return f"Opening {app_name}"
                else:
                    return f"{app_name} app is not installed"

            return f"I don't recognize the app {app_name}"

        return None

    def get_time(self) -> str:
        now = datetime.now()
        return f"The time is {now.strftime('%I:%M %p')}"

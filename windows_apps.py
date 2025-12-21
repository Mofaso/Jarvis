import subprocess

class WindowsApps:
    def open_app(self, app_id: str) -> bool:
        try:
            subprocess.run(
                ["powershell", "-Command", f"start shell:AppsFolder\\{app_id}"],
                check=True
            )
            return True
        except Exception as e:
            print("[WindowsApps] Failed to open app:", e)
            return False

"""
POFBotz - Session Manager
Initializes undetected Chrome with persistent profiles for Plenty of Fish (POF).
"""

import os
import time
from pathlib import Path
import undetected_chromedriver as uc
from selenium import webdriver


class POFSession:
    def __init__(self, headless=False, profile_name="pof_chrome_profile"):
        self.headless = headless
        self.profile_dir = Path(__file__).parent / profile_name
        self.browser = None
        self._init_browser()

    def _get_installed_chrome_version(self):
        """Auto-detects the major version of Google Chrome installed on Windows."""
        import winreg
        for hkey, subkey in [
            (winreg.HKEY_CURRENT_USER, r"Software\Google\Chrome\BLBeacon"),
            (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Google\Chrome\BLBeacon"),
            (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\WOW6432Node\Google\Chrome\BLBeacon")
        ]:
            try:
                key = winreg.OpenKey(hkey, subkey)
                version, _ = winreg.QueryValueEx(key, "version")
                return int(version.split('.')[0])
            except Exception:
                continue
        try:
            import subprocess
            cmd = 'powershell -command "(Get-Item (Get-ItemProperty \'HKLM:\\Software\\Microsoft\\Windows\\CurrentVersion\\App Paths\\chrome.exe\').\'(default)\').VersionInfo.ProductVersion"'
            out = subprocess.check_output(cmd, shell=True, text=True).strip()
            return int(out.split('.')[0])
        except Exception:
            pass
        return None

    def _init_browser(self):
        """Creates the undetected Chrome driver with persistent session."""
        print("\n[+] Initializing Chrome Browser for Plenty of Fish...")
        os.makedirs(self.profile_dir, exist_ok=True)
        Path(os.path.join(self.profile_dir, 'First Run')).touch()

        options = uc.ChromeOptions()
        options.add_argument(f"--user-data-dir={self.profile_dir}")
        options.add_argument('--no-first-run --no-service-autorun --password-store=basic')
        options.add_argument("--lang=en-US")

        if self.headless:
            options.add_argument('--headless=new')

        chrome_ver = self._get_installed_chrome_version()
        try:
            if chrome_ver:
                self.browser = uc.Chrome(options=options, version_main=chrome_ver)
            else:
                self.browser = uc.Chrome(options=options)
        except Exception as e:
            print(f"[!] Fallback to standard selenium driver: {e}")
            self.browser = webdriver.Chrome(options=options)

        print("[+] Chrome Browser ready!")

    def check_login(self):
        """Navigates to POF and checks login state."""
        self.browser.get("https://www.pof.com")
        time.sleep(3)

        current_url = self.browser.current_url.lower()
        if "login" in current_url or "register" in current_url:
            print("\n[!] User is not logged into POF yet.")
            print("[!] Please log in to your POF account in the opened Chrome window.")
            print("[!] Once logged in, your session and cookies will be saved forever!")
            input("\n>>> After successfully logging in, press [ENTER] here to start bot: ")
            return True
        return True

    def close(self):
        """Closes browser session."""
        if self.browser:
            try:
                self.browser.quit()
            except Exception:
                pass

"""
SocialBotz - Rock-Solid Single Browser Engine
Guarantees ONE and ONLY ONE Chrome browser is used.
Attaches to port 9222 (your existing Chrome) or keeps a single persistent window.
Zero new windows on publish!
"""

import os
import time
import socket
from pathlib import Path
import undetected_chromedriver as uc
from selenium import webdriver

SHARED_DRIVER = None


def get_chrome_version():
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


def is_port_in_use(port=9222):
    """Checks if Chrome remote debugging port is open."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(0.5)
            return s.connect_ex(('127.0.0.1', port)) == 0
    except Exception:
        return False


def get_shared_browser():
    """
    Returns the ONE AND ONLY Chrome browser instance.
    Never spawns extra windows if one is already open.
    """
    global SHARED_DRIVER

    # 1. Reuse existing driver if alive
    if SHARED_DRIVER is not None:
        try:
            # Ping window handles to verify it's open
            if len(SHARED_DRIVER.window_handles) > 0:
                return SHARED_DRIVER
        except Exception:
            SHARED_DRIVER = None

    # 2. If Chrome is already running with port 9222, ATTACH TO IT DIRECTLY (No new window!)
    if is_port_in_use(9222):
        try:
            print("[+] Attaching directly to your open Chrome browser (Port 9222)...")
            options = webdriver.ChromeOptions()
            options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
            driver = webdriver.Chrome(options=options)
            SHARED_DRIVER = driver
            return driver
        except Exception as e:
            print(f"[!] Remote debug attach note: {e}")

    # 3. Otherwise create ONE persistent single browser
    print("[+] Launching single persistent Chrome window...")
    profile_dir = Path(__file__).parent.parent / "profiles" / "unified_social_profile"
    os.makedirs(profile_dir, exist_ok=True)

    options = uc.ChromeOptions()
    options.add_argument(f"--user-data-dir={profile_dir}")
    options.add_argument("--remote-debugging-port=9222")
    options.add_argument('--no-first-run --no-service-autorun --password-store=basic')
    options.add_argument("--lang=en-US")

    chrome_ver = get_chrome_version()
    try:
        if chrome_ver:
            driver = uc.Chrome(options=options, version_main=chrome_ver)
        else:
            driver = uc.Chrome(options=options)
    except Exception as e:
        print(f"[!] Fallback to standard selenium driver: {e}")
        driver = webdriver.Chrome(options=options)

    SHARED_DRIVER = driver
    return driver


def switch_to_or_open_tab(driver, domain, target_url):
    """
    Switches to an existing open tab matching 'domain' (x.com, instagram.com, reddit.com).
    Never opens a duplicate tab if one is already open!
    """
    try:
        for handle in driver.window_handles:
            try:
                driver.switch_to.window(handle)
                if domain in driver.current_url.lower():
                    return handle
            except Exception:
                continue

        # If no tab for domain exists, navigate in current or open ONE new tab
        if len(driver.window_handles) == 1 and driver.current_url in ["about:blank", "data:,"]:
            driver.get(target_url)
        else:
            driver.execute_script(f"window.open('{target_url}', '_blank');")
            time.sleep(1)
            driver.switch_to.window(driver.window_handles[-1])

    except Exception as e:
        print(f"[!] Tab switch note: {e}")
        try:
            driver.get(target_url)
        except Exception:
            pass

    time.sleep(1.5)
    return driver.current_window_handle


def open_unified_login_browser():
    """Opens a single Chrome window with X, Instagram, and Reddit tabs."""
    driver = get_shared_browser()
    switch_to_or_open_tab(driver, "x.com", "https://x.com/home")
    switch_to_or_open_tab(driver, "instagram.com", "https://www.instagram.com/")
    switch_to_or_open_tab(driver, "reddit.com", "https://www.reddit.com/")
    return driver

"""
TinderBotz - AdsPower Local API Integration
Connects directly to an active AdsPower anti-detect browser profile for safe Tinder automation.
"""

import time
import random
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

# ============================================================
# ⚙️ Configuration Settings
# ============================================================
# Your AdsPower Profile ID
PROFILE_ID = "k1fsuql2"

# Snapchat username for outreach
SNAPCHAT_USERNAME = "amelia99x"

# Target likes count and ratio
TOTAL_LIKES_TARGET = 50
LIKE_CHANCE = 0.80  # 80% Likes, 20% Dislikes for natural behavior


def start_adspower_browser(profile_id):
    """Starts the AdsPower profile via Local API and returns Selenium driver."""
    print(f"\n[+] Requesting AdsPower Profile ({profile_id}) startup...")
    
    ports = [50325, 20725]
    api_response = None

    for port in ports:
        try:
            url = f"http://127.0.0.1:{port}/api/v1/browser/start?user_id={profile_id}"
            res = requests.get(url, timeout=5).json()
            if res.get("code") == 0:
                api_response = res
                print(f"[+] Connected to AdsPower Local API on port {port}")
                break
        except Exception:
            continue

    if not api_response or api_response.get("code") != 0:
        print("\n[!] Could not connect to AdsPower Local API.")
        print("[!] Ensure AdsPower application is currently open on your PC.")
        return None, None

    selenium_driver_path = api_response["data"]["webdriver"]
    selenium_debugger_address = api_response["data"]["ws"]["selenium"]

    print("[+] AdsPower browser opened successfully!")
    
    # Attach Selenium to the AdsPower debugger address
    chrome_options = Options()
    chrome_options.add_experimental_option("debuggerAddress", selenium_debugger_address)
    
    driver = webdriver.Chrome(service=webdriver.chrome.service.Service(selenium_driver_path), options=chrome_options)
    return driver, profile_id


def stop_adspower_browser(profile_id):
    """Closes the AdsPower browser profile cleanly via Local API."""
    for port in [50325, 20725]:
        try:
            url = f"http://127.0.0.1:{port}/api/v1/browser/stop?user_id={profile_id}"
            requests.get(url, timeout=3)
            print("[+] AdsPower browser session closed.")
            break
        except Exception:
            pass


def keyboard_swipe_profiles(driver, amount=50, like_ratio=0.80):
    """Simulates realistic human-like keyboard swiping on Tinder."""
    print(f"\n[+] Starting Auto-Swipe (Target: {amount} profiles)...")
    body = driver.find_element(By.TAG_NAME, "body")
    liked_count = 0

    for i in range(1, amount + 1):
        if random.random() < like_ratio:
            body.send_keys(Keys.ARROW_RIGHT)  # Like
            liked_count += 1
            action_type = "LIKE (Right Arrow)"
        else:
            body.send_keys(Keys.ARROW_LEFT)   # Dislike / Pass
            action_type = "PASS (Left Arrow)"

        # Handle random popups (Dismiss / ESC)
        if random.random() < 0.15:
            body.send_keys(Keys.ESCAPE)

        # Human-like delay between 1.5s - 3.5s
        delay = round(random.uniform(1.5, 3.5), 2)
        time.sleep(delay)
        print(f"[{i}/{amount}] {action_type} | Next swipe in {delay}s...")

    print(f"\n[+] Swiping complete! Total liked: {liked_count} profiles.")


def main():
    print("=" * 60)
    print("      TinderBotz - AdsPower Local API Automation")
    print("=" * 60)

    # 1. Connect to AdsPower browser
    driver, profile_id = start_adspower_browser(PROFILE_ID)
    if not driver:
        return

    try:
        # 2. Navigate to Tinder
        print("\n[+] Navigating to https://tinder.com ...")
        driver.get("https://tinder.com/app/recs")
        time.sleep(5)

        # 3. Check login state
        if "login" in driver.current_url.lower():
            print("\n[!] Please log in to Tinder inside the opened AdsPower window.")
            print("[!] Once logged in, your session will be saved forever in AdsPower.")
            input(">>> After logging in and seeing cards, press [ENTER] here to continue: ")

        # 4. Run Auto Swiper
        keyboard_swipe_profiles(driver, amount=TOTAL_LIKES_TARGET, like_ratio=LIKE_CHANCE)

    except KeyboardInterrupt:
        print("\n[!] Script stopped by user.")
    except Exception as e:
        print(f"\n[!] Error encountered: {e}")
    finally:
        print("\n[+] Session finished.")


if __name__ == "__main__":
    main()

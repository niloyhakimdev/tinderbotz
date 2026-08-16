"""
SocialBotz - Resilient Twitter / X Automation Module
Executes inside your active Chrome window with robust selector fallbacks.
"""

import time
import random
import os
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from engine.browser_helper import switch_to_or_open_tab, get_shared_browser


class TwitterBot:
    def __init__(self, driver=None, log_callback=print):
        self.driver = driver or get_shared_browser()
        self.log = log_callback

    def activate_tab(self):
        """Switches to the open Twitter/X tab in your browser."""
        self.log("🌐 Switching to Twitter/X tab in your browser...")
        switch_to_or_open_tab(self.driver, "x.com", "https://x.com/home")
        time.sleep(2)

    def is_logged_in(self):
        """Checks if Twitter/X is logged in."""
        current_url = self.driver.current_url.lower()
        if "login" in current_url or "i/flow/login" in current_url:
            return False
        try:
            self.driver.find_element(By.XPATH, "//a[@aria-label='Post' or @href='/compose/post' or @aria-label='Twitter']")
            return True
        except Exception:
            return "x.com" in current_url and "login" not in current_url

    def post_tweet(self, text, image_path=None):
        """Posts a tweet in your active Twitter tab."""
        self.activate_tab()
        self.log(f"📝 Preparing to tweet: \"{text[:45]}...\"")
        self.driver.get("https://x.com/compose/post")
        time.sleep(3)

        try:
            # Fallback selectors for Tweet composer
            editor = None
            for xpath in [
                "//div[@role='textbox' and @data-testid='tweetTextarea_0']",
                "//div[@role='textbox']",
                "//div[@contenteditable='true']"
            ]:
                try:
                    editor = WebDriverWait(self.driver, 6).until(
                        EC.presence_of_element_located((By.XPATH, xpath))
                    )
                    if editor:
                        break
                except Exception:
                    continue

            if not editor:
                self.log("⚠️ Could not locate tweet input box. Are you logged into Twitter?")
                return False

            editor.click()
            time.sleep(1)
            editor.send_keys(text)
            time.sleep(1)

            # Image upload
            if image_path and os.path.exists(image_path):
                self.log(f"🖼️ Attaching photo: {os.path.basename(image_path)}")
                try:
                    file_input = self.driver.find_element(By.XPATH, "//input[@data-testid='fileInput' or @type='file']")
                    file_input.send_keys(os.path.abspath(image_path))
                    time.sleep(3)
                except Exception as ie:
                    self.log(f"[-] Image upload note: {ie}")

            # Post Button
            post_btn = None
            for xpath in [
                "//button[@data-testid='tweetButton']",
                "//button[@data-testid='tweetButtonInline']",
                "//div[@role='button']//span[text()='Post' or text()='Tweet']"
            ]:
                try:
                    post_btn = self.driver.find_element(By.XPATH, xpath)
                    if post_btn:
                        break
                except Exception:
                    continue

            if post_btn:
                post_btn.click()
                self.log("✅ Tweet published successfully on Twitter!")
                time.sleep(4)
                return True
            else:
                self.log("❌ Could not find 'Post' button.")
                return False

        except Exception as e:
            self.log(f"❌ Error posting tweet: {e}")
            return False

    def auto_like_hashtags(self, hashtags, count=15, min_delay=3.0, max_delay=7.0):
        """Searches target hashtags and likes recent tweets."""
        self.activate_tab()
        self.log(f"🎯 Starting Twitter Auto-Liker (Target: {count} likes)...")
        liked_total = 0

        for tag in hashtags:
            if liked_total >= count:
                break

            query = tag.strip('#')
            search_url = f"https://x.com/search?q=%23{query}&f=live"
            self.log(f"🔍 Searching live tweets for: #{query}")
            self.driver.get(search_url)
            time.sleep(4)

            for _ in range(3):
                if liked_total >= count:
                    break

                try:
                    like_buttons = self.driver.find_elements(By.XPATH, "//button[@data-testid='like']")
                    for btn in like_buttons:
                        if liked_total >= count:
                            break
                        try:
                            self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
                            time.sleep(0.5)
                            btn.click()
                            liked_total += 1
                            self.log(f"❤️ Liked tweet #{liked_total} under #{query}")
                            
                            delay = round(random.uniform(min_delay, max_delay), 2)
                            time.sleep(delay)
                        except Exception:
                            continue

                    self.driver.execute_script("window.scrollBy(0, 800);")
                    time.sleep(2)

                except Exception as e:
                    self.log(f"[-] Scroll note: {e}")

        self.log(f"🎉 Twitter Auto-Like complete! Total: {liked_total}")
        return liked_total

    def close(self):
        """Keep browser tab open."""
        pass

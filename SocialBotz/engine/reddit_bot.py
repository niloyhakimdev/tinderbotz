"""
SocialBotz - Reddit Automation Module
Controls open Reddit tab in the single shared browser.
"""

import time
import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from engine.browser_helper import switch_to_or_open_tab, get_shared_browser


class RedditBot:
    def __init__(self, driver=None, log_callback=print):
        self.driver = driver or get_shared_browser()
        self.log = log_callback

    def activate_tab(self):
        """Switches to the open Reddit tab in the current browser."""
        self.log("🌐 Switching to Reddit tab in your browser...")
        switch_to_or_open_tab(self.driver, "reddit.com", "https://www.reddit.com/")
        time.sleep(2)

    def is_logged_in(self):
        """Checks if Reddit is logged in."""
        current_url = self.driver.current_url.lower()
        if "login" in current_url:
            return False
        try:
            self.driver.find_element(By.XPATH, "//a[contains(@href, '/submit') or @aria-label='Create post' or contains(@href, '/user/')]")
            return True
        except Exception:
            return "reddit.com" in current_url and "login" not in current_url

    def submit_post(self, subreddit, title, body_text="", image_path=None):
        """Submits a post to a specific subreddit in the shared browser."""
        clean_sub = subreddit.replace("r/", "").strip()
        submit_url = f"https://www.reddit.com/r/{clean_sub}/submit"
        self.log(f"📝 Opening r/{clean_sub} submit page in browser...")
        self.driver.get(submit_url)
        time.sleep(4)

        try:
            # Type Title
            title_input = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.XPATH, "//textarea[@placeholder='Title' or contains(@name, 'title')]"))
            )
            title_input.click()
            title_input.send_keys(title)
            time.sleep(1)

            # If image provided, switch to Images tab
            if image_path and os.path.exists(image_path):
                self.log(f"🖼️ Uploading photo to r/{clean_sub}: {os.path.basename(image_path)}")
                try:
                    img_tab = self.driver.find_element(By.XPATH, "//button[contains(., 'Images') or contains(., 'Images & Video')]")
                    img_tab.click()
                    time.sleep(1.5)
                    file_input = self.driver.find_element(By.XPATH, "//input[@type='file']")
                    file_input.send_keys(os.path.abspath(image_path))
                    time.sleep(3)
                except Exception as e:
                    self.log(f"[-] Image tab note: {e}")

            # Type Body text if present
            if body_text and not image_path:
                try:
                    body_box = self.driver.find_element(By.XPATH, "//div[@role='textbox' or @data-lexical-editor='true']")
                    body_box.click()
                    body_box.send_keys(body_text)
                    time.sleep(1)
                except Exception:
                    pass

            # Click Submit/Post button
            post_btn = self.driver.find_element(By.XPATH, "//button[text()='Post' or text()='Submit']")
            post_btn.click()
            self.log(f"✅ Post submitted to r/{clean_sub} successfully!")
            time.sleep(5)
            return True

        except Exception as e:
            self.log(f"❌ Error posting to r/{clean_sub}: {e}")
            return False

    def close(self):
        """Keep browser tab open, do not quit."""
        pass

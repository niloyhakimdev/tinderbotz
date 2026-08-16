"""
SocialBotz - Resilient Instagram Web Automation Module
Executes inside your active Chrome window with robust selector fallbacks.
"""

import time
import random
import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from engine.browser_helper import switch_to_or_open_tab, get_shared_browser


class InstagramBot:
    def __init__(self, driver=None, log_callback=print):
        self.driver = driver or get_shared_browser()
        self.log = log_callback

    def activate_tab(self):
        """Switches to the open Instagram tab in your browser."""
        self.log("🌐 Switching to Instagram tab in your browser...")
        switch_to_or_open_tab(self.driver, "instagram.com", "https://www.instagram.com/")
        time.sleep(2)

    def is_logged_in(self):
        """Checks if Instagram is logged in."""
        current_url = self.driver.current_url.lower()
        if "accounts/login" in current_url:
            return False
        try:
            self.driver.find_element(By.XPATH, "//a[contains(@href, '/') and (@aria-label='Home' or @aria-label='Direct')]")
            return True
        except Exception:
            return "instagram.com" in current_url and "login" not in current_url

    def post_photo(self, image_path, caption=""):
        """Publishes a new photo post on Instagram Web."""
        if not image_path or not os.path.exists(image_path):
            self.log("❌ Error: Image file not found for Instagram post!")
            return False

        self.activate_tab()
        self.log(f"📸 Preparing Instagram post: {os.path.basename(image_path)}")
        self.driver.get("https://www.instagram.com/")
        time.sleep(4)

        try:
            # Locate "New post" (+) button
            new_post_btn = None
            for xpath in [
                "//*[@aria-label='New post']",
                "//*[@aria-label='Create']",
                "//span[text()='Create']",
                "//a[contains(@href, '#') and contains(., 'Create')]"
            ]:
                try:
                    new_post_btn = WebDriverWait(self.driver, 5).until(
                        EC.presence_of_element_located((By.XPATH, xpath))
                    )
                    if new_post_btn:
                        break
                except Exception:
                    continue

            if new_post_btn:
                new_post_btn.click()
                time.sleep(2)

            file_input = WebDriverWait(self.driver, 8).until(
                EC.presence_of_element_located((By.XPATH, "//input[@type='file']"))
            )
            file_input.send_keys(os.path.abspath(image_path))
            time.sleep(3)

            # Click "Next" (Cropping step)
            for _ in range(2):
                try:
                    next_btn = WebDriverWait(self.driver, 5).until(
                        EC.presence_of_element_located((By.XPATH, "//div[@role='button' and (text()='Next' or contains(., 'Next'))]"))
                    )
                    next_btn.click()
                    time.sleep(2)
                except Exception:
                    break

            # Type Caption
            if caption:
                try:
                    caption_box = self.driver.find_element(By.XPATH, "//div[@aria-label='Write a caption...' or @role='textbox']")
                    caption_box.click()
                    caption_box.send_keys(caption)
                    time.sleep(1)
                except Exception as ce:
                    self.log(f"[-] Caption box note: {ce}")

            # Click "Share"
            share_btn = WebDriverWait(self.driver, 6).until(
                EC.presence_of_element_located((By.XPATH, "//div[@role='button' and (text()='Share' or contains(., 'Share'))]"))
            )
            share_btn.click()
            self.log("⏳ Uploading post to Instagram...")
            time.sleep(8)

            self.log("✅ Instagram post published successfully!")
            return True

        except Exception as e:
            self.log(f"❌ Error publishing Instagram post: {e}")
            return False

    def auto_like_hashtags(self, hashtags, count=15, min_delay=3.0, max_delay=7.0):
        """Searches target hashtags and likes recent Instagram posts."""
        self.activate_tab()
        self.log(f"🎯 Starting Instagram Auto-Liker (Target: {count} likes)...")
        liked_total = 0

        for tag in hashtags:
            if liked_total >= count:
                break

            query = tag.strip('#')
            explore_url = f"https://www.instagram.com/explore/tags/{query}/"
            self.log(f"🔍 Exploring Instagram tag: #{query}")
            self.driver.get(explore_url)
            time.sleep(4)

            try:
                first_post = WebDriverWait(self.driver, 8).until(
                    EC.presence_of_element_located((By.XPATH, "//article//a[contains(@href, '/p/')]"))
                )
                first_post.click()
                time.sleep(3)

                for _ in range(5):
                    if liked_total >= count:
                        break

                    try:
                        like_svg = self.driver.find_element(By.XPATH, "//article//*[@aria-label='Like']")
                        like_svg.click()
                        liked_total += 1
                        self.log(f"❤️ Liked Instagram post #{liked_total} under #{query}")
                        
                        delay = round(random.uniform(min_delay, max_delay), 2)
                        time.sleep(delay)
                    except Exception:
                        pass

                    try:
                        next_arrow = self.driver.find_element(By.XPATH, "//*[@aria-label='Next' or contains(@class, 'coreSpriteRightPaginationArrow')]")
                        next_arrow.click()
                        time.sleep(2)
                    except Exception:
                        break

            except Exception as e:
                self.log(f"[-] Tag #{query} note: {e}")

        self.log(f"🎉 Instagram Auto-Like complete! Total: {liked_total}")
        return liked_total

    def close(self):
        """Keep browser tab open."""
        pass

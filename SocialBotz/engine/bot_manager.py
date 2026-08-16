"""
SocialBotz - Central Bot Manager
Orchestrates campaigns using a single shared browser instance and tab switching.
"""

import threading
import time
import json
import os
from datetime import datetime
from engine.browser_helper import get_shared_browser
from engine.twitter_bot import TwitterBot
from engine.instagram_bot import InstagramBot
from engine.reddit_bot import RedditBot


class BotManager:
    def __init__(self, config_path=None):
        self.base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.config_path = config_path or os.path.join(self.base_dir, "config.json")
        self.config = self.load_config()
        
        self.is_running = False
        self.current_task = "Idle"
        self.logs = []
        self.stats = {
            "posts_published": 0,
            "likes_given": 0,
            "follows_sent": 0,
            "campaigns_run": 0
        }
        self._lock = threading.Lock()

    def load_config(self):
        """Loads configuration from json file."""
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        return {}

    def save_config(self, new_config):
        """Updates and saves configuration."""
        self.config = new_config
        with open(self.config_path, 'w', encoding='utf-8') as f:
            json.dump(new_config, f, indent=2)
        self.add_log("⚙️ Configuration saved successfully.")

    def add_log(self, message):
        """Adds a timestamped log to the queue."""
        timestamp = datetime.now().strftime("%H:%M:%S")
        entry = f"[{timestamp}] {message}"
        print(entry)
        with self._lock:
            self.logs.append(entry)
            if len(self.logs) > 300:
                self.logs.pop(0)

    def get_logs(self):
        """Returns current log entries."""
        with self._lock:
            return list(self.logs)

    def run_multi_post_campaign(self, text, image_path, platforms, subreddits=None, title=None):
        """Dispatches automated posting sequentially across tabs in the single shared browser."""
        def worker():
            self.is_running = True
            self.current_task = "Multi-Platform Posting Campaign"
            self.add_log(f"🚀 Starting Campaign in Shared Browser: {platforms}")

            try:
                driver = get_shared_browser()
            except Exception as e:
                self.add_log(f"❌ Failed to get browser session: {e}")
                self.is_running = False
                return

            # 1. Twitter / X Posting
            if "twitter" in platforms and self.config.get("platforms", {}).get("twitter", {}).get("enabled", True):
                try:
                    tb = TwitterBot(driver=driver, log_callback=self.add_log)
                    if tb.post_tweet(text=text, image_path=image_path):
                        self.stats["posts_published"] += 1
                except Exception as e:
                    self.add_log(f"❌ Twitter posting error: {e}")

            # 2. Instagram Posting
            if "instagram" in platforms and self.config.get("platforms", {}).get("instagram", {}).get("enabled", True):
                try:
                    ib = InstagramBot(driver=driver, log_callback=self.add_log)
                    if ib.post_photo(image_path=image_path, caption=text):
                        self.stats["posts_published"] += 1
                except Exception as e:
                    self.add_log(f"❌ Instagram posting error: {e}")

            # 3. Reddit Posting
            if "reddit" in platforms and self.config.get("platforms", {}).get("reddit", {}).get("enabled", True):
                target_subs = subreddits or self.config.get("platforms", {}).get("reddit", {}).get("target_subreddits", ["SnapchatAdd"])
                post_title = title or text[:80]
                try:
                    rb = RedditBot(driver=driver, log_callback=self.add_log)
                    for sub in target_subs[:1]:  # Post to primary selected subreddit
                        if rb.submit_post(subreddit=sub, title=post_title, body_text=text, image_path=image_path):
                            self.stats["posts_published"] += 1
                            time.sleep(3)
                except Exception as e:
                    self.add_log(f"❌ Reddit posting error: {e}")

            self.stats["campaigns_run"] += 1
            self.is_running = False
            self.current_task = "Idle"
            self.add_log("🎉 Multi-Platform Broadcast finished! Tabs remain open & logged in.")

        threading.Thread(target=worker, daemon=True).start()

    def run_auto_liker(self, platforms):
        """Runs targeted hashtag auto-liking across tabs in the shared browser."""
        def worker():
            self.is_running = True
            self.current_task = "Auto-Engagement Liker"
            self.add_log(f"🎯 Starting Auto-Liker in Shared Browser for: {platforms}")

            try:
                driver = get_shared_browser()
            except Exception as e:
                self.add_log(f"❌ Browser session error: {e}")
                self.is_running = False
                return

            # Twitter Liker
            if "twitter" in platforms:
                tw_conf = self.config.get("platforms", {}).get("twitter", {})
                hashtags = tw_conf.get("target_hashtags", ["#SnapchatAdd"])
                count = tw_conf.get("likes_per_session", 15)
                try:
                    tb = TwitterBot(driver=driver, log_callback=self.add_log)
                    liked = tb.auto_like_hashtags(hashtags=hashtags, count=count)
                    self.stats["likes_given"] += liked
                except Exception as e:
                    self.add_log(f"❌ Twitter liker error: {e}")

            # Instagram Liker
            if "instagram" in platforms:
                ig_conf = self.config.get("platforms", {}).get("instagram", {})
                hashtags = ig_conf.get("target_hashtags", ["#snapchatadd"])
                count = ig_conf.get("likes_per_session", 15)
                try:
                    ib = InstagramBot(driver=driver, log_callback=self.add_log)
                    liked = ib.auto_like_hashtags(hashtags=hashtags, count=count)
                    self.stats["likes_given"] += liked
                except Exception as e:
                    self.add_log(f"❌ Instagram liker error: {e}")

            self.is_running = False
            self.current_task = "Idle"
            self.add_log("🎉 Auto-Engagement session completed! Browser kept active.")

        threading.Thread(target=worker, daemon=True).start()

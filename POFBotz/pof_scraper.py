"""
POFBotz - Profile & Bio Lead Scraper
Extracts Snapchat, Telegram, and Kik usernames directly from USA profiles into Excel/CSV.
"""

import os
import re
import time
import random
from datetime import datetime
from bs4 import BeautifulSoup
import pandas as pd
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class POFScraper:
    # Regex patterns for social media handles
    SNAPCHAT_REGEX = r'(?:snap|sc|snapchat|👻)[\s:\-_@]*([a-zA-Z0-9._-]{3,30})'
    TELEGRAM_REGEX = r'(?:telegram|tg|tele|t\.me\/)[\s:\-_@]*([a-zA-Z0-9._-]{3,30})'
    INSTAGRAM_REGEX = r'(?:insta|ig|instagram|📸)[\s:\-_@]*([a-zA-Z0-9._-]{3,30})'
    KIK_REGEX = r'(?:kik)[\s:\-_@]*([a-zA-Z0-9._-]{3,30})'

    def __init__(self, browser):
        self.browser = browser
        self.leads = []
        self.output_dir = os.path.join(os.path.dirname(__file__), "data")
        os.makedirs(self.output_dir, exist_ok=True)

    def extract_socials(self, text):
        """Extracts social media IDs from raw bio text using regular expressions."""
        if not text:
            return {}

        results = {}
        
        # Snapchat
        snap_match = re.search(self.SNAPCHAT_REGEX, text, re.IGNORECASE)
        if snap_match:
            username = snap_match.group(1).strip(".,!@")
            if len(username) >= 3 and not username.lower() in ["me", "chat", "add", "my"]:
                results["snapchat"] = username

        # Telegram
        tg_match = re.search(self.TELEGRAM_REGEX, text, re.IGNORECASE)
        if tg_match:
            username = tg_match.group(1).strip(".,!@")
            if len(username) >= 3 and not username.lower() in ["me", "channel", "add"]:
                results["telegram"] = username

        # Instagram
        ig_match = re.search(self.INSTAGRAM_REGEX, text, re.IGNORECASE)
        if ig_match:
            username = ig_match.group(1).strip(".,!@")
            if len(username) >= 3 and not username.lower() in ["me", "add", "my", "follow"]:
                results["instagram"] = username

        # Kik
        kik_match = re.search(self.KIK_REGEX, text, re.IGNORECASE)
        if kik_match:
            username = kik_match.group(1).strip(".,!@")
            if len(username) >= 3:
                results["kik"] = username

        return results

    def scrape_search_results(self, max_profiles=50):
        """Scrapes search results and opens profiles to read bios and extract IDs."""
        print(f"\n[+] Searching and scraping up to {max_profiles} POF profiles...")
        
        # Find all profile links on page
        profile_links = []
        try:
            links = self.browser.find_elements(By.XPATH, "//a[contains(@href, '/viewprofile') or contains(@href, '/profile/')]")
            for l in links:
                href = l.get_attribute('href')
                if href and href not in profile_links:
                    profile_links.append(href)
        except Exception as e:
            print(f"[-] Could not find profile links: {e}")

        print(f"[+] Found {len(profile_links)} profile links on the current page.")

        count = 0
        for link in profile_links:
            if count >= max_profiles:
                break

            count += 1
            print(f"\n[{count}/{min(len(profile_links), max_profiles)}] Opening: {link}")
            
            try:
                self.browser.get(link)
                time.sleep(random.uniform(2.5, 4.5))

                # Extract page content
                soup = BeautifulSoup(self.browser.page_source, 'html.parser')
                
                # Get Name / Age / Location
                name = "User"
                age = "N/A"
                location = "USA"
                bio_text = ""

                # Extract bio paragraphs
                bio_elements = soup.find_all(['p', 'div', 'span'])
                all_texts = []
                for el in bio_elements:
                    text = el.get_text(strip=True)
                    if len(text) > 10:
                        all_texts.append(text)
                
                full_profile_text = " ".join(all_texts)
                socials = self.extract_socials(full_profile_text)

                if socials:
                    print(f"  🎯 [LEAD FOUND] {socials}")
                    lead_data = {
                        "Date_Scraped": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "Profile_URL": link,
                        "Snapchat": socials.get("snapchat", ""),
                        "Telegram": socials.get("telegram", ""),
                        "Instagram": socials.get("instagram", ""),
                        "Kik": socials.get("kik", ""),
                        "Snippet": full_profile_text[:200]
                    }
                    self.leads.append(lead_data)
                    self.save_leads()
                else:
                    print("  [i] No public social handle found in bio.")

            except Exception as e:
                print(f"  [-] Error processing profile: {e}")

        print(f"\n[+] Scraping finished! Total leads collected: {len(self.leads)}")
        return self.leads

    def save_leads(self):
        """Saves scraped leads into Excel and CSV files."""
        if not self.leads:
            return

        df = pd.DataFrame(self.leads)
        
        excel_path = os.path.join(self.output_dir, "pof_social_leads.xlsx")
        csv_path = os.path.join(self.output_dir, "pof_social_leads.csv")

        try:
            df.to_excel(excel_path, index=False)
            df.to_csv(csv_path, index=False)
            print(f"  💾 Saved {len(self.leads)} leads to: {excel_path}")
        except Exception as e:
            print(f"  [-] Error saving file: {e}")

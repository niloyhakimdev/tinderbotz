"""
POFBotz - Auto Messenger & Swiper
Automatically sends introductory Snapchat outreach messages to USA profiles.
"""

import time
import random
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class POFAutoMessenger:
    def __init__(self, browser, custom_message="Hey! Add my Snap: amelia99x 👻"):
        self.browser = browser
        self.message = custom_message
        self.sent_count = 0

    def send_message_to_current_profile(self, custom_msg=None):
        """Locates the message box on the open POF profile and sends the message."""
        msg_to_send = custom_msg or self.message
        
        try:
            # Common message textarea selectors on POF
            possible_textareas = [
                "//textarea[contains(@placeholder, 'message') or contains(@id, 'message') or contains(@class, 'message')]",
                "//textarea",
                "//div[@role='textbox']"
            ]

            textarea = None
            for xpath in possible_textareas:
                try:
                    textarea = WebDriverWait(self.browser, 4).until(
                        EC.presence_of_element_located((By.XPATH, xpath))
                    )
                    if textarea.is_displayed():
                        break
                except Exception:
                    continue

            if not textarea:
                # Try clicking a "Message" or "Send a Message" button first if present
                btn_xpaths = [
                    "//button[contains(text(), 'Message') or contains(text(), 'Chat') or contains(text(), 'Send')]",
                    "//a[contains(text(), 'Message') or contains(text(), 'Chat')]"
                ]
                for xpath in btn_xpaths:
                    try:
                        btn = self.browser.find_element(By.XPATH, xpath)
                        btn.click()
                        time.sleep(2)
                        break
                    except Exception:
                        continue

            # Try locating textarea again after clicking message button
            textarea = self.browser.find_element(By.XPATH, "//textarea")
            textarea.clear()
            textarea.send_keys(msg_to_send)
            time.sleep(1)

            # Locate and click Send button
            send_button_xpaths = [
                "//button[@type='submit']",
                "//button[contains(text(), 'Send')]",
                "//span[contains(text(), 'Send')]/parent::button"
            ]

            sent = False
            for xpath in send_button_xpaths:
                try:
                    send_btn = self.browser.find_element(By.XPATH, xpath)
                    send_btn.click()
                    sent = True
                    break
                except Exception:
                    continue

            if not sent:
                # Fallback: Press ENTER on textarea
                textarea.send_keys(Keys.ENTER)
                sent = True

            self.sent_count += 1
            print(f"  [+] Message #{self.sent_count} sent successfully!")
            return True

        except Exception as e:
            print(f"  [-] Could not send message on this profile: {e}")
            return False

    def auto_swipe_meetme(self, amount=50, ratio=0.85):
        """Automatically swipes on POF Meet Me feature."""
        print(f"\n[+] Starting POF Meet Me auto-swipe for {amount} profiles...")
        
        self.browser.get("https://www.pof.com/meetme")
        time.sleep(4)

        likes = 0
        dislikes = 0

        for i in range(1, amount + 1):
            try:
                # Like or Pass buttons on POF MeetMe
                if random.random() <= ratio:
                    like_xpaths = [
                        "//button[@aria-label='Yes' or @aria-label='Like' or contains(@class, 'like')]",
                        "//button[contains(text(), 'Yes') or contains(text(), 'Like')]"
                    ]
                    clicked = False
                    for xpath in like_xpaths:
                        try:
                            self.browser.find_element(By.XPATH, xpath).click()
                            clicked = True
                            break
                        except Exception:
                            continue

                    if not clicked:
                        # Fallback Right Arrow
                        from selenium.webdriver.common.action_chains import ActionChains
                        ActionChains(self.browser).send_keys(Keys.ARROW_RIGHT).perform()

                    likes += 1
                    print(f"[{i}/{amount}] LIKED 👍")
                else:
                    pass_xpaths = [
                        "//button[@aria-label='No' or @aria-label='Pass' or contains(@class, 'pass')]",
                        "//button[contains(text(), 'No') or contains(text(), 'Pass')]"
                    ]
                    clicked = False
                    for xpath in pass_xpaths:
                        try:
                            self.browser.find_element(By.XPATH, xpath).click()
                            clicked = True
                            break
                        except Exception:
                            continue

                    if not clicked:
                        from selenium.webdriver.common.action_chains import ActionChains
                        ActionChains(self.browser).send_keys(Keys.ARROW_LEFT).perform()

                    dislikes += 1
                    print(f"[{i}/{amount}] PASSED 👎")

                delay = round(random.uniform(2.5, 5.0), 2)
                time.sleep(delay)

            except Exception as e:
                print(f"[-] Error during swipe #{i}: {e}")
                time.sleep(3)

        print(f"\n[+] MeetMe session finished! Likes: {likes}, Passes: {dislikes}")

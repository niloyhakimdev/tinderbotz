"""
POFBotz - Main Interactive Runner
Entry point for Plenty of Fish bio scraping, swiping, and automated messaging.
"""

import sys
from pof_session import POFSession
from pof_scraper import POFScraper
from pof_auto_messenger import POFAutoMessenger
import config


def print_banner():
    print("""
============================================================
       🐟 POFBotz - Plenty of Fish USA Lead Automation
============================================================
[+] Target Snapchat Handle : """ + config.SNAPCHAT_USERNAME + """
[+] Target USA Zip Code    : """ + config.TARGET_ZIP_CODE + """ (Radius: """ + str(config.SEARCH_DISTANCE_MILES) + """ miles)
[+] Target Age Filter      : """ + str(config.MIN_AGE) + """ - """ + str(config.MAX_AGE) + """
============================================================
    """)


def main():
    print_banner()
    print("Select an operation mode:")
    print("  [1] Scrape Social IDs (Snapchat/Telegram) from USA Bios into Excel")
    print("  [2] Start MeetMe Auto-Swiper")
    print("  [3] Direct Outreach Auto-Messenger (Send Snapchat CTA to Profiles)")
    print("  [4] Exit")

    choice = input("\n>>> Enter choice [1-4]: ").strip()

    if choice == "4":
        print("[+] Exiting POFBotz.")
        sys.exit(0)

    # Initialize browser session
    session = POFSession(headless=False)
    session.check_login()

    try:
        if choice == "1":
            scraper = POFScraper(browser=session.browser)
            scraper.scrape_search_leads(
                zip_code=config.TARGET_ZIP_CODE,
                min_age=config.MIN_AGE,
                max_age=config.MAX_AGE,
                distance=config.SEARCH_DISTANCE_MILES,
                pages=5
            )

        elif choice == "2":
            messenger = POFAutoMessenger(browser=session.browser, custom_message=config.CUSTOM_MESSAGE)
            messenger.auto_swipe_meetme(
                amount=50,
                like_ratio=0.85,
                min_delay=config.MIN_DELAY_SECONDS,
                max_delay=config.MAX_DELAY_SECONDS
            )

        elif choice == "3":
            messenger = POFAutoMessenger(browser=session.browser, custom_message=config.CUSTOM_MESSAGE)
            messenger.search_and_message(
                zip_code=config.TARGET_ZIP_CODE,
                min_age=config.MIN_AGE,
                max_age=config.MAX_AGE,
                distance=config.SEARCH_DISTANCE_MILES,
                target_count=20
            )

        else:
            print("[!] Invalid option selected.")

    except KeyboardInterrupt:
        print("\n[!] Operation interrupted by user.")
    except Exception as e:
        print(f"\n[!] An error occurred: {e}")
    finally:
        print("\n[+] Operation complete.")


if __name__ == "__main__":
    main()

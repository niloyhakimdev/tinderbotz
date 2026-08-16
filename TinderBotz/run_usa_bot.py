"""
TinderBotz - USA Traffic & Snapchat Auto-Messenger
Automated swiping and outreach with Los Angeles / New York GPS override.
"""

import time
import sys
from tinderbotz.session import Session


def main():
    print("=" * 60)
    print("       TinderBotz - USA Traffic & Snapchat Auto-Messenger")
    print("=" * 60)

    # 1. Initialize session with persistent profile
    print("\n[+] Initializing Chrome Browser...")
    session = Session(store_session=True)

    # 2. Set USA Geolocation Override (Default: Los Angeles, California)
    # Los Angeles: Lat 34.0522, Long -118.2437
    # New York: Lat 40.7128, Long -74.0060
    # Miami: Lat 25.7617, Long -80.1918
    target_city = "Los Angeles, California, USA"
    latitude = 34.0522
    longitude = -118.2437
    
    print(f"[+] Setting GPS Location to {target_city} ({latitude}, {longitude})...")
    session.set_custom_location(latitude=latitude, longitude=longitude)

    # 3. Check login status
    if not session.is_logged_in():
        print("\n" + "!" * 60)
        print("[!] USER NOT LOGGED IN YET.")
        print("[!] Please go to the opened Chrome window and LOG IN to your Tinder account.")
        print("[!] Once logged in, your session is saved permanently in data/!")
        print("!" * 60 + "\n")
        input(">>> After you successfully log in and see the profile cards, press [ENTER] here to start bot: ")

    # 4. Configure Snapchat outreach message
    snapchat_id = "amelia99x"
    intro_message = f"Hey! I barely check messages on here, add me on Snap: {snapchat_id} 👻"

    # 5. Execute Auto-Swipe & Auto-Messenger
    target_likes = 50
    like_ratio = 0.80  # 80% Likes, 20% Dislikes

    print(f"\n[+] Starting Auto-Swipe for {target_city} profiles...")
    print(f"[+] Target likes: {target_likes}, Ratio: {int(like_ratio * 100)}%\n")

    try:
        session.like(amount=target_likes, ratio=f"{int(like_ratio * 100)}%", sleep=2)
        print("\n[+] Liking complete!")

        # 6. Message new matches
        print("\n[+] Checking for new matches to send Snapchat CTA...")
        matches = session.get_matches()
        if matches:
            print(f"[+] Found {len(matches)} matches! Sending Snapchat intro messages...")
            session.send_message_to_matches(message=intro_message)
        else:
            print("[+] No new matches found yet. Matches will appear as users swipe back!")

    except KeyboardInterrupt:
        print("\n[!] Script stopped by user.")
    except Exception as e:
        print(f"\n[!] An error occurred during bot execution: {e}")
    finally:
        print("\n[+] Session complete. Run again anytime!")


if __name__ == "__main__":
    main()

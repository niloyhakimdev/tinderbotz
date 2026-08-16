"""
POFBotz - Configuration File
"""

# ==========================================
# ⚙️ Social & Outreach Settings
# ==========================================
SNAPCHAT_USERNAME = "amelia99x"   # Target Snapchat username
TELEGRAM_USERNAME = ""           # Optional Telegram username

# Introductory message sent to leads
CUSTOM_MESSAGE = f"Hey! I barely check messages on here, add me on Snap: {SNAPCHAT_USERNAME} 👻"

# ==========================================
# 📍 USA Search & Filter Settings
# ==========================================
# Popular USA City Zip Codes:
# 10001 = New York, NY
# 90001 = Los Angeles, CA
# 33101 = Miami, FL
# 75001 = Dallas, TX
TARGET_ZIP_CODE = "10001"        # Default: New York
SEARCH_DISTANCE_MILES = 50       # Search radius in miles

MIN_AGE = 21                     # Minimum age filter
MAX_AGE = 45                     # Maximum age filter

# ==========================================
# ⏱️ Safety & Delay Settings (Anti-Ban)
# ==========================================
MIN_DELAY_SECONDS = 2.5          # Minimum delay between actions
MAX_DELAY_SECONDS = 5.5          # Maximum delay between actions

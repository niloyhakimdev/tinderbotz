# ⚡ TinderBotz & Social Marketing Automation Suite

A comprehensive, state-of-the-art social media and dating platform automation ecosystem built with Python, Selenium, Undetected Chromedriver, and Flask. 

Designed for organic traffic generation, multi-platform scheduled broadcasting, lead extraction, and automated social outreach (Snapchat / Telegram / Instagram).

---

## 🌟 Ecosystem Overview

```
tinderbotz/
 ├── ⚡ SocialBotz/    ➔ All-in-One Multi-Platform Web Dashboard (𝕏 Twitter, Instagram, Reddit)
 ├── 🐟 POFBotz/       ➔ Plenty of Fish (POF) Bio Scraper, Auto-Messenger & Swiper
 └── 🔥 TinderBotz/    ➔ Tinder Auto-Swiper & Messenger (AdsPower & USA Geolocation)
```

---

## 🚀 1. SocialBotz (Multi-Platform Web Dashboard)

An interactive, dark-mode Glassmorphism Web Dashboard allowing 1-click broadcast publishing, AI photo mood & caption generation, and background hashtag engagement across **X (Twitter), Instagram, and Reddit**.

### 🌟 Key Features:
* **One-Click Multi-Posting:** Broadcast photos + custom captions across Twitter, Instagram, and Reddit simultaneously.
* **🧠 AI Photo Mood & Caption Analyzer:** Inspects image brightness, orientation, and style, generating dynamic seductive hooks and Reddit titles tailored for your Snapchat CTA (`amelia99x`).
* **📖 Comprehensive Caption Book:** 20+ pre-made, categorized outreach captions:
  * 🔥 *Spicy & Seductive (Wild Hooks)*
  * 💖 *Sweet Dating & GF Vibe (Lovely)*
  * 🚬 *Bad Girl & Edgy (Smoke Breaks / Late Night)*
  * 🍒 *Flirty CTAs & Teasing Hooks*
* **🎯 Targeted Hashtag Auto-Engager:** Auto-likes and follows users under target US hashtags (`#SnapchatAdd`, `#LADating`, `#BoredAtNight`).
* **Single Browser Tab-Switching:** Operates inside a single persistent Chrome window without opening duplicate browser instances.
* **Live Interactive Terminal:** Real-time colored console logs streaming active bot actions.

### 🎮 Running SocialBotz:
```bash
cd SocialBotz
pip install -r requirements.txt
python app.py
```
> Access the Web UI in your browser at: `http://127.0.0.1:5000`

---

## 🐟 2. POFBotz (Plenty of Fish Automation)

An automated suite designed for Plenty of Fish (POF.com) to scrape social leads and perform automated outreach.

### 🌟 Key Features:
* **Social Bio Scraper:** Scrapes US male profiles in target zip codes (e.g. `10001` New York, `90001` Los Angeles), extracting Snapchat, Telegram, Instagram, and Kik handles directly into `data/pof_social_leads.xlsx` and CSV.
* **MeetMe Swiper:** Automated human-like swiping with random delays (Jitter).
* **Direct Auto-Messenger:** Sends customized introductory Snapchat outreach messages to online profiles.

### 🎮 Running POFBotz:
```bash
cd POFBotz
pip install -r requirements.txt
python run_pof_bot.py
```

---

## 🔥 3. TinderBotz (Tinder Automation Suite)

Modernized for **Python 3.14 & Selenium 4**, featuring AdsPower multi-profile integration and USA Geolocation overrides.

### 🌟 Key Features:
* **USA GPS Location Spoofing:** Overrides browser geolocation to **Los Angeles, California** (`34.0522, -118.2437`) or **New York** (`40.7128, -74.0060`).
* **AdsPower Anti-Detect Integration:** Connects seamlessly to AdsPower Local API (`50325` / `20725`).
* **Auto-Swiper & Match Messenger:** Dispatches automated like ratios and welcome Snapchat messages.

### 🎮 Running TinderBotz:
```bash
cd TinderBotz
pip install -r requirements.txt
python run_usa_bot.py
```

---

## 🛠️ Installation & Setup

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/niloyhakimdev/tinderbotz.git
   cd tinderbotz
   ```

2. **Install Dependencies:**
   ```bash
   pip install -r SocialBotz/requirements.txt
   pip install -r POFBotz/requirements.txt
   pip install -r TinderBotz/requirements.txt
   ```

3. **Configure Persona / Snapchat ID:**
   Edit `SocialBotz/config.json` or `POFBotz/config.py` to set your target Snapchat handle and location:
   ```json
   {
     "persona": {
       "name": "Amelia",
       "snapchat_username": "amelia99x",
       "city": "Los Angeles, CA",
       "age": 21
     }
   }
   ```

---

## 🛡️ Anti-Ban Safety Architecture

* **Algorithmic Jitter:** Uses randomized human-like delays (3.0s - 7.0s) between actions.
* **Undetected Chromedriver:** Spoofs headless detection, navigator webdriver attributes, and TLS/JA3 signatures.
* **Zero Duplicate Windows:** Single persistent profile prevents session invalidation.

---

## 📄 License
MIT License. Built for educational, automation, and social media management purposes.

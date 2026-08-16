"""
SocialBotz - Ultimate Caption Book & Dynamic AI Generator
Comprehensive library of categorized, high-converting social outreach captions and Reddit titles.
"""

import os
import random
from PIL import Image, ImageStat

# Comprehensive Caption Book with diverse marketing categories
CAPTION_BOOK = {
    "spicy_wild": {
        "name": "🔥 Spicy & Seductive (Wild Hooks)",
        "items": [
            {
                "caption": "a little bit of heaven with a wild side 🍒✨ snap me before I disappear: {snap} 👻",
                "reddit_title": "{age} [F4M] Looking for someone to make my night interesting 🙈",
            },
            {
                "caption": "too dangerous to handle, too fun to resist 🍓🙈 keeping it wild on snap tonight: {snap} 👻",
                "reddit_title": "{age} [F4M] Solo in my room tonight... come keep me company 🍒",
            },
            {
                "caption": "sweet like honey, dangerous like a bee 🍯🙈 snapchat active right now ✨: {snap}",
                "reddit_title": "[{age}] Just looking for someone spontaneous & fun tonight 🥂",
            },
            {
                "caption": "who's down for some fun late night trouble? 🙈 answering fast on snap 👻: {snap}",
                "reddit_title": "{age} [F4M] Don't make me spend tonight alone 💋",
            },
            {
                "caption": "your favorite late night distraction 🥂🌙 keeping it active on snap: {snap} 👻",
                "reddit_title": "{age} [F4M] Just looking for some fun late night company 🍒",
            }
        ]
    },
    "dating_sweet": {
        "name": "💖 Sweet Dating & GF Vibe (Lovely)",
        "items": [
            {
                "caption": "looking for someone genuine to talk to every day 🌸🥂 hmu on snap: {snap} 👻",
                "reddit_title": "{age} [F4M] Looking for a real connection & fun late night talks 🌸",
            },
            {
                "caption": "hopeless romantic looking for my favorite person ✨ come say hi on snap 👻: {snap}",
                "reddit_title": "[{age}] Looking for someone sweet to talk to before bed 🧸✨",
            },
            {
                "caption": "new in town & looking for good company 🌴 tell me something fun on snap: {snap} 👻",
                "reddit_title": "{age} [F4M] Solo in the city, who's down for some fun chats? 🌴",
            },
            {
                "caption": "cuddles, coffee & late night conversations > ☕✨ active on snap: {snap} 👻",
                "reddit_title": "{age} [F4M] Bored at home tonight, who wants to chat? 🙈",
            }
        ]
    },
    "edgy_smoke": {
        "name": "🚬 Bad Girl & Edgy (Smoke / Chill)",
        "items": [
            {
                "caption": "smoke breaks & late night talks 🚬✨ don't check DMs here, add my snap: {snap} 👻",
                "reddit_title": "[{age}] Late night bad girl vibes ✨ who's keeping me company on snap? 🥂",
            },
            {
                "caption": "a little bit of trouble with a pretty smile 🚬🍒 snap me before I fall asleep: {snap} 👻",
                "reddit_title": "{age} [F4M] Up late smoking & bored... come say hi 🙈",
            },
            {
                "caption": "messy hair, dark vibes & late nights 🖤✨ come chat on snap: {snap} 👻",
                "reddit_title": "{age} [F4M] Who's still awake? Keeping it active on snap tonight 🌙",
            }
        ]
    },
    "flirty_cta": {
        "name": "🍒 Flirty CTAs & Teasing Hooks",
        "items": [
            {
                "caption": "send me your best pickup line on snap 🙈 best one gets a reply! 👻: {snap}",
                "reddit_title": "[{age}] Send me your best pickup line, best one wins! 🙈",
            },
            {
                "caption": "tell me your favorite thing about tonight 🙈 best answer gets my snap 👻: {snap}",
                "reddit_title": "{age} [F4M] Tell me something you've never told anyone before 🙈",
            },
            {
                "caption": "too bored to stay on here... come entertain me on snap 👻: {snap} 🍒",
                "reddit_title": "{age} [F4M] In desperate need of good conversation tonight 🥂",
            },
            {
                "caption": "rarely active in Instagram/X DMs! Catch me on snapchat 👻: {snap}",
                "reddit_title": "[{age}] Looking for night owls to chat with ✨",
            }
        ]
    }
}


class CaptionAI:
    def __init__(self, snap_username="amelia99x", persona_name="Amelia", age=21):
        self.snap = snap_username
        self.name = persona_name
        self.age = age

    def analyze_photo(self, image_path):
        """Analyzes image mood, lighting and orientation using PIL."""
        if not image_path or not os.path.exists(image_path):
            return "spicy_wild"

        try:
            with Image.open(image_path) as img:
                width, height = img.size
                is_portrait = height > width
                gray = img.convert('L')
                stat = ImageStat.Stat(gray)
                brightness = stat.mean[0]

                if brightness < 100:
                    return "edgy_smoke"
                elif is_portrait:
                    return "spicy_wild"
                else:
                    return "dating_sweet"
        except Exception:
            return "spicy_wild"

    def get_all_categories(self):
        """Returns the full caption book with replaced placeholders."""
        book = {}
        for cat_key, cat_data in CAPTION_BOOK.items():
            formatted_items = []
            for item in cat_data["items"]:
                formatted_items.append({
                    "caption": item["caption"].format(snap=self.snap, name=self.name, age=self.age),
                    "reddit_title": item["reddit_title"].format(snap=self.snap, name=self.name, age=self.age),
                })
            book[cat_key] = {
                "name": cat_data["name"],
                "items": formatted_items
            }
        return book

    def generate_captions(self, image_path=None):
        """Generates dynamic, diverse captions across multiple categories."""
        mood = self.analyze_photo(image_path)
        all_book = self.get_all_categories()

        primary_items = all_book.get(mood, all_book["spicy_wild"])["items"]
        
        # Pick top 2 from primary mood + 1 from each other category for huge diversity
        suggestions = []
        for itm in primary_items[:2]:
            suggestions.append({
                "mood": all_book[mood]["name"],
                "caption": itm["caption"],
                "reddit_title": itm["reddit_title"]
            })

        for cat_key, cat_data in all_book.items():
            if cat_key != mood:
                random_item = random.choice(cat_data["items"])
                suggestions.append({
                    "mood": cat_data["name"],
                    "caption": random_item["caption"],
                    "reddit_title": random_item["reddit_title"]
                })

        return {
            "detected_mood": mood,
            "suggestions": suggestions,
            "full_book": all_book
        }

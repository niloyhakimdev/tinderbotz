"""
SocialBotz - Web Application Server
Flask backend serving the Glassmorphism Dashboard, AI Caption Generator & Unified Automation.
"""

import os
import json
import webbrowser
import threading
from flask import Flask, render_template, request, jsonify, send_from_directory
from engine.bot_manager import BotManager
from engine.caption_generator import CaptionAI
from engine.browser_helper import open_unified_login_browser

app = Flask(__name__, template_folder="templates", static_folder="static")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Initialize central Bot Manager
bot_manager = BotManager(config_path=os.path.join(BASE_DIR, "config.json"))


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/config", methods=["GET", "POST"])
def handle_config():
    if request.method == "GET":
        return jsonify(bot_manager.config)
    else:
        new_config = request.json
        bot_manager.save_config(new_config)
        return jsonify({"status": "success", "message": "Config updated"})


@app.route("/api/status", methods=["GET"])
def get_status():
    return jsonify({
        "is_running": bot_manager.is_running,
        "current_task": bot_manager.current_task,
        "stats": bot_manager.stats,
        "logs": bot_manager.get_logs()
    })


@app.route("/api/ai/generate-captions", methods=["POST"])
def generate_ai_captions():
    """Analyzes photo and generates dynamic seductive captions & Reddit titles."""
    persona = bot_manager.config.get("persona", {})
    snap_user = persona.get("snapchat_username", "amelia99x")
    name = persona.get("name", "Amelia")
    age = persona.get("age", 21)

    ai = CaptionAI(snap_username=snap_user, persona_name=name, age=age)

    image_path = None
    if 'image' in request.files:
        file = request.files['image']
        if file.filename:
            save_path = os.path.join(app.config['UPLOAD_FOLDER'], "temp_preview_" + file.filename)
            file.save(save_path)
            image_path = save_path

    results = ai.generate_captions(image_path=image_path)
    return jsonify(results)


@app.route("/api/captions/book", methods=["GET"])
def get_caption_book():
    """Returns the entire categorized Caption Book."""
    persona = bot_manager.config.get("persona", {})
    snap_user = persona.get("snapchat_username", "amelia99x")
    name = persona.get("name", "Amelia")
    age = persona.get("age", 21)
    ai = CaptionAI(snap_username=snap_user, persona_name=name, age=age)
    return jsonify(ai.get_all_categories())


@app.route("/api/browser/open-login", methods=["POST"])
def open_login_window():
    """Opens a single Chrome window with X, Instagram, and Reddit for one-time login."""
    def worker():
        bot_manager.add_log("🌐 Opening Unified Social Browser for 1-time Login...")
        try:
            driver = open_unified_login_browser()
            bot_manager.add_log("✅ Browser opened with Twitter, Instagram & Reddit tabs. Log in once and your session is saved forever!")
        except Exception as e:
            bot_manager.add_log(f"❌ Failed to open login browser: {e}")

    threading.Thread(target=worker, daemon=True).start()
    return jsonify({"status": "opening"})


@app.route("/api/campaign/publish", methods=["POST"])
def publish_campaign():
    text = request.form.get("text", "")
    platforms_raw = request.form.get("platforms", "[]")
    reddit_title = request.form.get("reddit_title", "")
    
    try:
        platforms = json.loads(platforms_raw)
    except Exception:
        platforms = ["twitter", "instagram"]

    image_path = None
    if 'image' in request.files:
        file = request.files['image']
        if file.filename:
            save_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(save_path)
            image_path = save_path

    bot_manager.run_multi_post_campaign(
        text=text,
        image_path=image_path,
        platforms=platforms,
        title=reddit_title
    )

    return jsonify({"status": "launched", "platforms": platforms})


@app.route("/api/engager/like", methods=["POST"])
def trigger_liker():
    data = request.json or {}
    platforms = data.get("platforms", ["twitter", "instagram"])
    bot_manager.run_auto_liker(platforms=platforms)
    return jsonify({"status": "launched", "platforms": platforms})


def open_browser():
    """Opens web dashboard automatically on startup."""
    import time
    time.sleep(1.5)
    webbrowser.open("http://127.0.0.1:5000")


if __name__ == "__main__":
    print("=" * 65)
    print("      🚀 SocialBotz - All-in-One Social Media Automation")
    print("=" * 65)
    print("[+] Starting Web Dashboard on: http://127.0.0.1:5000")
    print("[+] Access the UI in your browser to manage posts & campaigns.")
    print("=" * 65)

    threading.Thread(target=open_browser, daemon=True).start()
    app.run(host="127.0.0.1", port=5000, debug=False)

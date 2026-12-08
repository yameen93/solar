import base64
import requests
from flask import Flask, redirect
import time
import requests

app = Flask(__name__)

# ===== CONFIG =====
API_URL = "https://api.github.com/repos/yameen93/solar/contents/url.txt"

import os

headers = {
    "Authorization": f"Bearer {os.getenv('GITHUB_TOKEN')}",
    "Accept": "application/vnd.github+json"
}
# ==================

def get_tunnel_urlOLD():
    try:
        r = requests.get(API_URL, headers=headers)
        if r.status_code == 200:
            data = r.json()
            content = base64.b64decode(data["content"]).decode("utf-8")
            return content.strip()
        else:
            print("Error reading file:", r.text)
            return None
    except Exception as e:
        print("Error:", e)
        return None


RAW_URL = "https://raw.githubusercontent.com/yameen93/solar/main/url.txt"

def get_tunnel_url():
    try:
        # Har request ke liye unique URL
        cache_buster = time.time_ns()

        r = requests.get(
            f"{RAW_URL}?nocache={cache_buster}",
            headers={
                "Cache-Control": "no-cache, no-store, must-revalidate",
                "Pragma": "no-cache"
            },
            timeout=15
        )

        r.raise_for_status()

        new_url = r.text.strip().rstrip("/")

        if not new_url.startswith(("https://", "http://")):
            print("Invalid URL in url.txt:", new_url)
            return None

        print("Latest GitHub URL:", new_url)
        return new_url

    except Exception as e:
        print("GitHub URL read error:", e)
        return None


# ===== ROUTE =====
@app.route("/")
def redirect_to_tunnel():
    url = get_tunnel_url()
    if url:
        return redirect(url + "/solar")   # 🔥 AUTO REDIRECT
    else:
        return "Error fetching tunnel URL"

@app.route('/AF')
def Audiosfm():
     url = get_tunnel_url()
     if url:
        # 1. FIXED: webbrowser.open() hatakar redirect lagaya kyunki aap already browser par hain
        return redirect(url) 
     else:
        return "Error fetching "


@app.route("/AI")
def AI():
    url = get_tunnel_url()
    if url:
        return redirect(url + "/solar/realtime_api.php")   # 🔥 AUTO REDIRECT
    else:
        return "Error fetching tunnel URL"
@app.route("/nud")
def nud():
     url = get_tunnel_url()
     return (url + "/nudphp")  # 🔥 AUTO REDIRECT
@app.route("/cap.com")
def capacity():
    url = get_tunnel_url()
    if url:
        return redirect(url + "/solar/cap.php")   # 🔥 AUTO REDIRECT
    else:
        return "Error fetching tunnel URL"    

# ===== RUN =====
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

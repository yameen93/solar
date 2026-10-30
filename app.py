import base64
import requests
from flask import Flask, redirect

app = Flask(__name__)

# ===== CONFIG =====
API_URL = "https://api.github.com/repos/yameen93/solar/contents/url.txt"

headers = {
    "Authorization": "Bearer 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"
}
# ==================

def get_tunnel_url():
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
    url = "https://audiosfm.online"
    return f'''
    <p><b>Link:</b> {url}</p>
    <a href="{url}" target="_blank" style="padding:10px; background:blue; color:white; text-decoration:none;">Go To</a>
    <button onclick="navigator.clipboard.writeText('{url}'); this.innerText='Copied';" style="padding:10px;">Copy</button>
    '''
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

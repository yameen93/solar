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
    
    if url:
        # Stylish aur Clickable Custom HTML Template
        html_content = f'''
        <!DOCTYPE html>
        <html lang="hi">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>AudiosFM Link</title>
            <style>
                body {{
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    background: linear-gradient(135deg, #1f1c2c, #928dab);
                    color: #fff;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    height: 100vh;
                    margin: 0;
                }}
                .card {{
                    background: rgba(255, 255, 255, 0.1);
                    padding: 30px;
                    border-radius: 15px;
                    box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
                    backdrop-filter: blur(10px);
                    border: 1px solid rgba(255, 255, 255, 0.18);
                    text-align: center;
                    max-width: 400px;
                    width: 100%;
                }}
                h1 {{
                    font-size: 24px;
                    margin-bottom: 10px;
                }}
                p {{
                    color: #e0e0e0;
                    font-size: 16px;
                    margin-bottom: 25px;
                }}
                .btn {{
                    display: inline-block;
                    text-decoration: none;
                    background: #ff416c;
                    background: linear-gradient(to right, #ff4b2b, #ff416c);
                    color: white;
                    padding: 12px 30px;
                    font-size: 18px;
                    font-weight: bold;
                    border-radius: 30px;
                    box-shadow: 0 4px 15px rgba(255, 75, 43, 0.4);
                    transition: transform 0.2s, box-shadow 0.2s;
                }}
                .btn:hover {{
                    transform: translateY(-2px);
                    box-shadow: 0 6px 20px rgba(255, 75, 43, 0.6);
                }}
            </style>
        </head>
        <body>
            <div class="card">
                <h1>🎵 AudiosFM Online</h1>
                <p>Aapka link niche ready hai, click karke visit karein.</p>
                <a href="{url}" target="_blank" class="btn">Visit Website</a>
            </div>
        </body>
        </html>
        '''
        return render_template_string(html_content)
    else:
        return "Error fetching tunnel URL", 404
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

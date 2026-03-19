# app.py

from flask import Flask, render_template, request
import csv
import os
from datetime import datetime

app = Flask(__name__)

LOG_FILE = "logs/clicks.csv"
TOKEN_FILE = "logs/tokens.csv"

def get_user_by_token(token):
    if not os.path.exists(TOKEN_FILE):
        return "Unknown", "Unknown"
    with open(TOKEN_FILE, "r") as f:
        for line in f:
            parts = line.strip().split(",")
            if len(parts) >= 3 and parts[0] == token:
                return parts[1], parts[2]
    return "Unknown", "Unknown"

@app.route("/")
def home():
    return """
    <!DOCTYPE html>
    <html><head><meta charset="UTF-8">
    <title>PhishSim - Phishing Simulator</title>
    <style>
        *{margin:0;padding:0;box-sizing:border-box}
        body{font-family:Arial,sans-serif;background:#0a0f1e;min-height:100vh;display:flex;flex-direction:column}
        .topbar{background:#0d1526;border-bottom:1px solid #1e2d4a;padding:14px 32px;display:flex;align-items:center;gap:10px}
        .logo-dot{width:10px;height:10px;border-radius:50%;background:#3b82f6}
        .logo-text{color:#e2e8f0;font-size:15px;font-weight:500}
        .logo-badge{margin-left:8px;background:#1e3a5f;color:#60a5fa;font-size:11px;padding:2px 8px;border-radius:4px;border:1px solid #2d5a9e}
        .main{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:48px 24px}
        .hero-label{color:#3b82f6;font-size:12px;font-weight:500;letter-spacing:1.5px;text-transform:uppercase;margin-bottom:16px}
        .hero-title{color:#f1f5f9;font-size:28px;font-weight:500;text-align:center;margin-bottom:10px}
        .hero-sub{color:#64748b;font-size:14px;text-align:center;margin-bottom:40px}
        .cards{display:grid;grid-template-columns:1fr 1fr;gap:16px;width:100%;max-width:560px;margin-bottom:32px}
        .card{background:#0d1526;border:1px solid #1e2d4a;border-radius:10px;padding:24px;text-decoration:none;display:block;transition:border-color 0.2s}
        .card:hover{border-color:#3b82f6}
        .card-title{color:#e2e8f0;font-size:14px;font-weight:500;margin-bottom:6px}
        .card-desc{color:#475569;font-size:12px;line-height:1.6;margin-bottom:14px}
        .card-link{color:#3b82f6;font-size:12px}
        .status-bar{background:#0d1526;border:1px solid #1e2d4a;border-radius:8px;padding:12px 20px;display:flex;align-items:center;gap:10px;width:100%;max-width:560px}
        .dot{width:7px;height:7px;border-radius:50%;background:#22c55e}
        .status-text{color:#64748b;font-size:12px}
        .status-text span{color:#94a3b8}
    </style>
    </head><body>
    <div class="topbar">
        <div class="logo-dot"></div>
        <span class="logo-text">PhishSim</span>
        <span class="logo-badge">TRAINING MODE</span>
    </div>
    <div class="main">
        <div class="hero-label">Security Awareness Platform</div>
        <div class="hero-title">Phishing Simulator</div>
        <div class="hero-sub">Send mock phishing campaigns and track user responses</div>
        <div class="cards">
            <a class="card" href="/results">
                <div class="card-title">Results Dashboard</div>
                <div class="card-desc">View all click events, timestamps, and user details</div>
                <span class="card-link">Open dashboard →</span>
            </a>
            <a class="card" href="/track/demo-token">
                <div class="card-title">Test Phishing Click</div>
                <div class="card-desc">Simulate a user clicking a phishing link (demo mode)</div>
                <span class="card-link">Run demo →</span>
            </a>
        </div>
        <div class="status-bar">
            <div class="dot"></div>
            <span class="status-text">Server running on <span>http://127.0.0.1:5000</span> — Flask development mode</span>
        </div>
    </div>
    </body></html>
    """

@app.route("/track/<token>")
def track_click(token):
    name, email = get_user_by_token(token)
    ip = request.remote_addr
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    user_agent = request.headers.get("User-Agent", "Unknown")

    os.makedirs("logs", exist_ok=True)
    with open(LOG_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([timestamp, name, email, ip, user_agent, token])

    print(f"[!] CLICK DETECTED — {name} ({email}) at {timestamp} from IP {ip}")
    return render_template("landing.html", name=name)

@app.route("/results")
def results():
    clicks = []
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if row:
                    clicks.append(row)
    return render_template("results.html", clicks=clicks)

if __name__ == "__main__":
    app.run(debug=True)
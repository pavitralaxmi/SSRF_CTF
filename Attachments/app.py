import os
import secrets
from flask import Flask, request, jsonify

app = Flask(__name__)

# Prefer environment variable, else fallback to random
FLAG = os.environ.get("CTF_FLAG") or f"flag{{ssrf-{secrets.token_hex(8)}}}"

@app.route("/")
def index():
    return """
    <h2>SSRF Challenge</h2>
    <p>Submit a URL to fetch:</p>
    <form action="/fetch" method="get">
        <input type="text" name="url" placeholder="http://example.com" style="width:300px"/>
        <input type="submit" value="Fetch"/>
    </form>
    """

@app.route("/fetch")
def fetch():
    import requests
    url = request.args.get("url")
    if not url:
        return "Missing url parameter", 400
    try:
        r = requests.get(url, timeout=2)
        return f"<pre>{r.text}</pre>"
    except Exception as e:
        return f"Error: {e}", 500

@app.route("/internal-flag")
def internal_flag():
    # Only allow server-side access
    if request.remote_addr != "127.0.0.1":
        return "Forbidden", 403
    return FLAG

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
